"""O fluxo noite a noite: regeração sem mudança não reconverte o lake.

Servidor local, sem rede. A fonte regera o arquivo toda noite (``Last-Modified`` e
``ETag`` novos, BOM e quebras de linha diferentes, ZIP com data nova dentro); o
fetcher guarda uma versão só e o lake, na segunda rodada, dá ``skipped``.
"""

from __future__ import annotations

import datetime as dt
import io
import zipfile
from pathlib import Path

import pytest
from quantilica.analytics.lake import LakeWriter
from quantilica.core.http import HttpClient
from quantilica.core.lake import SCHEMA_VERSION, DatasetDescriptor

from camara_fetcher.lake import contrato, converter
from camara_fetcher.plugin import (
    JANELA_VERIFICACAO,
    RAZAO_RECENTE,
    RAZAO_REGERADO,
    RAZAO_TAMANHO,
    fetcher,
)

from .conftest import Fonte, fixture_csv
from .test_regeneracao import com_crlf

CAMINHO = "/arquivos/votacoes/csv/votacoes-2024.csv"
CSV = fixture_csv("votacoes")


def noite(n: int) -> dt.datetime:
    """``Last-Modified`` da fonte na noite ``n`` (dezembro de 2026)."""
    return dt.datetime(2026, 12, n, 4, 0, tzinfo=dt.UTC)


def _entrada(fonte: Fonte, ano: int = 2024, **extra: object) -> dict:
    return {
        "id": f"votacoes_{ano}",
        "base_id": "votacoes",
        "group": "votacoes",
        "year": ano,
        "ext": "csv",
        "tipo": "ano",
        "download": True,
        "url": fonte.url(f"/arquivos/votacoes/csv/votacoes-{ano}.csv"),
        **extra,
    }


@pytest.fixture
def app(cliente: HttpClient, monkeypatch: pytest.MonkeyPatch):
    """O fetcher com o cliente do servidor local e um relógio que o teste controla."""
    monkeypatch.setattr(fetcher, "client", cliente)
    relogio = {"agora": dt.datetime.now(dt.UTC)}
    monkeypatch.setattr(fetcher, "_agora", lambda: relogio["agora"])
    fetcher._reconciliacoes.clear()
    app = type("App", (), {"relogio": relogio})()
    app.avancar = lambda dias: relogio.update(
        agora=relogio["agora"] + dt.timedelta(days=dias)
    )
    return app


def _versoes(pasta: Path) -> list[str]:
    return sorted(
        p.name for p in pasta.iterdir() if not p.name.endswith(".manifest.json")
    )


def test_segunda_execucao_sobre_arquivo_regerado_e_skipped(
    fonte: Fonte, app, tmp_path: Path
) -> None:
    raw, lake = tmp_path / "raw", tmp_path / "lake"
    entrada = _entrada(fonte)

    # noite 1: primeira coleta
    fonte.servir(CAMINHO, CSV, noite(1), etag='"n1-a"')
    caminho1 = fetcher.download_entry(entrada, raw)
    assert caminho1.name == "votacoes_2024@20261201.csv"
    assert fetcher.download_skip_reason(entrada, caminho1) is None
    primeira = converter.convert(raw, lake, datasets=["votacoes"])
    assert (primeira.converted, primeira.skipped, primeira.errors) == (1, 0, [])

    # noite 2: mesmo dado, ETag, data, BOM e quebras de linha novos
    app.avancar(1)
    fonte.servir(CAMINHO, com_crlf(CSV, bom=False), noite(2), etag='"n2-b"')
    caminho2 = fetcher.download_entry(entrada, raw)
    assert caminho2 == caminho1  # a versão vigente continua a de ontem
    assert fetcher.download_skip_reason(entrada, caminho2) == RAZAO_REGERADO
    assert _versoes(raw / "votacoes") == ["votacoes_2024@20261201.csv"]

    # o lake: a segunda execução não reconverte nada
    segunda = converter.convert(raw, lake, datasets=["votacoes"])
    assert (segunda.converted, segunda.skipped, segunda.errors) == (0, 1, [])
    descritor = DatasetDescriptor(
        source_id="camara",
        dataset_id="votacoes",
        alias="votacoes",
        partition_keys=["ano"],
        partition_types={"ano": "int"},
        schema_version=SCHEMA_VERSION,
    )
    escritor = LakeWriter(lake / "camara" / "votacoes", descritor)
    assert escritor.is_current(
        caminho2, partitions={"ano": 2024}, contract=contrato("votacoes")
    )


def test_dado_que_mudou_guarda_as_duas_versoes_e_reconverte(
    fonte: Fonte, app, tmp_path: Path
) -> None:
    raw, lake = tmp_path / "raw", tmp_path / "lake"
    entrada = _entrada(fonte)
    fonte.servir(CAMINHO, CSV, noite(1))
    fetcher.download_entry(entrada, raw)
    converter.convert(raw, lake, datasets=["votacoes"])

    app.avancar(1)
    maior = (
        CSV + b'"2355879-99";"u";"2024-03-03";"";"1";"";"";"1";"";"1";"1";"0";"0";"d"\n'
    )
    fonte.servir(CAMINHO, maior, noite(2))
    novo = fetcher.download_entry(entrada, raw)
    assert novo.name == "votacoes_2024@20261202.csv"
    assert fetcher.download_skip_reason(entrada, novo) is None
    assert len(_versoes(raw / "votacoes")) == 2  # a anterior fica ao lado
    res = converter.convert(raw, lake, datasets=["votacoes"])
    assert (res.converted, res.skipped) == (1, 0)


def test_mesma_noite_nao_baixa_de_novo(fonte: Fonte, app, tmp_path: Path) -> None:
    raw = tmp_path / "raw"
    entrada = _entrada(fonte)
    fonte.servir(CAMINHO, CSV, noite(1))
    primeiro = fetcher.download_entry(entrada, raw)
    gets = fonte.contar("GET", CAMINHO)
    app.avancar(0)
    de_novo = fetcher.download_entry(entrada, raw)
    assert de_novo == primeiro
    assert fonte.contar("GET", CAMINHO) == gets  # conferido há menos de 20 h


def test_force_baixa_mesmo_conferido_hoje(fonte: Fonte, app, tmp_path: Path) -> None:
    raw = tmp_path / "raw"
    entrada = _entrada(fonte)
    fonte.servir(CAMINHO, CSV, noite(1))
    fetcher.download_entry(entrada, raw)
    gets = fonte.contar("GET", CAMINHO)
    fonte.servir(CAMINHO, com_crlf(CSV), noite(2))
    forcado = fetcher.download_entry(entrada, raw, force=True)
    assert fonte.contar("GET", CAMINHO) == gets + 1
    assert fetcher.download_skip_reason(entrada, forcado) == RAZAO_REGERADO


def test_cota_zip_regerado_com_data_nova_dentro_e_skipped(
    fonte: Fonte, app, tmp_path: Path
) -> None:
    raw, lake = tmp_path / "raw", tmp_path / "lake"
    caminho = "/cotas/Ano-2024.csv.zip"
    entrada = {
        "id": "cota-parlamentar_2024",
        "base_id": "cota-parlamentar",
        "group": "cota-parlamentar",
        "year": 2024,
        "ext": "zip",
        "tipo": "cota",
        "download": True,
        "url": fonte.url(caminho),
    }

    def zip_da_noite(dia: int) -> bytes:
        buffer = io.BytesIO()
        with zipfile.ZipFile(buffer, "w") as zf:
            info = zipfile.ZipInfo("Ano-2024.csv", date_time=(2026, 12, dia, 3, 37, 0))
            zf.writestr(info, fixture_csv("cota-parlamentar"))
        return buffer.getvalue()

    fonte.servir(caminho, zip_da_noite(1), noite(1), tipo="application/zip")
    primeiro = fetcher.download_entry(entrada, raw)
    assert converter.convert(raw, lake, datasets=["cota-parlamentar"]).converted == 1

    app.avancar(1)
    fonte.servir(caminho, zip_da_noite(2), noite(2), tipo="application/zip")
    segundo = fetcher.download_entry(entrada, raw)
    assert segundo == primeiro
    assert fetcher.download_skip_reason(entrada, segundo) == RAZAO_REGERADO
    res = converter.convert(raw, lake, datasets=["cota-parlamentar"])
    assert (res.converted, res.skipped) == (0, 1)


def test_entrada_fora_do_r1_nunca_vai_a_rede(fonte: Fonte, app, tmp_path: Path) -> None:
    entrada = _entrada(fonte, download=False, download_note="fora da primeira versão")
    caminho = fetcher.download_entry(entrada, tmp_path)
    assert fetcher.download_skip_reason(entrada, caminho) == "fora da primeira versão"
    assert not caminho.exists()
    item = fetcher.check_entry(entrada, tmp_path)
    assert item.action == "skip-up-to-date" and item.reason.startswith("nao-baixa")
    assert fonte.pedidos == []


# -- check ---------------------------------------------------------------------


def _coletado(fonte: Fonte, raw: Path, ano: int) -> dict:
    caminho = f"/arquivos/votacoes/csv/votacoes-{ano}.csv"
    fonte.servir(caminho, CSV, noite(1))
    entrada = _entrada(fonte, ano)
    fetcher.download_entry(entrada, raw)
    return entrada


def test_check_conferido_ha_menos_de_20h_nao_faz_requisicao(
    fonte: Fonte, app, tmp_path: Path
) -> None:
    entrada = _coletado(fonte, tmp_path, 2024)
    antes = len(fonte.pedidos)
    item = fetcher.check_entry(entrada, tmp_path)
    assert (item.action, item.reason) == ("skip-up-to-date", RAZAO_RECENTE)
    assert len(fonte.pedidos) == antes
    app.avancar(0)  # sem passar a janela
    assert JANELA_VERIFICACAO == dt.timedelta(hours=20)


def test_check_ano_fechado_com_mesmo_tamanho_nao_rebaixa(
    fonte: Fonte, app, tmp_path: Path
) -> None:
    entrada = _coletado(fonte, tmp_path, 2024)
    app.avancar(1)
    fonte.servir(  # regerado hoje: ETag e data novos, mesmo tamanho
        "/arquivos/votacoes/csv/votacoes-2024.csv", CSV, noite(2), etag='"x-y"'
    )
    item = fetcher.check_entry(entrada, tmp_path)
    assert (item.action, item.reason) == ("skip-up-to-date", RAZAO_TAMANHO)
    assert item.remote_size == len(CSV)


def test_check_ano_fechado_com_tamanho_novo_baixa(
    fonte: Fonte, app, tmp_path: Path
) -> None:
    entrada = _coletado(fonte, tmp_path, 2024)
    app.avancar(1)
    fonte.servir("/arquivos/votacoes/csv/votacoes-2024.csv", CSV + b'"a"\n', noite(2))
    assert fetcher.check_entry(entrada, tmp_path).action == "download"


def test_check_ano_fechado_depois_de_30_dias_confere_o_conteudo(
    fonte: Fonte, app, tmp_path: Path
) -> None:
    entrada = _coletado(fonte, tmp_path, 2024)
    app.avancar(31)
    fonte.servir("/arquivos/votacoes/csv/votacoes-2024.csv", CSV, noite(2))
    item = fetcher.check_entry(entrada, tmp_path)
    assert item.action == "download"  # mesmo tamanho, mas já faz 31 dias


def test_check_ano_corrente_baixa_toda_noite(fonte: Fonte, app, tmp_path: Path) -> None:
    # o ano corrente é o do check, um dia depois: em 31/12 a coleta é do ano anterior
    ano = (app.relogio["agora"] + dt.timedelta(days=1)).year
    entrada = _coletado(fonte, tmp_path, ano)
    app.avancar(1)
    fonte.servir(
        f"/arquivos/votacoes/csv/votacoes-{ano}.csv", CSV, noite(2), etag='"x-y"'
    )
    assert fetcher.check_entry(entrada, tmp_path).action == "download"


def test_check_sem_versao_local_baixa(fonte: Fonte, app, tmp_path: Path) -> None:
    fonte.servir(CAMINHO, CSV, noite(1))
    item = fetcher.check_entry(_entrada(fonte), tmp_path)
    assert (item.action, item.reason) == ("download", "not-present")


def test_sync_conta_o_regerado_como_pulado_nao_como_baixado(
    fonte: Fonte, app, tmp_path: Path
) -> None:
    """Pelo ``download_datasets`` (o que o ``sync`` usa), em paralelo."""
    raw = tmp_path / "raw"
    entrada = _entrada(fonte)
    fonte.servir(CAMINHO, CSV, noite(1))
    ok, total, erros = fetcher.download_datasets([entrada], raw, workers=2)
    assert (ok, total, erros) == (1, 1, [])
    assert fetcher.last_download_stats.skipped_items == []

    app.avancar(1)
    fonte.servir(CAMINHO, com_crlf(CSV), noite(2), etag='"n2-b"')
    ok, total, erros = fetcher.download_datasets([entrada], raw, workers=2)
    assert (ok, total, erros) == (1, 1, [])
    assert fetcher.last_download_stats.skipped_items == [
        ("votacoes_2024", RAZAO_REGERADO)
    ]
    assert _versoes(raw / "votacoes") == ["votacoes_2024@20261201.csv"]

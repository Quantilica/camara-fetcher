"""Detector de regeração (P2): mesmo dado com carimbo, ETag e contêiner novos."""

from __future__ import annotations

import csv
import datetime as dt
import hashlib
import io
import zipfile
from pathlib import Path

from quantilica.core.manifests import (
    DownloadManifest,
    SourceMetadata,
    read_manifest_sidecar,
    write_manifest_sidecar,
)
from quantilica.core.regeneration import detect_regeneration

from camara_fetcher.regeneracao import (
    REGRA,
    abrir_csv,
    reconciliar,
    ultima_versao,
    verificado_em,
)

from .conftest import fixture_csv

CSV = fixture_csv("votacoes")


def com_crlf(corpo: bytes, *, bom: bool = True) -> bytes:
    """O mesmo CSV com CRLF entre os registros (a quebra dentro do campo fica)."""
    linhas = list(
        csv.reader(io.StringIO(corpo.decode("utf-8-sig"), newline=""), delimiter=";")
    )
    saida = io.StringIO(newline="")
    escritor = csv.writer(
        saida, delimiter=";", quoting=csv.QUOTE_ALL, lineterminator="\r\n"
    )
    escritor.writerows(linhas)
    return (b"\xef\xbb\xbf" if bom else b"") + saida.getvalue().encode("utf-8")


OUTRO = (
    CSV + b'"X-1";"https://x";"2024-03-03";"";"1";"";"";"1";"";"1";"1";"0";"0";"d"\n'
)


def _bruto(
    pasta: Path,
    nome: str,
    corpo: bytes,
    *,
    etag: str = '"a-1"',
    quando: str = "2026-12-01T05:00:00Z",
) -> Path:
    pasta.mkdir(parents=True, exist_ok=True)
    caminho = pasta / nome
    if nome.endswith(".zip"):
        with zipfile.ZipFile(caminho, "w") as zf:
            info = zipfile.ZipInfo("Ano-2024.csv", date_time=_data_do_zip(quando))
            zf.writestr(info, corpo)
    else:
        caminho.write_bytes(corpo)
    manifest = DownloadManifest(
        source_id="camara",
        dataset_id="votacoes",
        url="https://exemplo.invalido/votacoes-2024.csv",
        fetched_at=quando,
        sha256=hashlib.sha256(caminho.read_bytes()).hexdigest(),
        size_bytes=caminho.stat().st_size,
        source_meta=SourceMetadata(etag=etag),
    )
    write_manifest_sidecar(caminho, manifest)
    return caminho


def _data_do_zip(quando: str) -> tuple[int, int, int, int, int, int]:
    d = dt.datetime.fromisoformat(quando.replace("Z", "+00:00"))
    return (d.year, d.month, d.day, d.hour, d.minute, 0)


def test_mesmo_dado_etag_novo_da_skipped(tmp_path: Path) -> None:
    """A segunda execução sobre arquivo regerado sem mudança é ``skipped``."""
    antigo = _bruto(tmp_path, "votacoes_2024@20261201.csv", CSV, etag='"a-1"')
    # regerado: BOM trocado, CRLF, ETag e data novos; o dado é o mesmo
    regerado = com_crlf(CSV, bom=False)
    novo = _bruto(
        tmp_path,
        "votacoes_2024@20261202.csv",
        regerado,
        etag='"b-2"',
        quando="2026-12-02T05:00:00Z",
    )
    assert hashlib.sha256(regerado).hexdigest() != hashlib.sha256(CSV).hexdigest()

    with abrir_csv(novo) as fh:
        resultado = detect_regeneration(
            fh,
            REGRA,
            previous_manifest=read_manifest_sidecar(antigo),
            previous_source=antigo,
            new_etag='"b-2"',
        )
    assert resultado.status == "skipped"
    assert resultado.etag_changed is True


def test_dado_diferente_e_changed_e_primeira_versao_e_new(tmp_path: Path) -> None:
    antigo = _bruto(tmp_path, "votacoes_2024@20261201.csv", CSV)
    novo = _bruto(tmp_path, "votacoes_2024@20261202.csv", OUTRO)
    with abrir_csv(novo) as fh:
        mudou = detect_regeneration(fh, REGRA, previous_source=antigo)
    assert mudou.status == "changed"
    with abrir_csv(antigo) as fh:
        assert detect_regeneration(fh, REGRA).status == "new"


def test_zip_da_cota_regerado_com_data_nova_dentro_e_o_mesmo_dado(
    tmp_path: Path,
) -> None:
    a = _bruto(tmp_path, "cota-parlamentar_2024@20261201.zip", CSV)
    b = _bruto(
        tmp_path,
        "cota-parlamentar_2024@20261202.zip",
        CSV,
        quando="2026-12-02T06:37:00Z",
    )
    assert a.read_bytes() != b.read_bytes()  # o contêiner mudou (data do membro)
    with abrir_csv(b) as novo, abrir_csv(a) as anterior:
        resultado = detect_regeneration(novo, REGRA, previous_source=anterior)
    assert resultado.status == "skipped"


def test_reconciliar_descarta_o_regerado_e_anota_a_conferencia(tmp_path: Path) -> None:
    antigo = _bruto(tmp_path, "votacoes_2024@20261201.csv", CSV)
    novo = _bruto(
        tmp_path,
        "votacoes_2024@20261202.csv",
        com_crlf(CSV),
        quando="2026-12-02T05:00:00Z",
    )
    quando = dt.datetime(2026, 12, 2, 5, 30, tzinfo=dt.UTC)
    feito = reconciliar(novo, agora=quando)

    assert feito.status == "skipped"
    assert feito.mantido == antigo and feito.descartado == novo
    assert (
        not novo.exists() and not novo.with_name(novo.name + ".manifest.json").exists()
    )
    assert antigo.read_bytes() == CSV  # a versão anterior não foi tocada
    manifest = read_manifest_sidecar(antigo)
    assert manifest is not None
    assert manifest.content_sha256 and manifest.normalizer == REGRA.name
    assert manifest.metadata["verificado_em"] == "2026-12-02T05:30:00Z"
    assert verificado_em(manifest) == quando


def test_reconciliar_dado_novo_guarda_as_duas_versoes_e_o_hash(tmp_path: Path) -> None:
    antigo = _bruto(tmp_path, "votacoes_2024@20261201.csv", CSV)
    novo = _bruto(tmp_path, "votacoes_2024@20261202.csv", OUTRO)
    feito = reconciliar(novo)
    assert feito.status == "changed" and feito.mantido == novo
    assert antigo.exists() and novo.exists()
    manifest = read_manifest_sidecar(novo)
    assert manifest is not None and manifest.content_sha256


def test_reconciliar_primeira_versao_e_new(tmp_path: Path) -> None:
    unico = _bruto(tmp_path, "votacoes_2024@20261201.csv", CSV)
    feito = reconciliar(unico)
    assert feito.status == "new" and feito.mantido == unico
    manifest = read_manifest_sidecar(unico)
    assert manifest is not None and manifest.normalizer == REGRA.name


def test_noite_seguinte_compara_pelo_hash_do_manifesto(tmp_path: Path) -> None:
    """Depois da primeira noite o hash já está no manifesto: nem relê a anterior."""
    antigo = _bruto(tmp_path, "votacoes_2024@20261201.csv", CSV)
    reconciliar(antigo)  # grava o hash do conteúdo
    novo = _bruto(
        tmp_path,
        "votacoes_2024@20261202.csv",
        com_crlf(CSV, bom=False),  # sem BOM, CRLF
        quando="2026-12-02T05:00:00Z",
    )
    manifest = read_manifest_sidecar(antigo)
    with abrir_csv(novo) as fh:
        resultado = detect_regeneration(fh, REGRA, previous_manifest=manifest)
    assert resultado.status == "skipped"


def test_ultima_versao_ignora_manifestos_outras_chaves_e_o_proprio(
    tmp_path: Path,
) -> None:
    a = _bruto(tmp_path, "votacoes_2024@20261201.csv", CSV)
    b = _bruto(tmp_path, "votacoes_2024@20261203.csv", CSV)
    _bruto(tmp_path, "votacoes_2023@20261205.csv", CSV)  # outro ano
    (tmp_path / "votacoes_2024@20261206.csv.tmp").write_bytes(b"x")
    assert ultima_versao(tmp_path, "votacoes_2024@20261209.csv") == b
    assert ultima_versao(tmp_path, b.name, excluindo=b) == a
    assert ultima_versao(tmp_path / "nao-existe", "x@20261201.csv") is None

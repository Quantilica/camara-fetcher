"""Conversor do lake: cobertura, fidelidade (nenhuma coluna perdida) e pulo."""

from __future__ import annotations

import csv
import io
from pathlib import Path

import polars as pl
import pytest
from quantilica.analytics.lake import check_dataset
from quantilica.core.lake import Planned, converter_inventory

from camara_fetcher.constants import FAMILIAS
from camara_fetcher.lake import SOURCE_ID, SPECS, contrato, converter

from .conftest import construir_bruto, fixture_csv

R1 = [f for f in FAMILIAS if f.r1]


def _parquets(lake: Path, dataset_id: str) -> list[Path]:
    return sorted((lake / SOURCE_ID / dataset_id).rglob("*.parquet"))


def test_converter_metadata() -> None:
    assert converter.source_id == "camara"
    assert converter.datasets() == [f.dataset_id for f in R1]
    assert len(converter.datasets()) == 17
    assert all("ano" in spec.partition_keys for spec in SPECS.values())


def test_converte_os_17_datasets_e_a_segunda_rodada_so_pula(tmp_path: Path) -> None:
    raw = construir_bruto(tmp_path / "raw")
    lake = tmp_path / "lake"
    primeira = converter.convert(raw, lake)
    assert primeira.errors == []
    assert (primeira.converted, primeira.skipped) == (17, 0)
    segunda = converter.convert(raw, lake)
    assert (segunda.converted, segunda.skipped, segunda.errors) == (0, 17, [])


def test_force_reconverte(tmp_path: Path) -> None:
    raw = construir_bruto(tmp_path / "raw")
    lake = tmp_path / "lake"
    converter.convert(raw, lake)
    assert converter.convert(raw, lake, force=True).converted == 17


def test_dataset_desconhecido_e_erro_e_pasta_vazia_nao(tmp_path: Path) -> None:
    raw = tmp_path / "raw"
    raw.mkdir()
    res = converter.convert(raw, tmp_path / "lake", datasets=["nao-existe"])
    assert res.errors == ["dataset desconhecido: nao-existe"]
    vazio = converter.convert(raw, tmp_path / "lake")
    assert (vazio.converted, vazio.skipped, vazio.errors) == (0, 0, [])
    ausente = converter.convert(tmp_path / "ausente", tmp_path / "lake")
    assert ausente.errors


@pytest.mark.parametrize("familia", R1, ids=lambda f: f.dataset_id)
def test_fidelidade_lake_igual_ao_bruto(familia, tmp_path: Path) -> None:
    """Nenhuma coluna some nem muda de valor (lake = bruto, mais as partições).

    Cada coluna do CSV tem uma do contrato: as de texto saem iguais ao bruto (o
    campo vazio vira nulo), as tipadas têm nulo só onde o bruto é vazio. A coluna
    que é a própria partição (``ano`` da cota) não é gravada no Parquet.
    """
    raw = construir_bruto(tmp_path / "raw")
    lake = tmp_path / "lake"
    assert converter.convert(raw, lake, datasets=[familia.dataset_id]).errors == []
    (parquet,) = _parquets(lake, familia.dataset_id)
    frame = pl.read_parquet(parquet)

    leitor = csv.reader(
        io.StringIO(fixture_csv(familia.dataset_id).decode("utf-8-sig"), newline=""),
        delimiter=";",
    )
    cabecalho = next(leitor)
    linhas = list(leitor)
    assert frame.height == len(linhas) == 3

    particoes = set(SPECS[familia.dataset_id].partition_keys)
    campos = contrato(familia.dataset_id).fields
    assert len(campos) == len(cabecalho)
    esperadas = [f.name for f in campos if f.name not in particoes]
    assert frame.columns == esperadas
    for campo, coluna in zip(campos, cabecalho, strict=True):
        if campo.name in particoes:
            continue
        origem = [linha[cabecalho.index(coluna)] or None for linha in linhas]
        if campo.tipo == "string":
            assert frame[campo.name].to_list() == origem, coluna
        else:
            nulos = [valor is None for valor in origem]
            assert frame[campo.name].is_null().to_list() == nulos, coluna


def test_particoes_por_tipo_de_arquivo(tmp_path: Path) -> None:
    raw = construir_bruto(tmp_path / "raw", carimbo="20261201", ano=2024)
    lake = tmp_path / "lake"
    converter.convert(raw, lake)
    assert (lake / "camara/proposicoes/ano=2024").is_dir()  # por ano: do nome
    assert (lake / "camara/cota-parlamentar/ano=2024").is_dir()  # ZIP da cota
    assert (lake / "camara/deputados/ano=2026").is_dir()  # único: ano do carimbo
    # legislatura 57 começou em 2023
    assert (lake / "camara/orgaos-deputados/ano=2023/legislatura=57").is_dir()


def test_todos_passam_no_check_dataset(tmp_path: Path) -> None:
    raw = construir_bruto(tmp_path / "raw")
    lake = tmp_path / "lake"
    converter.convert(raw, lake)
    for dataset_id in converter.datasets():
        assert check_dataset(lake / SOURCE_ID / dataset_id) == [], dataset_id


def test_inventory_vigente_superado_e_pasta_alheia(tmp_path: Path) -> None:
    raw = construir_bruto(tmp_path / "raw", carimbo="20261201")
    antigo = raw / "proposicoes" / "proposicoes_2024@20261101.csv"
    antigo.write_bytes(fixture_csv("proposicoes"))
    alheio = raw / "eventos" / "eventos_2024@20261201.csv"
    alheio.parent.mkdir()
    alheio.write_bytes(b'"a"\n')

    plano = {p.path.relative_to(raw).as_posix(): p for p in converter.inventory(raw)}
    assert all(isinstance(p, Planned) for p in plano.values())
    assert plano["proposicoes/proposicoes_2024@20261201.csv"].dataset == "proposicoes"
    assert plano["proposicoes/proposicoes_2024@20261101.csv"].skip_reason == "superado"
    assert plano["cota-parlamentar/cota-parlamentar_2024@20261201.zip"].dataset == (
        "cota-parlamentar"
    )
    assert "eventos/eventos_2024@20261201.csv" not in plano  # fora do R1
    assert len(plano) == 18
    assert converter_inventory(converter, raw) is not None
    assert converter.inventory(tmp_path / "nao-existe") == []


def test_so_a_versao_vigente_e_convertida(tmp_path: Path) -> None:
    raw = construir_bruto(tmp_path / "raw", carimbo="20261201")
    velho = raw / "legislaturas" / "legislaturas@20251201.csv"
    velho.write_bytes(fixture_csv("legislaturas"))
    lake = tmp_path / "lake"
    res = converter.convert(raw, lake, datasets=["legislaturas"])
    assert (res.converted, res.errors) == (1, [])
    assert [p.parent.name for p in _parquets(lake, "legislaturas")] == ["ano=2026"]

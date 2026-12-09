"""Nomes do bruto: pasta do dataset e carimbo da data de modificação."""

import datetime as dt
from pathlib import Path

from camara_fetcher.storage import DataRepository

DIA = dt.date(2026, 12, 1)


def _caminho(raiz: Path, **entrada: object) -> str:
    base = {"group": "x", "base_id": "x", "ext": "csv"}
    caminho = DataRepository(raiz).path_for_entry(
        {**base, **entrada}, last_modified=DIA
    )
    return caminho.relative_to(raiz).as_posix()


def test_nomes_por_ano_legislatura_e_unico(tmp_path: Path) -> None:
    assert _caminho(
        tmp_path, group="proposicoes", base_id="proposicoes", year=2024
    ) == ("proposicoes/proposicoes_2024@20261201.csv")
    assert _caminho(
        tmp_path, group="orgaos-deputados", base_id="orgaos-deputados", legislatura=57
    ) == ("orgaos-deputados/orgaos-deputados_L57@20261201.csv")
    assert _caminho(tmp_path, group="deputados", base_id="deputados") == (
        "deputados/deputados@20261201.csv"
    )
    assert _caminho(
        tmp_path,
        group="cota-parlamentar",
        base_id="cota-parlamentar",
        ext="zip",
        year=2024,
    ) == ("cota-parlamentar/cota-parlamentar_2024@20261201.zip")

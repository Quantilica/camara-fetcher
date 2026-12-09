"""Um nome só: grupo, pasta do bruto, dataset do lake e prefixo do arquivo."""

from __future__ import annotations

import datetime as dt
from pathlib import Path

import pytest

identifiers = pytest.importorskip("quantilica.core.identifiers")

from quantilica.core.lake import file_key  # noqa: E402

from camara_fetcher.catalog import (  # noqa: E402
    GROUP_ALIASES,
    GROUPS,
    HISTORICO,
    list_datasets,
)
from camara_fetcher.constants import FAMILIAS  # noqa: E402
from camara_fetcher.lake import converter  # noqa: E402
from camara_fetcher.storage import DataRepository  # noqa: E402

HOJE = dt.date(2026, 12, 9)


def test_grupo_pasta_e_dataset_tem_o_mesmo_nome(tmp_path: Path) -> None:
    """Toda entrada vai para a pasta do próprio grupo, com o prefixo da pasta."""
    repo = DataRepository(tmp_path)
    baixaveis: set[str] = set()
    for entry in list_datasets(hoje=HOJE):
        caminho = repo.path_for_entry(entry, last_modified=HOJE)
        pasta = caminho.relative_to(tmp_path).parts[0]
        assert pasta == entry["group"] == entry["base_id"], entry["id"]
        assert caminho.name.startswith((f"{pasta}_", f"{pasta}@")), caminho.name
        assert file_key(caminho) == entry["id"], entry["id"]
        if entry["download"]:
            baixaveis.add(pasta)

    # As pastas baixadas são exatamente os datasets que o conversor grava; as 16
    # famílias fora do conjunto padrão ficam só no catálogo (sem pasta no bruto).
    assert baixaveis == set(converter.datasets())
    assert {f.dataset_id for f in FAMILIAS if not f.r1}.isdisjoint(baixaveis)


def test_historico_e_so_um_nome_de_grupo_da_cli() -> None:
    """``historico`` seleciona os anos antigos dos datasets do padrão; não é pasta."""
    familias = {f.dataset_id for f in FAMILIAS}
    assert set(GROUPS) - familias == {HISTORICO}
    assert HISTORICO not in {e["group"] for e in list_datasets(hoje=HOJE)}
    antigos = list_datasets(HISTORICO, hoje=HOJE)
    assert antigos
    assert {e["group"] for e in antigos} <= set(converter.datasets())


def test_ids_seguem_a_gramatica_e_a_ligacao_e_um_para_um() -> None:
    for familia in FAMILIAS:
        problemas = identifiers.check_dataset_id(
            familia.dataset_id, source_id="camara", strict=True
        )
        assert problemas == [], familia.dataset_id
    for apelido in GROUP_ALIASES:
        assert identifiers.check_dataset_id(apelido, source_id="camara") == []
    pastas = {e["group"] for e in list_datasets(hoje=HOJE) if e["download"]}
    problemas = identifiers.check_lake_linkage(
        pastas, converter.datasets(), strict=True
    )
    assert problemas == []

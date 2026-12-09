"""Política de frescor declarada e estabilidade do nome com Last-Modified.

``REMOTE_ONLY`` descartaria o ``Last-Modified``, e o nome cairia em ``@hoje``; a
Câmara expõe ``Last-Modified`` e ``ETag`` (que mudam toda noite, sem o dado mudar),
então a política é ``HEAD_OR_MANIFEST`` e o detector de regeração decide pelo conteúdo.
"""

from __future__ import annotations

import datetime as dt
from pathlib import Path

from quantilica.core.sync import FreshnessPolicy

from camara_fetcher.plugin import fetcher
from camara_fetcher.storage import DataRepository


def test_politica_declarada() -> None:
    assert fetcher.freshness_policy == FreshnessPolicy.HEAD_OR_MANIFEST
    assert fetcher.freshness_policy != FreshnessPolicy.REMOTE_ONLY


def test_nome_usa_o_last_modified_e_nao_o_dia_da_coleta(tmp_path: Path) -> None:
    entrada = {"group": "proposicoes", "base_id": "proposicoes", "year": 2024}
    um = DataRepository(tmp_path).path_for_entry(
        entrada, last_modified=dt.date(2026, 12, 1)
    )
    outro = DataRepository(tmp_path).path_for_entry(
        entrada, last_modified=dt.date(2026, 12, 1)
    )
    assert um == outro
    assert um.name == "proposicoes_2024@20261201.csv"

"""Catálogo de arquivos da Câmara dos Deputados.

Cada dataset é um grupo (``proposicoes``, ``proposicoes-autores``...), e a
entrada de cada período leva ``group == dataset_id``: é o nome da pasta do
bruto e o ``dataset_id`` do manifesto. Os apelidos agrupam as famílias
(``proposicoes`` baixa as três; ``padrao`` baixa o conjunto padrão inteiro).

O catálogo mostra tudo o que a fonte publica, com o baixável marcado
(``download`` e ``download_note``, convenção do ADR de frescor do SDK):

* conjunto padrão (``download: True``): de 2019 em diante e os arquivos únicos;
* ``historico``: os anos anteriores a 2019 dos datasets do conjunto padrão, que
  só baixam quando o grupo é pedido (``sync historico``);
* fora do conjunto padrão (``download: False``): eventos, licitações, grupos,
  funcionários e TECAD, que ficam para uma versão seguinte.
"""

from __future__ import annotations

import datetime as dt
from typing import Any

from .constants import (
    ANO_R1,
    FAMILIAS,
    Familia,
    legislatura_maxima,
)

__all__ = [
    "GROUPS",
    "GROUP_ALIASES",
    "HISTORICO",
    "NOTA_FORA_DO_R1",
    "R1_GROUPS",
    "entries_for",
    "list_datasets",
]

HISTORICO = "historico"
NOTA_FORA_DO_R1 = "ainda não coletado por este pacote (entra numa versão seguinte)"
NOTA_HISTORICO = "anterior a 2019: baixa com `sync historico`"


def _entry(
    familia: Familia,
    *,
    ano: int | None = None,
    legislatura: int | None = None,
    hoje: dt.date,
) -> dict[str, Any]:
    """A entrada de um período de uma família."""
    sufixo = ""
    pendente = False
    if familia.tipo in ("ano", "cota"):
        sufixo = f"_{ano}"
        pendente = ano == hoje.year  # a fonte ainda pode não ter o do ano novo
    elif familia.tipo == "legislatura":
        sufixo = f"_L{legislatura}"
        pendente = legislatura == legislatura_maxima(hoje)
    entry: dict[str, Any] = {
        "id": f"{familia.dataset_id}{sufixo}",
        "base_id": familia.dataset_id,
        "name": familia.titulo
        + (
            f" ({ano})"
            if ano
            else f" (legislatura {legislatura})"
            if legislatura
            else ""
        ),
        "url": familia.url(ano, legislatura),
        "ext": "zip" if familia.tipo == "cota" else "csv",
        "group": familia.dataset_id,
        "source": "camara",
        "tipo": familia.tipo,
        "download": True,
    }
    if ano is not None:
        entry["year"] = ano
    if legislatura is not None:
        entry["legislatura"] = legislatura
    if pendente:
        entry["pending_publication"] = True
    return entry


def entries_for(familia: Familia, hoje: dt.date | None = None) -> list[dict[str, Any]]:
    """Todas as entradas de uma família, com o baixável marcado."""
    hoje = hoje or dt.date.today()
    entries: list[dict[str, Any]] = []
    if familia.tipo in ("ano", "cota"):
        assert familia.inicio is not None
        for ano in range(familia.inicio, hoje.year + 1):
            entries.append(_entry(familia, ano=ano, hoje=hoje))
    elif familia.tipo == "legislatura":
        assert familia.inicio is not None
        for leg in range(familia.inicio, legislatura_maxima(hoje) + 1):
            entries.append(_entry(familia, legislatura=leg, hoje=hoje))
    else:
        entries.append(_entry(familia, hoje=hoje))

    for entry in entries:
        if not familia.r1:
            entry["download"] = False
            entry["download_note"] = NOTA_FORA_DO_R1
        elif entry.get("year") is not None and entry["year"] < ANO_R1:
            entry["download_note"] = NOTA_HISTORICO
    return entries


def _eh_historico(entry: dict[str, Any]) -> bool:
    return bool(entry["download"]) and entry.get("year", ANO_R1) < ANO_R1


GROUPS: dict[str, dict[str, Any]] = {
    familia.dataset_id: {"name": familia.titulo, "entries": []} for familia in FAMILIAS
}
GROUPS[HISTORICO] = {
    "name": "Anos anteriores a 2019 dos datasets do conjunto padrão (carga única)",
    "entries": [],
}

R1_GROUPS: list[str] = [f.dataset_id for f in FAMILIAS if f.r1]

GROUP_ALIASES: dict[str, list[str]] = {
    "proposicoes": ["proposicoes", "proposicoes-autores", "proposicoes-temas"],
    "votacoes": [
        "votacoes",
        "votacoes-votos",
        "votacoes-orientacoes",
        "votacoes-objetos",
        "votacoes-proposicoes",
    ],
    "deputados": ["deputados", "deputados-ocupacoes", "deputados-profissoes"],
    "frentes": ["frentes", "frentes-deputados"],
    "orgaos": ["orgaos", "orgaos-deputados"],
    "cota": ["cota-parlamentar"],
    "eventos": [
        "eventos",
        "eventos-orgaos",
        "eventos-presenca-deputados",
        "eventos-requerimentos",
    ],
    "licitacoes": [
        "licitacoes",
        "licitacoes-contratos",
        "licitacoes-itens",
        "licitacoes-pedidos",
        "licitacoes-propostas",
    ],
    "padrao": R1_GROUPS,
}


def _group_entries(group: str, hoje: dt.date) -> list[dict[str, Any]]:
    """Entradas de um grupo canônico (nunca de apelido)."""
    if group == HISTORICO:
        return [
            entry
            for familia in FAMILIAS
            if familia.r1
            for entry in entries_for(familia, hoje)
            if _eh_historico(entry)
        ]
    if group not in GROUPS:
        raise ValueError(f"Grupo desconhecido: {group!r}")
    (familia,) = (f for f in FAMILIAS if f.dataset_id == group)
    return [
        entry
        for entry in entries_for(familia, hoje)
        if not (familia.r1 and _eh_historico(entry))
    ]


def list_datasets(
    group: str | None = None, *, hoje: dt.date | None = None
) -> list[dict[str, Any]]:
    """Entradas de um grupo, de um apelido de família ou (``None``) de todos.

    Os anos anteriores a 2019 dos datasets do conjunto padrão saem só no grupo
    ``historico``.
    """
    hoje = hoje or dt.date.today()
    if group is None:
        keys = list(GROUPS)
    else:
        keys = GROUP_ALIASES.get(group) or [group]
    entries: list[dict[str, Any]] = []
    for key in keys:
        entries.extend(_group_entries(key, hoje))
    return entries

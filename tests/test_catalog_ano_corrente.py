"""Catálogo sem ano final fixo: a virada para 2027 (e 2028) sem editar código.

Passa ``hoje=`` (o catálogo aceita a data) em 31/12/2026, 01/01/2027, 15/01/2027 e
2028 e prova que o arquivo do ano novo entra em toda família anual e na cota
parlamentar, marcado como ainda não publicado, e que a legislatura nova segue o
calendário. Sem rede.
"""

from __future__ import annotations

import datetime as dt

import pytest

from camara_fetcher.catalog import entries_for, list_datasets
from camara_fetcher.constants import FAMILIAS, legislatura_maxima

D = dt.date

_ANUAIS = [f for f in FAMILIAS if f.tipo in ("ano", "cota")]
_LEGISLATURAS = [f for f in FAMILIAS if f.tipo == "legislatura"]


def test_ha_familias_anuais_e_por_legislatura() -> None:
    assert _ANUAIS
    assert _LEGISLATURAS


@pytest.mark.parametrize("familia", _ANUAIS, ids=lambda f: f.dataset_id)
@pytest.mark.parametrize(
    ("hoje", "ultimo"),
    [
        (D(2026, 12, 31), 2026),
        (D(2027, 1, 1), 2027),
        (D(2027, 1, 15), 2027),
        (D(2028, 2, 1), 2028),
    ],
)
def test_familia_anual_vai_ate_o_ano_corrente(familia, hoje, ultimo) -> None:
    assert familia.inicio is not None
    entradas = entries_for(familia, hoje)
    assert [e["year"] for e in entradas] == list(range(familia.inicio, ultimo + 1))
    # só o ano corrente pode ainda não estar publicado: 404 nele não é erro
    pendentes = [e["year"] for e in entradas if e.get("pending_publication")]
    assert pendentes == [ultimo]


def test_ano_novo_usa_o_mesmo_padrao_de_id_e_url() -> None:
    antes = {e["id"]: e for e in list_datasets("votacoes", hoje=D(2026, 12, 31))}
    depois = {e["id"]: e for e in list_datasets("votacoes", hoje=D(2027, 1, 15))}
    assert set(antes) < set(depois)
    assert set(depois) - set(antes) == {
        "votacoes_2027",
        "votacoes-votos_2027",
        "votacoes-orientacoes_2027",
        "votacoes-objetos_2027",
        "votacoes-proposicoes_2027",
    }
    assert depois["votacoes_2027"]["url"] == depois["votacoes_2026"]["url"].replace(
        "2026", "2027"
    )
    # o ano que acabou deixa de ser pendente
    assert depois["votacoes_2026"].get("pending_publication") is None
    assert antes["votacoes_2026"]["pending_publication"] is True


def test_cota_parlamentar_ano_novo() -> None:
    cota = {
        e["year"]: e for e in list_datasets("cota-parlamentar", hoje=D(2027, 1, 15))
    }
    assert cota[2027]["url"].endswith("/cotas/Ano-2027.csv.zip")
    assert cota[2027]["pending_publication"] is True
    assert "pending_publication" not in cota[2026]


@pytest.mark.parametrize("familia", _LEGISLATURAS, ids=lambda f: f.dataset_id)
def test_legislatura_58_cobre_a_virada_e_a_59_entra_em_2030(familia) -> None:
    def legislaturas(hoje: dt.date) -> list[int]:
        return [e["legislatura"] for e in entries_for(familia, hoje)]

    assert familia.inicio is not None
    for hoje in (D(2026, 12, 31), D(2027, 1, 1), D(2027, 1, 15), D(2028, 2, 1)):
        assert legislaturas(hoje) == list(range(familia.inicio, 59))
    assert legislaturas(D(2029, 12, 31)) == list(range(familia.inicio, 59))
    assert legislaturas(D(2030, 1, 1)) == list(range(familia.inicio, 60))
    assert legislatura_maxima(D(2030, 1, 1)) == 59

"""Catálogo: os 32 padrões da fonte, o R1, o histórico e o que não baixa."""

import datetime as dt

import pytest

from camara_fetcher.catalog import (
    GROUP_ALIASES,
    GROUPS,
    HISTORICO,
    R1_GROUPS,
    list_datasets,
)
from camara_fetcher.constants import ANO_R1, FAMILIAS, legislatura_maxima
from camara_fetcher.plugin import fetcher

HOJE = dt.date(2026, 12, 9)


def test_os_32_padroes_do_swagger_mais_a_cota() -> None:
    arquivos = [f for f in FAMILIAS if f.tipo != "cota"]
    assert len(arquivos) == 32
    assert len({f.arquivo for f in arquivos}) == 32
    assert sum(f.tipo == "cota" for f in FAMILIAS) == 1
    assert len(R1_GROUPS) == 17


def test_list_datasets_all() -> None:
    datasets = list_datasets(hoje=HOJE)
    assert isinstance(datasets, list)
    assert len({e["id"] for e in datasets}) == len(datasets)  # ids únicos


def test_list_datasets_by_group() -> None:
    for group in GROUPS:
        assert isinstance(list_datasets(group, hoje=HOJE), list)
    for alias in GROUP_ALIASES:
        assert list_datasets(alias, hoje=HOJE)
    with pytest.raises(ValueError, match="Grupo desconhecido"):
        list_datasets("grupo_inexistente_xyz")


def test_catalogo_mostra_tudo_com_o_baixavel_marcado() -> None:
    todos = list_datasets(hoje=HOJE)
    baixam = [e for e in todos if e["download"]]
    nao_baixam = [e for e in todos if not e["download"]]
    assert baixam and nao_baixam
    assert all(
        e["download_note"] == "fora do R1: entra numa release seguinte"
        for e in nao_baixam
    )
    # todo dataset que não é do R1 aparece no catálogo
    ids_nao_r1 = {f.dataset_id for f in FAMILIAS if not f.r1}
    assert ids_nao_r1 == {e["group"] for e in nao_baixam}


def test_r1_comeca_em_2019_e_o_historico_so_pelo_nome() -> None:
    padrao = list_datasets("padrao", hoje=HOJE)
    anuais = [e for e in padrao if e.get("tipo") == "ano"]
    assert min(e["year"] for e in anuais) == ANO_R1
    assert max(e["year"] for e in anuais) == HOJE.year
    historico = list_datasets(HISTORICO, hoje=HOJE)
    assert historico and max(e["year"] for e in historico) == ANO_R1 - 1
    assert all(e["download"] for e in historico)
    # nenhum ano antigo vaza para o R1 nem repete no grupo do dataset
    ids = {e["id"] for e in padrao}
    assert not ids & {e["id"] for e in historico}
    assert "proposicoes_1934" in {e["id"] for e in historico}


def test_sem_grupos_pedidos_so_o_r1() -> None:
    assert fetcher.resolve_groups(None) == R1_GROUPS
    assert fetcher.resolve_groups([HISTORICO]) == [HISTORICO]
    assert fetcher.resolve_groups(["proposicoes"]) == [
        "proposicoes",
        "proposicoes-autores",
        "proposicoes-temas",
    ]


def test_urls_dos_tres_formatos() -> None:
    por_id = {e["id"]: e for e in list_datasets(hoje=HOJE)}
    base = "https://dadosabertos.camara.leg.br/arquivos"
    assert por_id["proposicoes-autores_2024"]["url"] == (
        f"{base}/proposicoesAutores/csv/proposicoesAutores-2024.csv"
    )
    assert por_id["deputados"]["url"] == f"{base}/deputados/csv/deputados.csv"
    assert por_id["orgaos-deputados_L57"]["url"] == (
        f"{base}/orgaosDeputados/csv/orgaosDeputados-L57.csv"
    )
    assert por_id["cota-parlamentar_2024"]["url"] == (
        "https://www.camara.leg.br/cotas/Ano-2024.csv.zip"
    )
    assert por_id["cota-parlamentar_2024"]["ext"] == "zip"


def test_periodo_corrente_pode_ainda_nao_existir_na_fonte() -> None:
    por_id = {e["id"]: e for e in list_datasets(hoje=HOJE)}
    assert por_id["proposicoes_2026"]["pending_publication"] is True
    assert "pending_publication" not in por_id["proposicoes_2025"]
    assert por_id["orgaos-deputados_L58"]["pending_publication"] is True
    assert "pending_publication" not in por_id["orgaos-deputados_L57"]


def test_legislaturas_conhecidas() -> None:
    assert legislatura_maxima(dt.date(2026, 12, 9)) == 58
    assert legislatura_maxima(dt.date(2027, 6, 1)) == 58
    assert legislatura_maxima(dt.date(2030, 12, 1)) == 59
    ids = [e["legislatura"] for e in list_datasets("orgaos-deputados", hoje=HOJE)]
    assert ids == list(range(51, 59))

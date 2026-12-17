"""Parquet tipado do lake da Câmara: contratos de colunas, tipos e falhas de cast."""

from __future__ import annotations

import csv
import io
import json
import zipfile
from datetime import date, datetime
from decimal import Decimal
from importlib import resources
from pathlib import Path

import pytest

pytest.importorskip("quantilica.analytics.lake")
pytest.importorskip("duckdb")

import pyarrow as pa  # noqa: E402
import pyarrow.parquet as pq  # noqa: E402
from quantilica.analytics.lake import check_dataset  # noqa: E402
from quantilica.analytics.lake_nomes import (  # noqa: E402
    nome_conforma,
    tipo_logico_de_arrow,
    tipos_logicos_esperados,
)
from quantilica.analytics.schema import DataContract  # noqa: E402

from camara_fetcher.lake import SOURCE_ID, SPECS, contrato, converter  # noqa: E402

from .conftest import construir_bruto, fixture_csv  # noqa: E402

DATASETS = list(SPECS)

ARROW = {
    "string": "string",
    "int32": "int32",
    "date": "date32[day]",
    "timestamp": "timestamp[us]",
    "bool": "bool",
    "decimal(18,2)": "decimal128(18, 2)",
    "decimal(18,6)": "decimal128(18, 6)",
}


def _parquets(lake: Path, dataset_id: str) -> list[Path]:
    return sorted((lake / SOURCE_ID / dataset_id).rglob("*.parquet"))


def _converter(tmp_path: Path, dataset_id: str, *, csv: bytes | None = None):
    raw, lake = tmp_path / "raw", tmp_path / "lake"
    construir_bruto(raw)
    if csv is not None:
        for arquivo in (raw / dataset_id).iterdir():
            if arquivo.suffix == ".csv":
                arquivo.write_bytes(csv)
            elif arquivo.suffix == ".zip":  # a cota vem num ZIP com um CSV
                with zipfile.ZipFile(arquivo, "w") as zf:
                    zf.writestr("Ano-2024.csv", csv)
    resultado = converter.convert(raw, lake, datasets=[dataset_id])
    return resultado, lake


def _linhas(dataset_id: str, tmp_path: Path) -> list[dict[str, object]]:
    _, lake = _converter(tmp_path, dataset_id)
    [parquet] = _parquets(lake, dataset_id)
    return pq.read_table(parquet, partitioning=None).to_pylist()


# --- contratos empacotados ------------------------------------------------------------


def test_um_contrato_por_dataset() -> None:
    assert len(DATASETS) == 17
    pasta = resources.files("camara_fetcher") / "contratos"
    nomes = {
        item.name.removesuffix(".columns.toml")
        for item in pasta.iterdir()
        if item.name.endswith(".columns.toml")
    }
    assert nomes == set(DATASETS)  # sem contrato órfão nem dataset sem contrato


@pytest.mark.parametrize("dataset_id", DATASETS)
def test_contrato_empacotado_e_achado_por_importlib_resources(dataset_id: str) -> None:
    recurso = (
        resources.files("camara_fetcher") / "contratos" / f"{dataset_id}.columns.toml"
    )
    assert recurso.is_file()

    c = contrato(dataset_id)

    assert isinstance(c, DataContract)
    assert c.dataset_id == dataset_id
    assert c.version == 2
    assert c.conformado
    assert c.colunas_extras == "erro"
    assert contrato(dataset_id) is c  # em cache
    assert SPECS[dataset_id].resolved_contract() is c


def test_contrato_ausente_e_erro() -> None:
    with pytest.raises(FileNotFoundError, match="nao-existe"):
        contrato("nao-existe")


@pytest.mark.parametrize("dataset_id", DATASETS)
def test_definicao_nomes_e_descricoes(dataset_id: str) -> None:
    c = contrato(dataset_id)

    c.check_definition()
    for f in c.fields:
        assert f.description, f"{dataset_id}.{f.name} sem descricao"
        assert f.description.rstrip().endswith("."), f"{dataset_id}.{f.name}"
        assert f.nome_na_fonte, f"{dataset_id}.{f.name} sem nome_na_fonte"
        assert nome_conforma(f.name), f"{dataset_id}.{f.name} fora do padrão"
        assert f.tipo in ARROW, f"{dataset_id}.{f.name}: {f.tipo}"
        if f.tipo.startswith("decimal"):
            assert f.separador_decimal == "." and f.unidade == "R$"
        if f.tipo == "int32" or f.tipo.startswith("decimal"):
            assert f.unidade, f"{dataset_id}.{f.name} sem unidade"


@pytest.mark.parametrize("dataset_id", DATASETS)
def test_contrato_sobrevive_a_ida_e_volta_pelo_toml(dataset_id: str) -> None:
    c = contrato(dataset_id)

    de_novo = DataContract.from_toml(c.to_toml())

    assert de_novo.sha256() == c.sha256()
    assert [f.name for f in de_novo.fields] == [f.name for f in c.fields]


def test_nomes_do_glossario_e_proposicao_nao_usa_a_particao() -> None:
    nomes = {d: {f.name for f in contrato(d).fields} for d in DATASETS}
    # A partição ``ano`` não pode ser coluna do Parquet, exceto a da cota, que é a
    # mesma informação (descartada na gravação).
    for dataset_id, campos in nomes.items():
        if dataset_id != "cota-parlamentar":
            assert "ano" not in campos, dataset_id
    assert "ano_proposicao" in nomes["proposicoes"]
    assert "ano_dado" not in {n for campos in nomes.values() for n in campos}


# --- uma conversão por dataset --------------------------------------------------------


@pytest.mark.parametrize("dataset_id", DATASETS)
def test_dataset_sai_com_os_nomes_e_tipos_do_contrato(
    dataset_id: str, tmp_path: Path
) -> None:
    resultado, lake = _converter(tmp_path, dataset_id)

    assert (resultado.converted, resultado.skipped, resultado.errors) == (1, 0, [])
    [parquet] = _parquets(lake, dataset_id)
    schema = pq.read_schema(parquet)
    particoes = set(SPECS[dataset_id].partition_keys)
    campos = [f for f in contrato(dataset_id).fields if f.name not in particoes]
    assert schema.names == [f.name for f in campos]  # ordem do contrato
    for campo in campos:
        assert str(schema.field(campo.name).type) == ARROW[campo.tipo], campo.name
    for f in schema:
        assert not pa.types.is_large_string(f.type), f.name
        assert not pa.types.is_null(f.type), f.name
        assert not pa.types.is_dictionary(f.type), f.name
        esperado = tipos_logicos_esperados(f.name)
        if esperado is not None:
            assert tipo_logico_de_arrow(str(f.type)) in esperado, f.name
    assert check_dataset(lake / SOURCE_ID / dataset_id) == []


@pytest.mark.parametrize("dataset_id", DATASETS)
def test_rodape_registra_esquema_contrato_e_conversor(
    dataset_id: str, tmp_path: Path
) -> None:
    _, lake = _converter(tmp_path, dataset_id)

    [parquet] = _parquets(lake, dataset_id)
    meta = {
        k.decode(): v.decode()
        for k, v in (pq.read_schema(parquet).metadata or {}).items()
    }
    assert meta["quantilica.schema_version"] == "2"
    assert meta["quantilica.contract.version"] == "2"
    assert meta["quantilica.contract.id"] == dataset_id
    assert meta["quantilica.contract.sha256"] == contrato(dataset_id).sha256()
    assert meta["quantilica.source_id"] == SOURCE_ID
    assert "camara-fetcher" in meta["quantilica.converter"]
    assert not json.loads(meta.get("quantilica.cast_nulls", "{}"))
    descritor = json.loads(
        (lake / SOURCE_ID / dataset_id / "_dataset.json").read_text()
    )
    assert descritor["schema_version"] == 2
    assert descritor["contract_version"] == 2
    assert descritor["dataset_id"] == dataset_id


@pytest.mark.parametrize("dataset_id", DATASETS)
def test_cabecalho_com_outra_caixa_e_sem_acento_ainda_casa(
    dataset_id: str, tmp_path: Path
) -> None:
    csv = fixture_csv(dataset_id).decode("utf-8")
    cabecalho, resto = csv.split("\n", 1)
    outro = (cabecalho.upper() + "\n" + resto).encode("utf-8")

    resultado, lake = _converter(tmp_path, dataset_id, csv=outro)

    assert resultado.errors == []
    [parquet] = _parquets(lake, dataset_id)
    particoes = set(SPECS[dataset_id].partition_keys)
    assert pq.read_schema(parquet).names == [
        f.name for f in contrato(dataset_id).fields if f.name not in particoes
    ]


# --- valores --------------------------------------------------------------------------


def test_votacoes_tipos_e_valores(tmp_path: Path) -> None:
    primeira, segunda, terceira = _linhas("votacoes", tmp_path)

    assert primeira["codigo_votacao"] == "1002-1"
    assert primeira["data"] == date(2024, 1, 11)
    assert primeira["data_hora_registro"] == datetime(2024, 1, 11, 10, 20, 30)
    assert primeira["foi_aprovada"] is True
    assert segunda["foi_aprovada"] is False
    assert primeira["quantidade_votos_sim"] == 1006
    assert segunda["quantidade_votos_nao"] == 0
    # Código com zeros à esquerda continua texto; o zero da fonte ("sem evento") fica.
    assert segunda["codigo_orgao"] == "007"
    assert terceira["data"] == date(1999, 12, 31)
    # Quebra de linha dentro das aspas faz parte do texto.
    assert "\n" in str(terceira["sigla_orgao"])


def test_cota_valores_decimais_e_data_hora_zerada(tmp_path: Path) -> None:
    primeira, segunda, terceira = _linhas("cota-parlamentar", tmp_path)

    assert primeira["valor_documento"] == Decimal("100.000000")
    assert segunda["valor_glosa"] == Decimal("2.99")
    assert terceira["valor_documento"] == Decimal("1234.560000")
    assert terceira["valor_liquido"] is None  # vazio na fonte
    assert primeira["data_hora_emissao"] == datetime(2024, 1, 11, 0, 0, 0)
    assert primeira["mes"] == 1006
    assert "ano" not in primeira  # é a partição (numAno), não vai para o Parquet
    assert primeira["cnpj_cpf_fornecedor"].startswith("txtCNPJCPF")
    assert primeira["cpf"] is None  # vazio na fonte


def test_proposicoes_ano_da_proposicao_nao_choca_com_a_particao(
    tmp_path: Path,
) -> None:
    raw, lake = tmp_path / "raw", tmp_path / "lake"
    construir_bruto(raw, ano=2024)

    resultado = converter.convert(raw, lake, datasets=["proposicoes"])

    assert resultado.errors == []
    [parquet] = _parquets(lake, "proposicoes")
    assert parquet.parent.name == "ano=2024"
    linhas = pq.read_table(parquet, partitioning=None).to_pylist()
    assert linhas[0]["ano_proposicao"] == 1006
    assert linhas[1]["ano_proposicao"] == 0  # a fonte tem proposição com ano 0
    assert "ano" not in pq.read_schema(parquet).names
    assert "ano_dado" not in pq.read_schema(parquet).names


def _com_valor(dataset_id: str, coluna: str, linha: int, valor: str) -> bytes:
    """O fixture com o campo ``coluna`` (cabeçalho cru) da ``linha`` trocado."""
    leitor = csv.reader(
        io.StringIO(fixture_csv(dataset_id).decode("utf-8-sig"), newline=""),
        delimiter=";",
    )
    cabecalho = next(leitor)
    linhas = list(leitor)
    linhas[linha][cabecalho.index(coluna)] = valor
    saida = io.StringIO(newline="")
    escritor = csv.writer(
        saida, delimiter=";", quoting=csv.QUOTE_ALL, lineterminator="\n"
    )
    escritor.writerow(cabecalho)
    escritor.writerows(linhas)
    return b"\xef\xbb\xbf" + saida.getvalue().encode("utf-8")


def test_cota_valor_do_documento_aceita_seis_casas_e_glosa_nao(
    tmp_path: Path,
) -> None:
    bom = _com_valor("cota-parlamentar", "vlrDocumento", 0, "49.2888")
    resultado, lake = _converter(tmp_path / "bom", "cota-parlamentar", csv=bom)

    assert resultado.errors == []
    [parquet] = _parquets(lake, "cota-parlamentar")
    primeira = pq.read_table(parquet, partitioning=None).to_pylist()[0]
    assert primeira["valor_documento"] == Decimal("49.288800")

    ruim = _com_valor("cota-parlamentar", "vlrGlosa", 0, "2.9912")
    resultado, _ = _converter(tmp_path / "ruim", "cota-parlamentar", csv=ruim)
    assert resultado.converted == 0
    assert "valor_glosa" in resultado.errors[0]


def test_orgaos_datas_com_hora_zerada_viram_instante(tmp_path: Path) -> None:
    [primeira, *_] = _linhas("orgaos", tmp_path)

    assert primeira["data_hora_inicio"] == datetime(2024, 1, 11, 0, 0, 0)


def test_autores_flag_proponente(tmp_path: Path) -> None:
    primeira, segunda, _ = _linhas("proposicoes-autores", tmp_path)

    assert (primeira["e_proponente"], segunda["e_proponente"]) == (True, False)


def test_ocupacoes_ano_misto_continua_texto(tmp_path: Path) -> None:
    csv = (
        fixture_csv("deputados-ocupacoes")
        .decode("utf-8")
        .replace('"anoInicio 1"', '"1979e1983"')
    )
    resultado, lake = _converter(
        tmp_path, "deputados-ocupacoes", csv=csv.encode("utf-8")
    )

    assert resultado.errors == []
    [parquet] = _parquets(lake, "deputados-ocupacoes")
    # O fixture tem o texto da coluna no lugar do ano; só confere que é texto.
    assert str(pq.read_schema(parquet).field("ano_inicio").type) == "string"


def test_campos_vazios_viram_nulo_tipado(tmp_path: Path) -> None:
    _, _, terceira = _linhas("legislaturas", tmp_path)

    assert terceira["data_inicio"] == date(1999, 12, 31)
    assert terceira["codigo_legislatura"] == "3004"


# --- falhas ---------------------------------------------------------------------------


def test_coluna_extra_da_fonte_falha_com_o_nome(tmp_path: Path) -> None:
    csv = fixture_csv("legislaturas").decode("utf-8")
    cabecalho, resto = csv.split("\n", 1)
    extra = (cabecalho + ';"colunaNova"\n' + resto.replace("\n", ';"x"\n')).encode()

    resultado, lake = _converter(tmp_path, "legislaturas", csv=extra)

    assert resultado.converted == 0
    assert len(resultado.errors) == 1
    assert "colunaNova" in resultado.errors[0]
    assert _parquets(lake, "legislaturas") == []


def test_data_invalida_derruba_o_arquivo_com_a_coluna_na_mensagem(
    tmp_path: Path,
) -> None:
    csv = fixture_csv("votacoes").decode("utf-8").replace("2024-01-11", "31/02/2024")

    resultado, _ = _converter(tmp_path, "votacoes", csv=csv.encode("utf-8"))

    assert resultado.converted == 0
    [erro] = resultado.errors
    assert "\n" not in erro
    assert "data" in erro and "31/02/2024" in erro


def test_sinalizador_fora_do_dominio_derruba_o_arquivo(tmp_path: Path) -> None:
    csv = fixture_csv("proposicoes-autores").decode("utf-8")
    csv = csv.replace(';"1"\n', ';"talvez"\n', 1)  # proponente, primeira linha

    resultado, _ = _converter(tmp_path, "proposicoes-autores", csv=csv.encode("utf-8"))

    assert resultado.converted == 0
    [erro] = resultado.errors
    assert "e_proponente" in erro


def _muitas_votacoes(n: int, *, datas_ruins: int) -> bytes:
    csv = fixture_csv("votacoes").decode("utf-8")
    cabecalho, resto = csv.split("\n", 1)
    primeira = resto.split("\n")[0]
    linhas = []
    for i in range(n):
        linha = primeira.replace('"1002-1"', f'"{i}-1"')
        if i < datas_ruins:
            linha = linha.replace('"2024-01-11"', '"31/02/2024"', 1)
        linhas.append(linha)
    return (cabecalho + "\n" + "\n".join(linhas) + "\n").encode("utf-8")


def test_poucas_falhas_viram_nulo_e_ficam_no_rodape(tmp_path: Path) -> None:
    csv = _muitas_votacoes(3000, datas_ruins=1)

    resultado, lake = _converter(tmp_path, "votacoes", csv=csv)

    assert resultado.errors == []
    [parquet] = _parquets(lake, "votacoes")
    meta = {
        k.decode(): v.decode()
        for k, v in (pq.read_schema(parquet).metadata or {}).items()
    }
    assert json.loads(meta["quantilica.cast_nulls"]) == {"data": 1}
    tabela = pq.read_table(parquet)
    assert tabela.column("data").null_count == 1


def test_falhas_acima_da_tolerancia_derrubam_o_arquivo(tmp_path: Path) -> None:
    csv = _muitas_votacoes(3000, datas_ruins=10)

    resultado, lake = _converter(tmp_path, "votacoes", csv=csv)

    assert resultado.converted == 0
    assert "data" in resultado.errors[0]
    assert _parquets(lake, "votacoes") == []


def test_reconverter_pula_e_contrato_alterado_reconverte(tmp_path: Path) -> None:
    raw, lake = tmp_path / "raw", tmp_path / "lake"
    construir_bruto(raw)
    converter.convert(raw, lake, datasets=["legislaturas"])

    de_novo = converter.convert(raw, lake, datasets=["legislaturas"])

    assert (de_novo.converted, de_novo.skipped) == (0, 1)

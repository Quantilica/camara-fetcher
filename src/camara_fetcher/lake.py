"""Universal Hive Parquet Lake converter for camara-fetcher.

Um dataset por padrão de arquivo do conjunto padrão (17), todos com ``ano=``:

* por ano (``proposicoes``, ``votacoes`` e as famílias deles) e a cota
  parlamentar: ``ano`` vem do nome (``..._2024@...``);
* arquivos únicos (``deputados``, ``frentes``, ``orgaos``...): ``ano`` é o ano do
  carimbo ``@AAAAMMDD`` da versão vigente, então cada ano guarda a última
  versão que a coleta viu nele;
* ``orgaos-deputados`` (um arquivo por legislatura, ``-L57``): ``ano`` é o ano de
  início da legislatura e ``legislatura`` a identifica.

O Parquet é tipado (``quantilica.schema_version`` 2). Cada dataset tem um contrato
de colunas, empacotado como ``contratos/<dataset_id>.columns.toml`` e lido por
:func:`contrato`: ele dá o nome da coluna no lake, casa o nome com o cabeçalho do
CSV (``nome_na_fonte``) e diz como cada coluna é lida (datas ``AAAA-MM-DD``,
instantes ISO, valores com ponto decimal, indicadores ``0``/``1``). O DuckDB lê o
CSV como texto e o contrato converte; uma coluna do CSV que o contrato não declara é
erro, e o valor que não converte derruba o arquivo acima da tolerância do contrato.
A coluna ``ano`` das proposições e dos temas (o ano da proposição) chama-se
``ano_proposicao`` no lake, porque ``ano`` é a partição. CPF, nome civil e data de
nascimento de deputado, fornecedor pessoa física e passageiro da cota seguem como a
Câmara os publica (o fetcher espelha tudo).
"""

from __future__ import annotations

import re
from functools import partial
from pathlib import Path

try:
    from quantilica.analytics.lake import (
        DatasetSpec,
        SpecLakeConverter,
    )
    from quantilica.analytics.lake_comum import load_packaged_contract
    from quantilica.analytics.schema import DataContract
except ImportError as exc:
    raise ImportError(
        "camara_fetcher.lake requer o extra 'analysis': "
        "uv add 'camara-fetcher[analysis]' "
        "--index https://index.quantilica.com/simple/"
    ) from exc

from quantilica.core.lake import (
    Planned,
    select_current,
)

from camara_fetcher import __version__

from .constants import (
    ANO_LEGISLATURA_REFERENCIA,
    FAMILIAS,
    LEGISLATURA_REFERENCIA,
    Familia,
)

__all__ = ["SOURCE_ID", "SPECS", "CamaraConverter", "contrato", "converter"]

SOURCE_ID = "camara"

CONTRACTS_PACKAGE = "camara_fetcher"

_ANO_NO_NOME = re.compile(r"_(\d{4})@")
_LEGISLATURA_NO_NOME = re.compile(r"_L(\d+)@")
_CARIMBO = re.compile(r"@(\d{4})\d{4}")
_EXTENSOES = frozenset({".csv", ".zip"})


def contrato(dataset_id: str) -> DataContract:
    """Contrato de colunas empacotado de ``dataset_id`` (em cache).

    O contrato é ``contratos/<dataset_id>.columns.toml`` dentro do pacote, lido por
    :mod:`importlib.resources` para funcionar também a partir de um wheel.

    Raises:
        FileNotFoundError: O dataset não tem contrato empacotado.
        ContratoInvalido: O contrato quebra as regras de um contrato tipado.
    """
    return load_packaged_contract(CONTRACTS_PACKAGE, dataset_id)


def ano_do_nome(path: Path) -> dict[str, str | int | None]:
    """``ano`` de um arquivo por ano (``proposicoes_2024@20261209.csv``)."""
    achado = _ANO_NO_NOME.search(path.name)
    if achado is None:
        raise ValueError(f"sem ano no nome: {path.name}")
    return {"ano": int(achado[1])}


def ano_do_carimbo(path: Path) -> dict[str, str | int | None]:
    """``ano`` do carimbo ``@AAAAMMDD`` de um arquivo único."""
    achado = _CARIMBO.search(path.name)
    if achado is None:
        raise ValueError(f"sem carimbo de data no nome: {path.name}")
    return {"ano": int(achado[1])}


def ano_e_legislatura(path: Path) -> dict[str, str | int | None]:
    """``ano`` de início da legislatura e ``legislatura`` (``-L57``)."""
    achado = _LEGISLATURA_NO_NOME.search(path.name)
    if achado is None:
        raise ValueError(f"sem legislatura no nome: {path.name}")
    numero = int(achado[1])
    inicio = ANO_LEGISLATURA_REFERENCIA + 4 * (numero - LEGISLATURA_REFERENCIA)
    return {"ano": inicio, "legislatura": str(numero)}


def _spec(familia: Familia) -> DatasetSpec:
    if familia.tipo in ("ano", "cota"):
        chaves, de = ("ano",), ano_do_nome
    elif familia.tipo == "legislatura":
        chaves, de = ("ano", "legislatura"), ano_e_legislatura
    else:
        chaves, de = ("ano",), ano_do_carimbo
    return DatasetSpec(
        dataset_id=familia.dataset_id,
        partition_keys=chaves,
        partitions_from=de,
        reader="duckdb",
        encoding="utf-8",
        separator=";",
        header=True,
        decimal_comma=False,
        members="*.csv" if familia.tipo == "cota" else None,
        contract=partial(contrato, familia.dataset_id),
        fallback=False,
        parallel=False,
        quote='"',
        escape='"',
    )


SPECS: dict[str, DatasetSpec] = {f.dataset_id: _spec(f) for f in FAMILIAS if f.r1}


class CamaraConverter(SpecLakeConverter):
    """Conversor por especificação, com o inventário do bruto.

    A conversão é a do ``SpecLakeConverter``: só a versão vigente de cada arquivo
    lógico gera Parquet, e o que já está no lake é pulado. Os CSVs da Câmara têm
    texto com quebra de linha entre aspas (ementas, despachos), lido com
    ``parallel=False``.
    """

    def _arquivos(self, pasta: Path) -> list[Path]:
        return [
            p
            for p in pasta.rglob("*")
            if p.is_file()
            and p.suffix.lower() in _EXTENSOES
            and not p.name.startswith(".")
        ]

    def inventory(self, input_dir: Path) -> list[Planned]:
        """Para cada bruto, o dataset que ele alimenta (ou por que não gera Parquet).

        Só a versão vigente de cada arquivo lógico gera Parquet; as anteriores
        são ``superado``. Arquivos fora das pastas dos datasets do conjunto padrão
        não são listados.
        """
        raiz = Path(input_dir)
        if not raiz.is_dir():
            return []
        planejado: list[Planned] = []
        for dataset_id in self.specs:
            pasta = raiz / dataset_id
            if not pasta.is_dir():
                continue
            arquivos = self._arquivos(pasta)
            vigentes = set(select_current(arquivos))
            for arquivo in sorted(arquivos):
                if arquivo in vigentes:
                    planejado.append(Planned(arquivo, dataset=dataset_id))
                else:
                    planejado.append(Planned(arquivo, skip_reason="superado"))
        return planejado


converter = CamaraConverter(SOURCE_ID, SPECS, version=__version__)

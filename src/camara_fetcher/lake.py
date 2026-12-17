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
from collections.abc import Sequence
from functools import cache, partial
from importlib import resources
from pathlib import Path

try:
    from quantilica.analytics.lake import (
        ConvertResult,
        DatasetSpec,
        LakeWriter,
    )
    from quantilica.analytics.schema import DataContract
except ImportError as exc:
    raise ImportError(
        "camara_fetcher.lake requer o extra 'analysis': "
        "uv add 'camara-fetcher[analysis]' "
        "--index https://index.quantilica.com/simple/"
    ) from exc

from quantilica.core.lake import (
    SCHEMA_VERSION,
    DatasetDescriptor,
    Planned,
    partition_types_for,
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
CONTRACTS_DIR = "contratos"
CONTRACT_SUFFIX = ".columns.toml"

_ANO_NO_NOME = re.compile(r"_(\d{4})@")
_LEGISLATURA_NO_NOME = re.compile(r"_L(\d+)@")
_CARIMBO = re.compile(r"@(\d{4})\d{4}")
_EXTENSOES = frozenset({".csv", ".zip"})


@cache
def contrato(dataset_id: str) -> DataContract:
    """Contrato de colunas empacotado de ``dataset_id`` (em cache).

    O contrato é ``contratos/<dataset_id>.columns.toml`` dentro do pacote, lido por
    :mod:`importlib.resources` para funcionar também a partir de um wheel.

    Raises:
        FileNotFoundError: O dataset não tem contrato empacotado.
        ContratoInvalido: O contrato quebra as regras de um contrato tipado.
    """
    recurso = (
        resources.files(CONTRACTS_PACKAGE)
        / CONTRACTS_DIR
        / f"{dataset_id}{CONTRACT_SUFFIX}"
    )
    if not recurso.is_file():
        raise FileNotFoundError(
            f"sem contrato de colunas empacotado para {dataset_id!r}"
        )
    return DataContract.from_toml(recurso.read_text(encoding="utf-8"))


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
    )


SPECS: dict[str, DatasetSpec] = {f.dataset_id: _spec(f) for f in FAMILIAS if f.r1}


def _uma_linha(exc: BaseException, limite: int = 600) -> str:
    """A mensagem de erro em uma linha, mantendo a coluna e os exemplos da falha.

    O erro de conversão de uma coluna lista as colunas nas linhas depois da
    primeira; ficar só com a primeira esconderia qual coluna quebrou.
    """
    partes = [linha.strip() for linha in str(exc).splitlines() if linha.strip()]
    texto = " ".join(partes) if partes else repr(exc)
    return texto if len(texto) <= limite else texto[: limite - 1] + "…"


class CamaraConverter:
    """Converte os brutos da Câmara para o lake e diz o que cada bruto alimenta.

    Não usa o ``SpecLakeConverter``: o conversor lista só a versão vigente de cada
    arquivo lógico (``select_current``) e responde ao ``inventory``. Os CSVs da
    Câmara têm texto com quebra de linha entre aspas (ementas, despachos), lido com
    ``parallel=False``. O resto vem do ``LakeWriter``: sha256 do bruto (pelo
    manifesto), pulo do que já está no lake, descritor e proveniência no rodapé do
    Parquet; o contrato de colunas de cada dataset vem do ``DatasetSpec``.
    """

    source_id = SOURCE_ID

    def __init__(self, specs: dict[str, DatasetSpec], *, version: str) -> None:
        self.specs = dict(specs)
        self.version = version

    def datasets(self) -> list[str]:
        """Ids dos datasets que o conversor grava no lake."""
        return list(self.specs)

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

    def convert(
        self,
        input_dir: Path | str,
        lake_dir: Path | str,
        *,
        datasets: Sequence[str] | None = None,
        force: bool = False,
    ) -> ConvertResult:
        """Converte a versão vigente de cada bruto; o que já está no lake é pulado."""
        resultado = ConvertResult()
        raiz, lago = Path(input_dir), Path(lake_dir)
        if not raiz.is_dir():
            resultado.errors.append(f"diretório '{raiz}' não existe")
            return resultado
        pedidos = list(datasets) if datasets is not None else list(self.specs)
        for nome in pedidos:
            if nome not in self.specs:
                resultado.errors.append(f"dataset desconhecido: {nome}")
        for dataset_id in (n for n in pedidos if n in self.specs):
            spec = self.specs[dataset_id]
            pasta = raiz / dataset_id
            if not pasta.is_dir():
                continue
            arquivos = select_current(self._arquivos(pasta))
            if not arquivos:
                continue
            descritor = DatasetDescriptor(
                source_id=SOURCE_ID,
                dataset_id=dataset_id,
                alias=spec.alias,
                partition_keys=list(spec.partition_keys),
                partition_types=partition_types_for(spec.partition_keys),
                schema_version=SCHEMA_VERSION,
            )
            escritor = LakeWriter(lago / SOURCE_ID / dataset_id, descritor, force=force)
            with escritor.session():
                for arquivo in sorted(arquivos):
                    self._converter_um(escritor, spec, arquivo, resultado)
        return resultado

    def _converter_um(
        self,
        escritor: LakeWriter,
        spec: DatasetSpec,
        arquivo: Path,
        resultado: ConvertResult,
    ) -> None:
        try:
            particoes = spec.partitions_from(arquivo)
            escrito = escritor.write_duckdb(
                arquivo,
                partitions=particoes,
                separator=spec.separator,
                encoding=spec.encoding,
                header=spec.header,
                contract=spec.resolved_contract(),
                converter=f"{SOURCE_ID}-fetcher {self.version}",
                quote='"',
                escape='"',
                parallel=False,
                decimal_comma=spec.decimal_comma,
                members=spec.members,
            )
        except Exception as exc:
            resultado.errors.append(f"{arquivo.name}: {_uma_linha(exc)}")
            return
        if escrito.status == "skipped":
            resultado.skipped += 1
        else:
            resultado.converted += 1


converter = CamaraConverter(SPECS, version=__version__)

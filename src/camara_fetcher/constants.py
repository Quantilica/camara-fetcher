"""Constantes e tabela das famílias de arquivos da Câmara dos Deputados.

A Câmara publica os dados abertos em dois lugares:

* ``dadosabertos.camara.leg.br/arquivos/<arquivo>/csv/<arquivo>[-<ano>].csv``:
  32 padrões (a página do Swagger os lista; a listagem do diretório dá 403);
* ``www.camara.leg.br/cotas/Ano-<ano>.csv.zip``: a cota parlamentar (CEAP).
"""

from __future__ import annotations

import datetime as dt
from dataclasses import dataclass
from typing import Literal

__all__ = [
    "ANO_R1",
    "ARQUIVOS_HOST",
    "COTA_HOST",
    "FAMILIAS",
    "Familia",
    "legislatura_corrente",
    "legislatura_maxima",
]

ARQUIVOS_HOST = "dadosabertos.camara.leg.br"
COTA_HOST = "www.camara.leg.br"
ARQUIVOS_URL = f"https://{ARQUIVOS_HOST}/arquivos"
COTA_URL = f"https://{COTA_HOST}/cotas/Ano-{{ano}}.csv.zip"

ANO_R1 = 2019
"""Primeiro ano do conjunto padrão; os anos anteriores ficam no grupo ``historico``."""

LEGISLATURA_REFERENCIA = 57
ANO_LEGISLATURA_REFERENCIA = 2023
"""A 57ª legislatura começou em fev/2023; cada legislatura dura quatro anos."""

Tipo = Literal["ano", "snapshot", "legislatura", "cota"]


@dataclass(frozen=True)
class Familia:
    """Uma família de arquivos da fonte (um padrão de URL).

    Attributes:
        arquivo: Nome do arquivo na fonte (``proposicoesAutores``).
        dataset_id: Id do dataset no bruto e no lake (kebab-case).
        titulo: Nome legível.
        tipo: ``ano`` (um arquivo por ano), ``snapshot`` (arquivo único,
            regerado), ``legislatura`` (um por legislatura, ``-L57``) ou
            ``cota`` (ZIP por ano em outro host).
        inicio: Primeiro ano (ou legislatura) que a fonte publica.
        r1: Entra no ``sync`` e no lake da primeira release.
    """

    arquivo: str
    dataset_id: str
    titulo: str
    tipo: Tipo
    inicio: int | None = None
    r1: bool = True

    def url(self, ano: int | None = None, legislatura: int | None = None) -> str:
        """URL do arquivo de um período."""
        if self.tipo == "cota":
            return COTA_URL.format(ano=ano)
        base = f"{ARQUIVOS_URL}/{self.arquivo}/csv/{self.arquivo}"
        if self.tipo == "ano":
            return f"{base}-{ano}.csv"
        if self.tipo == "legislatura":
            return f"{base}-L{legislatura}.csv"
        return f"{base}.csv"


def _anual(arquivo: str, dataset_id: str, titulo: str, inicio: int, r1: bool = True):
    return Familia(arquivo, dataset_id, titulo, "ano", inicio, r1)


def _snapshot(arquivo: str, dataset_id: str, titulo: str, r1: bool = True):
    return Familia(arquivo, dataset_id, titulo, "snapshot", None, r1)


# Os anos iniciais foram conferidos com HEAD em 09/12/2026. Os 32 padrões do
# Swagger estão aqui; só os marcados r1 baixam e convertem na primeira release.
FAMILIAS: tuple[Familia, ...] = (
    _anual("proposicoes", "proposicoes", "Proposições", 1934),
    _anual("proposicoesAutores", "proposicoes-autores", "Autores", 1934),
    _anual("proposicoesTemas", "proposicoes-temas", "Temas", 1945),
    _anual("votacoes", "votacoes", "Votações", 1984),
    _anual("votacoesVotos", "votacoes-votos", "Votos", 2001),
    _anual("votacoesOrientacoes", "votacoes-orientacoes", "Orientações", 2003),
    _anual("votacoesObjetos", "votacoes-objetos", "Objetos votados", 1984),
    _anual("votacoesProposicoes", "votacoes-proposicoes", "Proposições afetadas", 1984),
    Familia("cotas", "cota-parlamentar", "Cota parlamentar", "cota", 2008),
    _snapshot("deputados", "deputados", "Deputados"),
    _snapshot("deputadosOcupacoes", "deputados-ocupacoes", "Ocupações dos deputados"),
    _snapshot(
        "deputadosProfissoes", "deputados-profissoes", "Profissões dos deputados"
    ),
    _snapshot("frentes", "frentes", "Frentes parlamentares"),
    _snapshot("frentesDeputados", "frentes-deputados", "Membros das frentes"),
    _snapshot("orgaos", "orgaos", "Órgãos"),
    Familia(
        "orgaosDeputados",
        "orgaos-deputados",
        "Membros dos órgãos",
        "legislatura",
        51,
    ),
    _snapshot("legislaturas", "legislaturas", "Legislaturas"),
    # Fora do conjunto padrão: entram no catálogo e baixam em releases seguintes.
    _anual("eventos", "eventos", "Eventos", 1991, r1=False),
    _anual("eventosOrgaos", "eventos-orgaos", "Órgãos dos eventos", 1991, r1=False),
    _anual(
        "eventosPresencaDeputados",
        "eventos-presenca-deputados",
        "Presença em eventos",
        1991,
        r1=False,
    ),
    _anual(
        "eventosRequerimentos",
        "eventos-requerimentos",
        "Requerimentos dos eventos",
        1997,
        r1=False,
    ),
    _anual("licitacoes", "licitacoes", "Licitações", 1999, r1=False),
    _anual(
        "licitacoesContratos",
        "licitacoes-contratos",
        "Contratos das licitações",
        1999,
        r1=False,
    ),
    _anual("licitacoesItens", "licitacoes-itens", "Itens das licitações", 1999, False),
    _anual(
        "licitacoesPedidos",
        "licitacoes-pedidos",
        "Pedidos das licitações",
        1999,
        r1=False,
    ),
    _anual(
        "licitacoesPropostas",
        "licitacoes-propostas",
        "Propostas das licitações",
        1999,
        r1=False,
    ),
    _snapshot("funcionarios", "funcionarios", "Funcionários", r1=False),
    _snapshot("grupos", "grupos", "Grupos", r1=False),
    _snapshot("gruposHistorico", "grupos-historico", "Histórico dos grupos", False),
    _snapshot("gruposMembros", "grupos-membros", "Membros dos grupos", r1=False),
    _snapshot(
        "legislaturasMesas", "legislaturas-mesas", "Mesas das legislaturas", r1=False
    ),
    _snapshot("tecadCategorias", "tecad-categorias", "Categorias do TECAD", r1=False),
    _snapshot("tecadTermos", "tecad-termos", "Termos do TECAD", r1=False),
)


def legislatura_corrente(hoje: dt.date | None = None) -> int:
    """Legislatura em curso (a 57ª vai de fev/2023 a jan/2027)."""
    hoje = hoje or dt.date.today()
    return LEGISLATURA_REFERENCIA + (hoje.year - ANO_LEGISLATURA_REFERENCIA) // 4


def legislatura_maxima(hoje: dt.date | None = None) -> int:
    """Maior legislatura que a fonte já publica.

    A fonte publica a legislatura seguinte logo depois da eleição (em dez/2026
    já existe ``orgaosDeputados-L58``).
    """
    hoje = hoje or dt.date.today()
    return LEGISLATURA_REFERENCIA + (hoje.year + 1 - ANO_LEGISLATURA_REFERENCIA) // 4

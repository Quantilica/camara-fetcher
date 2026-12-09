"""Cliente HTTP do camara-fetcher: o do SDK, mais a política dos hosts da Câmara.

Os dois hosts (arquivos e cota) respondem por um proxy que manda
``Retry-After: 30`` em toda resposta. O fetcher não mede um limite fixo: usa um
ritmo de uma requisição por segundo por host (o padrão para fonte nova), no
máximo duas transferências simultâneas por host e, se vier um 429 (inclusive
com corpo HTML), pausa o host inteiro, usando o ``Retry-After`` quando o
servidor o manda e dobrando a pausa a cada 429 seguido quando não manda.
"""

from __future__ import annotations

from quantilica.cli.sdk import default_client
from quantilica.core.http import HostPolicy, HttpClient

from .constants import ARQUIVOS_HOST, COTA_HOST

__all__ = ["camara_client", "host_policies"]

INTERVALO = 1.0
"""Segundos entre requisições a um mesmo host."""
PAUSA_429 = 30.0
"""Pausa inicial do host depois de um 429 sem ``Retry-After``."""
PAUSA_MAXIMA = 300.0


def host_policies(
    *,
    intervalo: float = INTERVALO,
    pausa_429: float = PAUSA_429,
    pausa_maxima: float = PAUSA_MAXIMA,
    hosts: tuple[str, ...] = (ARQUIVOS_HOST, COTA_HOST),
) -> dict[str, HostPolicy]:
    """A política de cada host da fonte (pacing, concorrência e backoff de 429)."""
    politica = HostPolicy(
        min_interval=intervalo,
        max_concurrency=2,
        burst=1,
        backoff_base=pausa_429,
        backoff_max=pausa_maxima,
    )
    return dict.fromkeys(hosts, politica)


def camara_client() -> HttpClient:
    """O ``default_client()`` do SDK, com a política de host da Câmara."""
    client = default_client()
    client.host_policies = host_policies()
    return client

"""Pytest configuration and fixtures for camara-fetcher.

``fonte`` sobe um servidor HTTP local que imita a Câmara: serve arquivos com
``Last-Modified`` e ``ETag`` à escolha do teste (para simular a regeração
noturna) e recusa com 429 em HTML quando o teste manda. Nada sai para a rede.
"""

from __future__ import annotations

import datetime as dt
import email.utils
import threading
from collections.abc import Iterator
from dataclasses import dataclass, field
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import pytest
from quantilica.core.http import HttpClient

FIXTURES = Path(__file__).parent / "fixtures"
HTML_429 = b"<html><body><h1>429 Too Many Requests</h1></body></html>"


@dataclass
class Recurso:
    corpo: bytes
    last_modified: dt.datetime
    etag: str
    tipo: str = "application/octet-stream"


@dataclass
class Fonte:
    """Servidor falso da Câmara."""

    porta: int = 0
    recursos: dict[str, Recurso] = field(default_factory=dict)
    pedidos: list[tuple[str, str]] = field(default_factory=list)
    recusas: dict[str, list[dict[str, str]]] = field(default_factory=dict)

    def servir(
        self,
        caminho: str,
        corpo: bytes,
        last_modified: dt.datetime,
        etag: str | None = None,
        tipo: str = "application/octet-stream",
    ) -> str:
        etag = etag or f'"{int(last_modified.timestamp()):x}-{len(corpo):x}"'
        self.recursos[caminho] = Recurso(corpo, last_modified, etag, tipo)
        return self.url(caminho)

    def recusar(self, caminho: str, vezes: int, **cabecalhos: str) -> None:
        """Os próximos ``vezes`` pedidos ao caminho recebem 429 com corpo HTML."""
        self.recusas[caminho] = [dict(cabecalhos) for _ in range(vezes)]

    def url(self, caminho: str) -> str:
        return f"http://127.0.0.1:{self.porta}{caminho}"

    def contar(self, metodo: str, caminho: str) -> int:
        return sum(1 for m, c in self.pedidos if (m, c) == (metodo, caminho))


def _handler(fonte: Fonte) -> type[BaseHTTPRequestHandler]:
    class Handler(BaseHTTPRequestHandler):
        protocol_version = "HTTP/1.1"

        def log_message(self, *args: object) -> None:
            return

        def _responder(self, metodo: str) -> None:
            caminho = self.path.split("?")[0]
            fonte.pedidos.append((metodo, caminho))
            fila = fonte.recusas.get(caminho)
            if fila:
                extra = fila.pop(0)
                self.send_response(429)
                self.send_header("Content-Type", "text/html")
                self.send_header("Content-Length", str(len(HTML_429)))
                for chave, valor in extra.items():
                    self.send_header(chave.replace("_", "-"), valor)
                self.end_headers()
                if metodo == "GET":
                    self.wfile.write(HTML_429)
                return
            recurso = fonte.recursos.get(caminho)
            if recurso is None:
                self.send_response(404)
                self.send_header("Content-Length", "0")
                self.end_headers()
                return
            self.send_response(200)
            self.send_header("Content-Type", recurso.tipo)
            self.send_header("Content-Length", str(len(recurso.corpo)))
            self.send_header(
                "Last-Modified",
                email.utils.format_datetime(recurso.last_modified, usegmt=True),
            )
            self.send_header("ETag", recurso.etag)
            self.end_headers()
            if metodo == "GET":
                self.wfile.write(recurso.corpo)

        def do_GET(self) -> None:
            self._responder("GET")

        def do_HEAD(self) -> None:
            self._responder("HEAD")

    return Handler


@pytest.fixture
def fonte() -> Iterator[Fonte]:
    estado = Fonte()
    servidor = ThreadingHTTPServer(("127.0.0.1", 0), _handler(estado))
    estado.porta = servidor.server_address[1]
    thread = threading.Thread(target=servidor.serve_forever, daemon=True)
    thread.start()
    try:
        yield estado
    finally:
        servidor.shutdown()
        servidor.server_close()
        thread.join(timeout=5)


@pytest.fixture
def cliente() -> Iterator[HttpClient]:
    """Cliente do SDK contra o servidor local, sem pausas longas."""
    with HttpClient(
        timeout=10, attempts=3, retry_base_delay=0.01, emulate_browser=True
    ) as c:
        yield c


def fixture_csv(dataset_id: str) -> bytes:
    """O CSV de exemplo do dataset (cabeçalho real, linhas sintéticas)."""
    return (FIXTURES / f"{dataset_id}.csv").read_bytes()


def construir_bruto(raiz: Path, carimbo: str = "20261201", ano: int = 2024) -> Path:
    """Monta um bruto com um arquivo de cada dataset do R1, como a coleta grava."""
    import zipfile

    from camara_fetcher.constants import FAMILIAS

    for familia in FAMILIAS:
        if not familia.r1:
            continue
        pasta = raiz / familia.dataset_id
        pasta.mkdir(parents=True, exist_ok=True)
        csv = fixture_csv(familia.dataset_id)
        if familia.tipo == "ano":
            (pasta / f"{familia.dataset_id}_{ano}@{carimbo}.csv").write_bytes(csv)
        elif familia.tipo == "cota":
            destino = pasta / f"{familia.dataset_id}_{ano}@{carimbo}.zip"
            with zipfile.ZipFile(destino, "w") as zf:
                zf.writestr(f"Ano-{ano}.csv", csv)
        elif familia.tipo == "legislatura":
            (pasta / f"{familia.dataset_id}_L57@{carimbo}.csv").write_bytes(csv)
        else:
            (pasta / f"{familia.dataset_id}@{carimbo}.csv").write_bytes(csv)
    return raiz

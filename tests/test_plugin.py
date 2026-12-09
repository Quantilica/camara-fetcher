"""Plugin do FetcherApp: comandos, política de frescor e catálogo no ``list``."""

from __future__ import annotations

from quantilica.core.sync import FreshnessPolicy
from typer.testing import CliRunner

from camara_fetcher.plugin import CamaraFetcherApp, app, fetcher

runner = CliRunner()


def test_fetcher_e_do_tipo_da_camara() -> None:
    assert isinstance(fetcher, CamaraFetcherApp)
    assert fetcher.source_id == "camara"
    assert fetcher.info.cadencia == "daily"
    assert fetcher.freshness_policy == FreshnessPolicy.HEAD_OR_MANIFEST


def test_comandos_do_sdk_e_do_lake() -> None:
    nomes = {c.name or c.callback.__name__ for c in app.registered_commands}
    assert {"sync", "check", "list", "convert", "pipeline"} <= nomes


def test_list_mostra_tudo_inclusive_o_que_nao_baixa() -> None:
    resultado = runner.invoke(app, ["list"])
    assert resultado.exit_code == 0, resultado.output
    assert "cota-parlamentar" in resultado.output
    assert "licitacoes-itens" in resultado.output  # fora da primeira versão
    assert "historico" in resultado.output
    assert "dataset(s) no catálogo" in resultado.output

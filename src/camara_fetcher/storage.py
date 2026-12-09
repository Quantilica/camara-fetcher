"""Layout do bruto do camara-fetcher.

``<saída>/<dataset_id>/<dataset_id>[_<período>]@AAAAMMDD.<ext>``, onde o período
é o ano (``2024``) ou a legislatura (``L57``) e o arquivo único (``deputados``)
não tem período. O carimbo ``@AAAAMMDD`` é o ``Last-Modified`` da fonte, que a
Câmara regera toda noite: a coleta só guarda uma versão nova quando o conteúdo
mudou (ver :mod:`camara_fetcher.regeneracao`).
"""

from __future__ import annotations

import datetime as dt
from pathlib import Path
from typing import Any

from quantilica.core.storage import (
    BaseDataRepository,
    build_stamped_filename,
    stamp_filename,
)

__all__ = ["DataRepository"]


def _periodo(entry: dict[str, Any]) -> str | None:
    if entry.get("legislatura") is not None:
        return f"L{int(entry['legislatura'])}"
    if entry.get("year") is not None:
        return str(int(entry["year"]))
    return None


class DataRepository(BaseDataRepository):
    """Gerencia o armazenamento local dos brutos da Câmara."""

    def __init__(self, root: Path | str) -> None:
        super().__init__(root)

    def path_for_entry(
        self,
        entry: dict[str, Any],
        *,
        last_modified: dt.date | None = None,
    ) -> Path:
        """Caminho local de uma entrada do catálogo."""
        group = entry.get("group", "default")
        ext = entry.get("ext", "csv")
        base_id = entry.get("base_id", entry.get("id", "dataset"))
        periodo = _periodo(entry)
        if periodo is None:
            filename = stamp_filename(base_id, ext, last_modified)
        else:
            filename = build_stamped_filename(
                base_id, periodo, ext=ext, timestamp=last_modified
            )
        return self.storage.path_for(f"{group}/{filename}")

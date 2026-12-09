"""Coletor e conversor Lake Hive dos dados abertos da Câmara dos Deputados."""

from importlib.metadata import PackageNotFoundError, version

try:
    __version__ = version("camara-fetcher")
except PackageNotFoundError:
    __version__ = "0.0.0"

__all__ = ["__version__"]

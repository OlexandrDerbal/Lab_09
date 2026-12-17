from functools import lru_cache

from .catalog import Catalog, statistics


class Report:
    def __init__(self, rows: Catalog):
        self._rows = rows
        self.read = lru_cache(maxsize=1)(self._calculate)

    def _calculate(self) -> tuple[tuple[str, tuple[int, int]], ...]:
        return tuple(statistics(self._rows).items())

    def replace(self, rows: Catalog) -> None:
        self._rows = rows
        self.read.cache_clear()

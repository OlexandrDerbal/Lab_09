from typing import cast
import numpy as np
from numpy.typing import NDArray

from .catalog import Catalog

Array = NDArray[np.int64]


def columns(rows: Catalog) -> tuple[Array, Array]:
    prices = np.fromiter((p.price for p in rows), np.int64, len(rows))
    units = np.fromiter((p.quantity for p in rows), np.int64, len(rows))
    return prices, units


def value(prices: Array, units: Array) -> int:
    return int((prices * units).sum(dtype=np.int64))


def changed(prices: Array) -> list[int]:
    return cast(list[int], ((prices * 105 + 50) // 100).tolist())

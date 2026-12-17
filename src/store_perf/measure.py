import tracemalloc
from collections.abc import Callable
from statistics import mean
from time import perf_counter
from typing import TypeVar

T = TypeVar("T")


def measure(fn: Callable[[], T], expected: T) -> tuple[list[float], float, int]:
    assert fn() == expected
    times = []
    for _ in range(5):
        start = perf_counter()
        result = fn()
        times.append((perf_counter() - start) * 1000)
        assert result == expected
        del result
    tracemalloc.start()
    try:
        out = fn()
        peak = tracemalloc.get_traced_memory()[1]
    finally:
        tracemalloc.stop()
    assert out == expected
    return times, mean(times), peak

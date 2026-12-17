import pytest

from store_perf.cache import Report
from store_perf.catalog import Item, generate, reprice, search, sort_price, statistics, stock
from store_perf.measure import measure
from store_perf.parallel import parallel, processes, race, threaded
from store_perf.vector import changed, columns, value


def test_reference():
    a = Item("Миша", "Техніка", 45050, 4)
    b = Item("Кабель", "Аксесуари", 9500, 0)
    c = Item("Екран", "Техніка", 110, 2)
    rows = (a, b, c)
    assert stock(rows) == 180420
    assert reprice(rows) == [47303, 9975, 116]
    assert statistics(rows) == {"Техніка": (6, 180420), "Аксесуари": (0, 0)}
    assert search(rows, "МИШ") == [a]
    assert sort_price(rows) == [c, b, a]


@pytest.mark.parametrize("size", [0, 1, 17, 100000])
def test_numpy(size):
    rows = generate(size)
    prices, units = columns(rows)
    assert value(prices, units) == stock(rows)
    assert changed(prices) == reprice(rows)


@pytest.mark.parametrize("maker", [threaded, processes])
def test_pools(maker):
    with maker(3) as pool:
        for size in [0, 1, 17, 1000]:
            rows = generate(size)
            assert parallel(pool, rows, 3, "stock") == stock(rows)
            assert parallel(pool, rows, 3, "reprice") == reprice(rows)


def test_lock():
    assert race(False) == 9
    assert race(True) == 8


def test_invalidation():
    rows = generate(20)
    report = Report(rows)
    assert dict(report.read()) == statistics(rows)
    assert report.read() == report.read()
    assert report.read.cache_info().hits == 2
    more = rows + (Item("Миша", "Техніка", 45050, 4),)
    report.replace(more)
    assert report.read.cache_info().currsize == 0
    assert dict(report.read()) == statistics(more) != statistics(rows)


def test_benchmark():
    times, avg, peak = measure(lambda: stock(generate(5)), stock(generate(5)))
    assert len(times) == 5 and avg > 0 and peak > 0

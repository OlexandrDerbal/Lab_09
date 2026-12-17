import cProfile
import pstats
from pathlib import Path

from .catalog import Catalog, generate, reprice, search, sort_price, statistics, stock

OUT = Path("reports/lab09")


def workload(rows: Catalog) -> None:
    stock(rows)
    statistics(rows)
    search(rows)
    reprice(rows)
    sort_price(rows)


def profile(rows: Catalog) -> None:
    OUT.mkdir(exist_ok=True, parents=True)
    profiler = cProfile.Profile()
    profiler.runcall(workload, rows)
    with (OUT / "profile.txt").open("w", encoding="utf8") as stream:
        pstats.Stats(profiler, stream=stream).strip_dirs().sort_stats("cumulative").print_stats()


if __name__ == "__main__":
    profile(generate(300_000))

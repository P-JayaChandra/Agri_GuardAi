"""Lazy loader for the full synthetic scenario catalog (base file + generated parts).
Generated data only: not field observations, diagnoses, or treatment advice.
"""
import importlib

PARTS = ["data.catalog_parts.part_%02d" % i for i in range(1, 5)]


def iter_scenarios():
    """Yield every scenario tuple without holding all parts in memory at once."""
    base = importlib.import_module("data.synthetic_scenario_catalog")
    yield from base.SCENARIOS
    for name in PARTS:
        mod = importlib.import_module(name)
        yield from mod.SCENARIOS


def count_scenarios():
    return sum(1 for _ in iter_scenarios())


if __name__ == "__main__":
    print(count_scenarios())

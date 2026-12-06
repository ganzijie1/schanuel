#!/usr/bin/env python3
"""Exact Smith audit of the deep, forced-content-saturated normal tail."""

from importlib.util import module_from_spec, spec_from_file_location
from math import lcm, prod
from pathlib import Path

HERE = Path(__file__).parent


def load(name, filename):
    spec = spec_from_file_location(name, HERE / filename)
    mod = module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


an = load("periodic_hermite_analyzer",
          "analyze-periodic-hermite-ferrers-minors.py")
rees = load("primitive_rees", "check-split-primitive-rees-to-first-leaf.py")
scan = rees.scan


def record(D):
    h = scan.ceil_two_thirds(D) + 1
    T = scan.tau(D) - h
    high, rational = an.top_matrix(D, h, None)
    denominator = 1
    for value in rational.entries():
        denominator = lcm(denominator, int(value.denominator))
    primitive, forced = rees.primitive_matrix(rational, D, T)
    smith = rees.smith_diagonal(primitive)
    determinant_divisor = prod(smith)
    large_part = rees.remove_small_primes(determinant_divisor, D)
    adjacent_divisor = prod(smith[:-1])
    adjacent_large_part = rees.remove_small_primes(adjacent_divisor, D)
    return {
        "D": D,
        "h": h,
        "T": T,
        "shape": (primitive.nrows(), primitive.ncols()),
        "forced": forced,
        "common_denominator": denominator,
        "denominator_large_part": rees.remove_small_primes(denominator, D),
        "smith": smith,
        "maximal_divisor": determinant_divisor,
        "large_part": large_part,
        "adjacent_divisor": adjacent_divisor,
        "adjacent_large_part": adjacent_large_part,
        "high": high,
    }


def main():
    records = [record(D) for D in range(11, 15)]
    for item in records:
        print(item)
        assert item["large_part"] == 1, item
        assert item["adjacent_large_part"] == 1, item
        assert item["denominator_large_part"] == 1, item

    # Note 1519: no common coordinate 3-minor at D=14, while the full
    # determinantal ideal is a unit after localising at 14!.
    last = records[-1]
    assert last["shape"] == (3, 42)
    print("PASS: D=11..14 primitive complete-tail maximal-minor ideals")
    print("      are units over Z[1/D!], including non-coordinate D=14")


if __name__ == "__main__":
    main()

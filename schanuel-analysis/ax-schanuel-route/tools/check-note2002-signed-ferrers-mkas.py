#!/usr/bin/env python3
"""Exact checks for Note 2002's primitive signed-Ferrers audit."""

import argparse
import importlib.util
from pathlib import Path

import mpmath as mp


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "search1998", HERE / "search-note1998-signed-ferrers-mkas.py"
)
SEARCH = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(SEARCH)


RECORDS = [
    ((3, 1, 0, 3, (1, 2, 3), (1, 2), (0, 2), 1),
     (840, -356, 1, 6), 12, 889056000, 0.16648663296209615),
    ((4, 1, 0, 3, (0, 1, 2, 3), (0, 0), (0, 1), -1),
     (-2360, -36612, 38628, -13085, 1452), 432,
     1270080000, 0.7592276943993516),
    ((5, 2, 0, 3, (0, 1, 2, 3, 4), (2, 1), (2, 2), -1),
     (-252000, 1611420, -2784307, 1867471, -541396, 57240),
     3360, 1758426061161369600000, 0.7061824115785845),
    ((6, 2, 0, 4, (0, 1, 2, 3, 4, 5), (0, 0), (0, 1), -1),
     (28374312960, 333040896000, -462658404186, 204049412356,
      -23119625639, -5343554358, 1095202296),
     215040, 1721536003934208000000, 0.8227961557641386),
]


def check_records():
    for parameters, coefficients, content, denominator, energy in RECORDS:
        result = SEARCH.packet(*parameters)
        assert result["coefficients"] == coefficients
        assert result["content"] == content
        assert result["denominator_product"] == denominator
        assert abs(result["energy"] - energy) < 1e-14
        assert result["energy"] > 0


def check_proportional_failure():
    expected = [
        0.16648663296209615,
        2.1210326956890504,
        2.6002186232807816,
    ]
    for scale, energy in enumerate(expected, 1):
        result = SEARCH.packet(
            3 * scale, scale, 0, 3 * scale,
            tuple(range(scale, 4 * scale)),
            (scale, 2 * scale), (0, 2 * scale), 1,
        )
        assert abs(result["energy"] - energy) < 1e-13


def check_parameter_count():
    # n-subsets of an (n+2)-set, n centres, 3 h, 3 C,
    # 9*8 ordered distinct beta weights, and two signs.
    total = sum(((n + 2) * (n + 1) // 2) * n * 3 * 3 * 9 * 8 * 2
                for n in range(3, 7))
    assert total == 470448


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--exhaustive-small", action="store_true")
    args = parser.parse_args()
    mp.mp.dps = 100
    check_records()
    check_proportional_failure()
    check_parameter_count()
    if args.exhaustive_small:
        best = SEARCH.search(3, 4, 1, 2)
        assert best[0]["coefficients"] == (840, -356, 1, 6)
        assert best[0]["energy"] > 0
    print("PASS note 2002 signed/nonconsecutive primitive MKAS audit")
    print("  exact best ledgers n=3..6")
    print("  n=3 content=12, denominator product=889056000")
    print("  bounded-window tuple count=470448")
    print("  proportional energies increase: 0.16649, 2.12103, 2.60022")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Closed flag formula for Cartier standard monomials and terminal coverage."""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path


_PATH = Path(__file__).with_name("analyze-newton-staircase.py")
_SPEC = importlib.util.spec_from_file_location("newton_staircase", _PATH)
assert _SPEC is not None and _SPEC.loader is not None
_N = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(_N)


def epsilon(residue: int, d: int) -> int:
    result = ((residue - d) % 4) // 2
    assert result in (0, 1)
    return result


def flag_complements(L: int, residue: int):
    values = list(range(residue % 2, 2 * L + 1, 2))
    top = values[-1]
    increments = {
        d: (L + 1 - epsilon(residue, d) if d == top else 2 - epsilon(residue, d))
        for d in values
    }
    intervals = {}
    cumulative_rank = 0
    for d in reversed(values):
        cumulative_rank += increments[d]
        eps = epsilon(residue, d)
        left = (d + 2 * eps - residue) // 4
        intervals[d] = set(range(left, left + cumulative_rank))
    complements = {}
    for index, d in enumerate(values):
        following = set() if index == len(values) - 1 else intervals[values[index + 1]]
        complements[d] = intervals[d] - following
        assert len(complements[d]) == increments[d]
    return complements, intervals


def standard_points(L: int, first_residue: int, second_residue: int):
    first, _first_flags = flag_complements(L, first_residue)
    second, _second_flags = flag_complements(L, second_residue)
    return {
        (a, b)
        for first_d, first_degrees in first.items()
        for second_d, second_degrees in second.items()
        if first_d + second_d >= 2 * L
        for a in first_degrees
        for b in second_degrees
    }


def predicted_total(L: int) -> int:
    return 41 * L * L - 10 * L + 5


def terminal_contains(L: int, residue, point, terminal):
    first_residue, second_residue = residue
    a, b = point
    first = 4 * a + first_residue
    second = 4 * b + second_residue
    q_numerator = first + second - 2 * L
    n_numerator = first - second
    assert q_numerator % 2 == 0 and n_numerator % 2 == 0
    q = q_numerator // 2
    n = n_numerator // 2
    if q < 0:
        return False
    if q < terminal["jets"]:
        block = q // (2 * L + 1)
        depth = (3 * block + 1) // 2
        return min(first, second) >= depth
    if q != terminal["jets"]:
        return False
    rows, _data = _N.selected_rows(L)
    return (q, n) in set(rows)


def profile(L: int):
    terminal = _N.terminal_data(L)
    blocks = []
    total = 0
    all_covered = True
    maximum_q = -1
    for first_residue in range(4):
        for second_residue in range(4):
            if first_residue % 2 != second_residue % 2:
                continue
            residue = (first_residue, second_residue)
            points = standard_points(L, *residue)
            missing = [
                point for point in points if not terminal_contains(L, residue, point, terminal)
            ]
            q_values = [
                (4 * a + first_residue + 4 * b + second_residue - 2 * L) // 2
                for a, b in points
            ]
            maximum_q = max(maximum_q, max(q_values))
            blocks.append(
                {
                    "residue": residue,
                    "standard_monomials": len(points),
                    "missing_terminal_rows": len(missing),
                }
            )
            total += len(points)
            all_covered = all_covered and not missing
    return {
        "L": L,
        "blocks": blocks,
        "total_standard_monomials": total,
        "closed_formula": predicted_total(L),
        "formula_matches": total == predicted_total(L),
        "terminal_order": terminal["jets"],
        "maximum_standard_order": maximum_q,
        "all_standard_monomials_selected": all_covered,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("degrees", nargs="*", type=int, default=list(range(2, 11)))
    args = parser.parse_args()
    for degree in args.degrees:
        print(profile(degree), flush=True)

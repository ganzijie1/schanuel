#!/usr/bin/env python3
"""Exact Pascal-tail frames for the primitive first-Bockstein matrix.

This is a finite diagnostic.  It searches, in the fixed high-Ferrers column
order, for the shortest boundary prefix whose column lattice is primitive
after localising at D!.  The prefix is allowed to be rectangular: already at
D=5 the right inverse is genuinely Bezout/non-coordinate.  No finite success
is promoted to an all-D theorem.
"""

from __future__ import annotations

from argparse import ArgumentParser
from importlib.util import module_from_spec, spec_from_file_location
from math import comb, prod
from pathlib import Path

from flint import fmpq_mat, fmpz_mat


HERE = Path(__file__).parent


def load(name: str, filename: str):
    spec = spec_from_file_location(name, HERE / filename)
    module = module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


deep = load("deep_primitive_smith", "check-deep-primitive-normal-smith.py")


def pascal_frame(labels: list[tuple[int, int]]) -> fmpz_mat:
    """Block inverse of Hasse evaluation at K=1 on consecutive K tails."""
    size = len(labels)
    answer = [[0] * size for _ in range(size)]
    by_v: dict[int, list[tuple[int, int]]] = {}
    for index, (q, v) in enumerate(labels):
        by_v.setdefault(v, []).append((q, index))
    for entries in by_v.values():
        entries.sort()
        qs = [q for q, _ in entries]
        indices = [index for _, index in entries]
        assert qs == list(range(qs[0], qs[0] + len(qs)))
        evaluation = fmpz_mat([
            [comb(q, derivative) for q in qs]
            for derivative in range(len(qs))
        ])
        inverse = fmpq_mat(evaluation).inv()
        for a, row in enumerate(indices):
            for b, column in enumerate(indices):
                value = inverse[a, b]
                assert int(value.denominator) == 1
                answer[row][column] = int(value.numerator)
    return fmpz_mat(answer)


def select_columns(matrix: fmpz_mat, columns: list[int]) -> fmpz_mat:
    return fmpz_mat([
        [int(matrix[i, j]) for j in columns]
        for i in range(matrix.nrows())
    ])


def localized_primitive(matrix: fmpz_mat, D: int) -> tuple[bool, list[int]]:
    diagonal = matrix.snf()
    count = min(matrix.nrows(), matrix.ncols())
    invariants = [abs(int(diagonal[i, i])) for i in range(count)]
    if not invariants or any(value == 0 for value in invariants):
        return False, invariants
    return deep.rees.remove_small_primes(prod(invariants), D) == 1, invariants


def shortest_primitive_prefix(matrix: fmpz_mat, D: int) -> list[int]:
    for stop in range(matrix.nrows(), matrix.ncols() + 1):
        columns = list(range(stop))
        primitive, invariants = localized_primitive(
            select_columns(matrix, columns), D
        )
        if primitive and len(invariants) == matrix.nrows():
            return columns
    return []


def audit(D: int) -> dict:
    h = deep.scan.ceil_two_thirds(D) + 1
    T = deep.scan.tau(D) - h
    labels, rational = deep.an.top_matrix(D, h, None)
    primitive, forced = deep.rees.primitive_matrix(rational, D, T)
    transformed = primitive * pascal_frame(labels)
    chosen = shortest_primitive_prefix(transformed, D)
    selected = select_columns(transformed, chosen)
    is_unit, invariants = localized_primitive(selected, D)
    central = [j for j, (_, v) in enumerate(labels) if v == 0]
    central_unit, central_invariants = localized_primitive(
        select_columns(transformed, central), D
    )
    return {
        "D": D,
        "shape": (primitive.nrows(), primitive.ncols()),
        "forced": forced,
        "chosen": [labels[j] for j in chosen],
        "complete": bool(chosen) and is_unit,
        "prefix_width": len(chosen),
        "invariants": invariants,
        "central_columns": len(central),
        "central_primitive": central_unit,
        "central_invariants": central_invariants,
    }


def main() -> None:
    parser = ArgumentParser()
    parser.add_argument("--from-D", type=int, default=5)
    parser.add_argument("--through-D", type=int, default=26)
    args = parser.parse_args()
    for D in range(args.from_D, args.through_D + 1):
        record = audit(D)
        print(record)
        assert record["complete"], record
    print("PASS (finite only): exact Pascal boundary staircases are A_D-unit")


if __name__ == "__main__":
    main()

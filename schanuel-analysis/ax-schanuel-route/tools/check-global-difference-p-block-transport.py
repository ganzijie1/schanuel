#!/usr/bin/env python3
"""Raw p-block initials and their exact Newton/Ferrers transport."""

from __future__ import annotations

from importlib.util import module_from_spec, spec_from_file_location
from functools import cache
from math import comb, factorial
from pathlib import Path

import sympy as sp


PATH = Path(__file__).with_name("check-fat-grid-associated-graded-h0.py")
SPEC = spec_from_file_location("fat_grid_transport", PATH)
fat = module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(fat)


@cache
def stirling2(n: int, r: int) -> int:
    if n == r == 0:
        return 1
    if n == 0 or r == 0 or r > n:
        return 0
    return stirling2(n - 1, r - 1) + r * stirling2(n - 1, r)


def p_block_terms(q: int, r: int, p: int) -> dict[int, int]:
    """The Stirling expansion of Delta^r K^q modulo p."""
    a, b = divmod(q, p)
    assert 0 <= a < p and 0 <= b < p and 0 <= r < p
    answer: dict[int, int] = {}
    for c in range(a + 1):
        for d in range(b + 1):
            coefficient = (comb(a, c) * comb(b, d) * factorial(r)
                           * stirling2(c + d, r)) % p
            exponent = (a - c) * p + b - d
            answer[exponent] = (answer.get(exponent, 0) + coefficient) % p
    return {degree: value for degree, value in answer.items() if value}


def p_block_initial(q: int, r: int, p: int) -> tuple[int, int] | None:
    a, b = divmod(q, p)
    if r >= p or r > a + b:
        return None
    d = min(b, r)
    c = r - d
    exponent = (a - c) * p + b - d
    coefficient = factorial(r) * comb(a, c) * comb(b, d) % p
    assert coefficient
    return exponent, coefficient


def direct_difference(q: int, r: int, p: int) -> dict[int, int]:
    # Standard monomial formula, independent of the p-block expansion:
    # Delta^r K^q=sum_(n>=r) C(q,n) r! S(n,r) K^(q-n).
    answer = {}
    for n in range(r, q + 1):
        coefficient = comb(q, n) * factorial(r) * stirling2(n, r) % p
        if coefficient:
            answer[q - n] = coefficient
    return answer


def raw_identity_audit() -> None:
    for p in (3, 5, 7, 11):
        for q in range(p * p):
            for r in range(p):
                actual = direct_difference(q, r, p)
                formula = p_block_terms(q, r, p)
                assert actual == formula, (p, q, r)
                initial = p_block_initial(q, r, p)
                if initial is None:
                    assert not actual
                else:
                    assert max(actual) == initial[0]
                    assert actual[initial[0]] == initial[1]

        # Frobenius makes the p-th difference identically zero.
        for q in range(p * p):
            assert not direct_difference(q, p, p)


def transported_horizontal(D: int, r: int):
    """Delta_K^r from A_D to the S-shifted A_(D-r) Ferrers basis."""
    source_monomials = fat.monomials(D)
    target_monomials = fat.monomials(D - r)
    vertices = [(s, k, j) for s in range(D + 1)
                for k in range(s + 1) for j in range(D - s + 1)]
    targets = [(s, k, j) for s in range(r, D + 1)
               for k in range(s - r + 1) for j in range(D - s + 1)]
    source_evaluation = fat.evaluation(source_monomials, vertices)
    target_evaluation = fat.evaluation(target_monomials, targets)
    vertex_index = {label: i for i, label in enumerate(vertices)}
    incidence = sp.zeros(len(targets), len(vertices))
    for row, (s, k, j) in enumerate(targets):
        for t in range(r + 1):
            incidence[row, vertex_index[s, k + t, j]] = (
                (-1) ** (r - t) * comb(r, t)
            )
    transported = target_evaluation.inv() * incidence * source_evaluation
    return source_monomials, target_monomials, transported


def mod_p(value, p: int) -> int:
    value = sp.Rational(value)
    return int(value.p) * pow(int(value.q), -1, p) % p


def transport_audit() -> None:
    statistics = []
    for D, p in ((4, 5), (5, 7), (6, 7)):
        for r in range(1, min(D, p - 1) + 1):
            source, target, matrix = transported_horizontal(D, r)
            target_index = {label: i for i, label in enumerate(target)}
            survived = outside = vanished = 0
            for column, (q, v) in enumerate(source):
                if q < p:
                    continue
                initial = p_block_initial(q, r, p)
                if initial is None:
                    continue
                q_initial, coefficient = initial
                if (q_initial, v) in target_index:
                    survived += 1
                    value = mod_p(matrix[target_index[q_initial, v], column], p)
                    assert value == coefficient, (D, p, r, q, v)
                else:
                    outside += 1
                    nonzero = any(mod_p(matrix[row, column], p)
                                  for row in range(matrix.rows))
                    vanished += not nonzero
            statistics.append((D, p, r, survived, outside, vanished))

    # A missing raw pivot can be relocated by target normal form.
    source, target, matrix = transported_horizontal(5, 1)
    column = source.index((10, 0))
    assert p_block_initial(10, 1, 7) == (9, 3)
    assert (9, 0) not in target
    assert mod_p(matrix[target.index((7, 2)), column], 7) == 6

    # Or it can cancel completely after restriction to the smaller grid.
    source, target, matrix = transported_horizontal(6, 6)
    column = source.index((13, 0))
    assert p_block_initial(13, 6, 7) == (7, 6)
    assert (7, 0) not in target
    assert all(mod_p(matrix[row, column], 7) == 0 for row in range(matrix.rows))

    assert any(outside for _, _, _, _, outside, _ in statistics)
    assert any(vanished for _, _, _, _, _, vanished in statistics)
    print("transport statistics (D,p,r,survived,outside,vanished)")
    for record in statistics:
        print(record)


def main() -> None:
    raw_identity_audit()
    transport_audit()
    print("PASS: raw p-block initial theorem for q<p^2")
    print("PASS: standard Ferrers pivots survive; outside pivots may move or vanish")


if __name__ == "__main__":
    main()

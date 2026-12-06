#!/usr/bin/env python3
"""Displacement and block-envelope audits for Note 1549."""

from __future__ import annotations

from argparse import ArgumentParser
from fractions import Fraction
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

import sympy as sp
from sympy.polys.matrices import DomainMatrix


PATH = Path(__file__).with_name("check-full-newton-difference-normal-form.py")
SPEC = spec_from_file_location("full_newton_normal_form", PATH)
nf = module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(nf)


def rational_newton_matrix(D: int):
    source, target, integral, scales = nf.newton_high_matrix(D, 1)
    matrix = sp.Matrix(
        integral.rows,
        integral.cols,
        lambda i, j: sp.Rational(integral[i, j], scales[j]),
    )
    return source, target, matrix


def shift(labels: list[tuple[int, int]], direction: str) -> sp.Matrix:
    index = {label: i for i, label in enumerate(labels)}
    answer = sp.zeros(len(labels))
    for column, (q, v) in enumerate(labels):
        target = (q + 1, v) if direction == "K" else (q, v + 1)
        if target in index:
            answer[index[target], column] = 1
    return answer


def exact_rank(matrix: sp.Matrix) -> int:
    return DomainMatrix.from_Matrix(matrix).rank()


def transition_support(D: int, v: int) -> list[int]:
    """Layers in the D-Newton to shifted-(D-1)-Newton basis change."""
    polynomial = nf.newton_polynomials(nf.central_order(D))[v]
    expansion = [Fraction(0)] * D
    for degree, scalar in enumerate(polynomial):
        if scalar:
            for w, coefficient in enumerate(
                nf.ordinary_power_in_newton(D - 1, 1, degree)
            ):
                expansion[w] += scalar * coefficient
    return [w for w, coefficient in enumerate(expansion) if coefficient]


def audit_bidiagonal_transition(through_D: int) -> None:
    # The central orders interlace by one node.  This finite audit checks the
    # resulting N_v^(D) in span(N_(v-1)^(D-1),N_v^(D-1)) identity.
    for D in range(2, through_D + 1):
        active = sorted({v for _, v in nf.high_monomials(D)})
        for v in active:
            support = transition_support(D, v)
            assert all(w in {max(0, v - 1), v} for w in support), (D, v, support)


def block_envelope(source, target, matrix) -> tuple[int, int, int, tuple]:
    pairs = set()
    witness = None
    for i, target_label in enumerate(target):
        for j, source_label in enumerate(source):
            if matrix[i, j]:
                w, v = target_label[1], source_label[1]
                pairs.add((w, v))
                record = (w - v, source_label, target_label)
                if witness is None or record[0] > witness[0]:
                    witness = record
    return min(w - v for w, v in pairs), max(w - v for w, v in pairs), len(pairs), witness


def rim_labels(D: int, labels: list[tuple[int, int]]) -> list[tuple[int, int]]:
    widths = nf.lengths(D)
    return [(widths[v] - 1 - q, v) for q, v in labels]


def adjacent_rim_displacement(D: int) -> tuple[int, int, int]:
    old_source, old_target, old = rational_newton_matrix(D - 1)
    new_source, new_target, new = rational_newton_matrix(D)
    old_source = rim_labels(D - 1, old_source)
    old_target = rim_labels(D - 2, old_target)
    new_source = rim_labels(D, new_source)
    new_target = rim_labels(D - 1, new_target)
    common_source = sorted(set(old_source) & set(new_source))
    common_target = sorted(set(old_target) & set(new_target))
    osi = {label: i for i, label in enumerate(old_source)}
    oti = {label: i for i, label in enumerate(old_target)}
    nsi = {label: i for i, label in enumerate(new_source)}
    nti = {label: i for i, label in enumerate(new_target)}
    displacement = sp.Matrix(
        [
            [
                new[nti[row], nsi[column]] - old[oti[row], osi[column]]
                for column in common_source
            ]
            for row in common_target
        ]
    )
    return len(common_target), len(common_source), exact_rank(displacement)


def audit(through_D: int) -> None:
    audit_bidiagonal_transition(max(through_D, 30))
    records = []
    for D in range(2, through_D + 1):
        source, target, matrix = rational_newton_matrix(D)
        k_displacement = shift(target, "K") * matrix - matrix * shift(source, "K")
        v_displacement = shift(target, "v") * matrix - matrix * shift(source, "v")
        envelope = block_envelope(source, target, matrix)
        records.append(
            (
                D,
                len(source),
                len(target),
                exact_rank(k_displacement),
                exact_rank(v_displacement),
                envelope[0],
                envelope[1],
                envelope[3][1],
                envelope[3][2],
            )
        )
        assert envelope[0] >= -1

    expected = [
        (2, 9, 4, 4, 2, -1, 1),
        (3, 17, 9, 9, 9, -1, 2),
        (4, 20, 17, 17, 13, -1, 3),
        (5, 23, 20, 20, 18, -1, 4),
        (6, 28, 23, 23, 19, -1, 5),
        (7, 29, 28, 28, 26, -1, 6),
        (8, 28, 29, 27, 24, -1, 5),
        (9, 36, 28, 28, 28, -1, 6),
        (10, 35, 36, 34, 30, -1, 7),
    ]
    if through_D >= 10:
        assert [row[:7] for row in records[:9]] == expected

    rim = [adjacent_rim_displacement(D) for D in range(3, through_D + 1)]
    if through_D >= 10:
        assert rim[:8] == [
            (4, 9, 4),
            (9, 15, 9),
            (15, 17, 15),
            (17, 20, 17),
            (20, 23, 20),
            (23, 23, 23),
            (23, 25, 23),
            (25, 29, 25),
        ]

    print("(D,source,target,rank dK,rank dv,lower,upper,upper witness source,target)")
    for record in records:
        print(record)
    print("adjacent-D rim displacement (rows,columns,rank)")
    for D, record in zip(range(3, through_D + 1), rim):
        print(D, record)
    print("PASS: central Newton transition is bidiagonal on every audited active layer")
    print("PASS: full normal form is one-sided block Hessenberg (no block below v-1)")
    print("PASS: K-displacement and adjacent-D rim displacement have growing, often full row rank")


def main() -> None:
    parser = ArgumentParser()
    parser.add_argument("--through-D", type=int, default=10)
    args = parser.parse_args()
    audit(args.through_D)


if __name__ == "__main__":
    main()

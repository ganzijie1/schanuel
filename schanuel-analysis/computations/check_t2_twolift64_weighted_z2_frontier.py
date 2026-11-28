#!/usr/bin/env python3
"""Exact audit of the weighted Z_2 frontier for T2 TwoLift64."""

from __future__ import annotations

import argparse
import gc
from functools import reduce
from math import gcd
from pathlib import Path

import sympy as sp
from sympy.polys.matrices import DomainMatrix

from check_t2_b_plus_two_augmented_transfer import (
    predefect_frame,
    regular_step,
    top_graph,
    top_matrix,
)
from t2_local_mode_pair_determinant import selected_mode_block


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T2-TWOLIFT64-WEIGHTED-Z2-FRONTIER.md"


def symbolic_odd_constraints() -> tuple[sp.Symbol, sp.Matrix]:
    j = sp.symbols("j")
    left = selected_mode_block(j, 2 * j - 2).row_join(
        selected_mode_block(j, 2 * j - 1)
    )
    right = selected_mode_block(j, 2 * j)
    selectors = sp.zeros(20, 2)
    selectors[18, 0] = selectors[19, 1] = 1
    domain_left = DomainMatrix.from_Matrix(left.T).to_field()
    domain_right = DomainMatrix.from_Matrix(selectors).convert_to(
        domain_left.domain
    )
    numerator, denominator = domain_left.solve_den_rref(domain_right)
    constraints = -numerator.to_Matrix().T * right / denominator.as_expr()
    return j, constraints.applyfunc(sp.cancel)


def polynomial_is_even(expression: sp.Expr, variable: sp.Symbol) -> bool:
    polynomial = sp.Poly(sp.expand(expression), variable)
    return all(int(coefficient) % 2 == 0 for coefficient in polynomial.all_coeffs())


def prove_constraint64() -> None:
    j, constraints = symbolic_odd_constraints()
    n = sp.symbols("n", integer=True, nonnegative=True)
    specialized = (constraints / 4).subs(j, 32 * n + 7).applyfunc(sp.cancel)
    expected = sp.Matrix([
        [0, 1, 0, 1, 0, 0, 0, 0, 0, 1],
        [1, 1, 1, 1, 0, 0, 0, 0, 0, 0],
    ])
    for row in range(2):
        for column in range(10):
            difference = sp.cancel(specialized[row, column] - expected[row, column])
            numerator, denominator = sp.fraction(difference)
            assert polynomial_is_even(numerator, n)
            denominator_poly = sp.Poly(sp.expand(denominator), n)
            assert int(denominator_poly.eval(0)) % 2 == 1
            assert all(
                int(coefficient) % 2 == 0
                for degree, coefficient in enumerate(reversed(denominator_poly.all_coeffs()))
                if degree > 0
            )
    assert expected.rank() == 2
    target_basis = sp.Matrix([
        [1, 0, 1, 0, 0, 0, 0, 0, 0, 1],
        [0, 1, 0, 1, 0, 0, 0, 0, 0, 1],
    ])
    assert (sp.Matrix([[1, 1], [1, 0]]) * expected) % 2 == target_basis


def v2(integer: int) -> int:
    value = abs(int(integer))
    if value == 0:
        return 10**9
    return (value & -value).bit_length() - 1


def rational_mod(value: sp.Rational, modulus: int) -> int:
    numerator = int(sp.numer(value)) % modulus
    denominator = int(sp.denom(value)) % modulus
    assert denominator % 2 == 1
    return numerator * pow(denominator, -1, modulus) % modulus


def graph_certificate(B: int, source: tuple[int, ...], target: tuple[int, ...]) -> None:
    frame = predefect_frame(B)
    graph = frame * frame[:4, :].inv(method="DM")
    lower = graph[4:, :]
    scaled = 16 * lower
    assert all(int(sp.denom(value)) % 2 == 1 for value in scaled)
    actual = scaled * sp.Matrix(source)
    assert tuple(rational_mod(value, 32) for value in actual) == target
    vector = sp.Matrix(source).col_join(lower * sp.Matrix(source))
    assert all(v2(sp.denom(value)) == 0 for value in vector)
    clear_caches()


def clear_caches() -> None:
    top_graph.cache_clear()
    top_matrix.cache_clear()
    regular_step.cache_clear()
    gc.collect()


def check_graph_reduction(deep: bool) -> None:
    zero = (0, 0, 0, 0, 0, 0)
    target_t = (0, 0, 0, 0, 16, 0)
    cases = [
        (13, (2, 14, 5, 0), zero, (0, 0, 4, 1), target_t),
        (77, (2, 6, 1, 0), zero, (0, 16, 0, 1), target_t),
        (141, (2, 14, 1, 0), zero, (0, 0, 0, 1), target_t),
    ]
    if deep:
        cases.extend([
            (205, (2, 14, 1, 0), zero, (0, 0, 0, 1), target_t),
            (269, (2, 14, 1, 0), zero, (0, 0, 0, 1), target_t),
        ])
    for B, source_s, target_s, source_t, target_t_case in cases:
        graph_certificate(B, source_s, target_s)
        graph_certificate(B, source_t, target_t_case)

    c1 = sp.Matrix([1, 0, 1, 0, 0, 0, 0, 0, 0, 1])
    c2 = sp.Matrix([0, 1, 0, 1, 0, 0, 0, 0, 0, 1])
    s = sp.eye(10)[:, 2]
    t = sp.eye(10)[:, 3] + sp.eye(10)[:, 8]
    assert sp.Matrix([[c1.dot(s), c1.dot(t)], [c2.dot(s), c2.dot(t)]]) == sp.eye(2)


def hensel_root(modulus_exponent: int) -> int:
    root = 0
    q = lambda value: 3 * value * value - 9 * value + 8
    assert q(root) % 8 == 0
    for exponent in range(3, modulus_exponent):
        if q(root) % (2 ** (exponent + 1)):
            root += 2**exponent
        assert q(root) % (2 ** (exponent + 1)) == 0
    return root


def check_unbounded_local_carry() -> None:
    for exponent in range(4, 21):
        root = hensel_root(exponent)
        qminus = 3 * root * root - 9 * root + 8
        assert root % 8 == 0
        assert v2(qminus) >= exponent
        qplus = 3 * root * root - 3 * root + 2
        assert v2(root) == 3 and v2(root - 2) == 1 and v2(qplus) == 1


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="ascii")
    for token in (
        "CONSTRAINT64_SATURATED_MOD2_BASIS: PROVED",
        "TWOLIFT64_TO_GRAPH_MOD32_REDUCTION: PROVED",
        "LOCAL_RAW_TRANSFER_CARRY_UNBOUNDED: PROVED",
        "GRAPHCARRY64: NOT_PROVED",
        "TWOLIFT64: NOT_PROVED",
        "SCHANUEL_PROVED: FALSE",
    ):
        assert token in text, token


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--deep", action="store_true")
    args = parser.parse_args()
    prove_constraint64()
    check_graph_reduction(args.deep)
    check_unbounded_local_carry()
    check_report_contract()
    print({
        "constraint64_saturated_mod2_basis_proved": True,
        "twolift64_to_graph_mod32_reduction_proved": True,
        "finite_graph_certificates": (13, 77, 141, 205, 269) if args.deep else (13, 77, 141),
        "local_raw_transfer_carry_unbounded": True,
        "GraphCarry64_proved": False,
        "TwoLift64_proved": False,
        "T2_TWOLIFT64_WEIGHTED_Z2_FRONTIER": "PASS",
    })


if __name__ == "__main__":
    main()

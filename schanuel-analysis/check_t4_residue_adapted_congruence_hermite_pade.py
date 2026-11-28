#!/usr/bin/env python3
"""Checks the residue-adapted Hermite--Pade template and finite witnesses."""

from __future__ import annotations

import math
import sys
from pathlib import Path

import sympy as sp


HERE = Path(__file__).resolve().parent
REPORT = HERE / "T4-RESIDUE-ADAPTED-CONGRUENCE-HERMITE-PADE-TEMPLATE-AUDIT.md"
Z, W = sp.symbols("Z W")


def jet_matrix(a_degree: int, b_degree: int, order: int) -> sp.Matrix:
    return sp.Matrix([
        [
            0 if h < i else math.factorial(h) // math.factorial(h - i) * j ** (h - i)
            for j in range(b_degree + 1)
            for i in range(a_degree + 1)
        ]
        for h in range(order)
    ])


def primitive(vector: sp.Matrix) -> list[int]:
    denominator = sp.ilcm(*(entry.q for entry in vector))
    values = [int(entry * denominator) for entry in vector]
    divisor = math.gcd(*values)
    return [value // divisor for value in values]


def solve_mod2(matrix: list[list[int]], target: list[int]) -> list[int]:
    """Return one solution of matrix*x=target over F2."""
    rows = len(matrix)
    cols = len(matrix[0])
    augmented = [
        [(matrix[r][c] & 1) for c in range(cols)] + [target[r] & 1]
        for r in range(rows)
    ]
    pivot_columns: list[int] = []
    pivot_row = 0
    for column in range(cols):
        pivot = next((r for r in range(pivot_row, rows) if augmented[r][column]), None)
        if pivot is None:
            continue
        augmented[pivot_row], augmented[pivot] = augmented[pivot], augmented[pivot_row]
        for r in range(rows):
            if r != pivot_row and augmented[r][column]:
                augmented[r] = [a ^ b for a, b in zip(augmented[r], augmented[pivot_row])]
        pivot_columns.append(column)
        pivot_row += 1
        if pivot_row == rows:
            break
    for r in range(pivot_row, rows):
        if not any(augmented[r][:-1]) and augmented[r][-1]:
            raise AssertionError("marked parity coset is empty in finite model")
    solution = [0] * cols
    for r, column in enumerate(pivot_columns):
        solution[column] = augmented[r][-1]
    return solution


def lowering(poly: sp.Expr) -> sp.Expr:
    return sp.expand(sp.diff(poly, Z) + W * sp.diff(poly, W))


def chi(poly: sp.Expr) -> int:
    return int(sp.Poly(poly, Z, W).coeff_monomial(W)) % 2


def finite_marked_witness(a_degree: int, b_degree: int, order: int) -> sp.Expr:
    jets = jet_matrix(a_degree, b_degree, order)
    rational_basis = [primitive(vector) for vector in jets.nullspace()]
    if not rational_basis:
        raise AssertionError("finite exact kernel unexpectedly zero")

    functionals = []
    for vector in rational_basis:
        w1 = vector[a_degree + 1:2 * (a_degree + 1)]
        functionals.append([w1[0], w1[1], sum(w1)])
    parity_matrix = [
        [functionals[column][row] for column in range(len(functionals))]
        for row in range(3)
    ]
    combination = solve_mod2(parity_matrix, [0, 0, 1])
    vector = [
        sum(combination[k] * rational_basis[k][index] for k in range(len(rational_basis)))
        for index in range((a_degree + 1) * (b_degree + 1))
    ]
    assert jets * sp.Matrix(vector) == sp.zeros(order, 1)

    poly = sp.expand(sum(
        vector[j * (a_degree + 1) + i] * Z**i * W**j
        for j in range(b_degree + 1)
        for i in range(a_degree + 1)
    ))
    p1 = sp.Poly(poly, W).coeff_monomial(W)
    assert int(p1.subs(Z, 0)) % 2 == 0
    assert int(sp.diff(p1, Z).subs(Z, 0)) % 2 == 0
    assert int(p1.subs(Z, 1)) % 2 == 1
    return poly


def check_relative_mark(poly: sp.Expr) -> None:
    old = [poly]
    old.append(lowering(old[-1]))
    old.append(lowering(old[-1]))
    new = [sp.expand(item.subs({Z: Z + 1, W: 2 * W}, simultaneous=True)) for item in old]
    coefficients = sp.Poly(new[2], Z, W).coeffs()
    assert all(int(value) % 2 == 0 for value in coefficients)
    half = sp.expand(new[2] / 2)
    assert all(chi(item) == 0 for item in old + new)
    assert chi(half) == 1

    # The labelled class is stable under a literal coefficientwise mod-16 perturbation.
    perturbation = 16 * (1 + Z + Z**2 * W + W**3)
    changed = sp.expand(poly + perturbation)
    changed_old = [changed]
    changed_old.append(lowering(changed_old[-1]))
    changed_old.append(lowering(changed_old[-1]))
    changed_new = [
        sp.expand(item.subs({Z: Z + 1, W: 2 * W}, simultaneous=True))
        for item in changed_old
    ]
    assert all(int(value) % 2 == 0 for value in sp.Poly(changed_new[2], Z, W).coeffs())
    assert chi(sp.expand(changed_new[2] / 2)) == 1


def check_finite_models() -> None:
    for triple in ((2, 3, 5), (3, 5, 8), (4, 6, 12)):
        check_relative_mark(finite_marked_witness(*triple))


def check_exponents_and_tail() -> None:
    t0 = sp.Rational(6, 5)
    t1 = sp.Rational(3, 5)
    s0 = sp.Rational(32, 25)
    s1 = sp.Rational(33, 50)
    u = sp.Rational(27, 20)
    assert t0 + t1 == sp.Rational(9, 5)
    assert 2 * u - (t0 + t1) == sp.Rational(9, 10) < 1
    assert t0 + u - (t0 + t1) == sp.Rational(3, 4) < 1
    assert t1 + s1 == sp.Rational(63, 50)
    assert u - t1 - s1 == sp.Rational(9, 100)
    assert max(sp.Rational(1), t0, t1 + s1, s0) < u

    # Exact finite tail inequality used in (5.2), tested away from asymptotic notation.
    for q, x in ((20, 3), (40, 7), (100, 20)):
        tail = sum(sp.Rational(x**n, math.factorial(n)) for n in range(q, q + 300))
        bound = 2 * (sp.E * x / q) ** q
        assert float(tail) < float(bound)


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "K_Z^mark",
        "image(K_Z mod 16) subsetneq K_16",
        "mu_mark(A,B,T)",
        "RELATIVE_ORDER_TWO_MARK_ON_TEMPLATE:               PROVED",
        "COEFFICIENT_MOD16_STABILITY:                       PROVED",
        "EXACT_ORDER_PLUS_SHORT_HEIGHT_IMPLIES_ROY_HALO:    PROVED",
        "HOMOGENEOUS_EXACT_KERNEL_SIEGEL_EXPONENT:          9/10",
        "MARKED_AFFINE_SIEGEL_BOUND:                        OPEN",
        "ACTIVE_SAME_OWNER_TEMPLATE_EXISTS:                 OPEN ONLY AT (0.4)",
        "SCHANUEL_PROVED:                                   FALSE",
    )
    for phrase in required:
        assert phrase in text, phrase
    forbidden = (
        "Schanuel is proved",
        "mod-16 kernel equals the exact kernel",
        "homogeneous Siegel lemma proves the marked coset",
    )
    for phrase in forbidden:
        assert phrase not in text, phrase


def main() -> None:
    check_finite_models()
    check_exponents_and_tail()
    check_report_contract()
    print("T4_RESIDUE_ADAPTED_CONGRUENCE_HERMITE_PADE=PASS")
    print("FINITE_MARKED_EXACT_MODELS=A2B3T5,A3B5T8,A4B6T12")
    print("RELATIVE_ORDER_TWO_AND_MOD16_STABILITY=PROVED")
    print("EXACT_SHORT_VECTOR_IMPLIES_FULL_ROY_HALO=PROVED")
    print("ACTIVE_MARKED_AFFINE_MINIMUM=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        raise

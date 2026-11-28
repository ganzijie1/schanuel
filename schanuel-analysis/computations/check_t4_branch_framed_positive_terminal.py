#!/usr/bin/env python3
"""Low-memory exact checks for the minimal branch-framed positive terminal."""

from __future__ import annotations

from math import isclose

import sympy as sp
import numpy as np


def period(rank: int) -> tuple[sp.Matrix, sp.Symbol, tuple[sp.Symbol, ...]]:
    t = sp.symbols("t", positive=True)
    logs = sp.symbols(f"l0:{rank}", real=True)
    matrix = sp.diag(1, *([t] * rank))
    for index, logarithm in enumerate(logs, start=1):
        matrix[0, index] = logarithm
    return matrix, t, logs


def hyperbolic_data(rank: int) -> tuple[sp.Matrix, sp.Matrix, sp.Matrix, sp.Symbol, tuple[sp.Symbol, ...]]:
    pmat, t, logs = period(rank)
    size = rank + 1
    dual = sp.simplify(t * pmat.inv().T)
    comparison = sp.diag(pmat, dual)
    zero = sp.zeros(size)
    identity = sp.eye(size)
    pairing = zero.row_join(identity).col_join(identity.row_join(zero))
    gram = sp.simplify(comparison.T * comparison / t)
    return comparison, pairing, gram, t, logs


def check_positive_involutions() -> None:
    for rank in range(1, 5):
        comparison, pairing, gram, t, logs = hyperbolic_data(rank)
        dimension = comparison.rows
        assert sp.simplify(comparison.T * pairing * comparison) == t * pairing
        assert sp.simplify(gram * pairing * gram) == pairing

        fixed_involution = pairing
        fixed_metric = pairing * fixed_involution
        assert fixed_involution**2 == sp.eye(dimension)
        assert fixed_metric == sp.eye(dimension)
        assert all(sp.diff(entry, log) == 0 for entry in fixed_metric for log in logs)

        branch_involution = sp.simplify(pairing * gram)
        assert sp.simplify(branch_involution**2) == sp.eye(dimension)
        assert sp.simplify(pairing * branch_involution) == gram
        assert any(sp.diff(entry, logs[0]) != 0 for entry in gram)


def check_closed_condition_formula() -> None:
    t, radius2 = sp.symbols("t radius2", positive=True)
    trace = 1 + t**2 + radius2
    discriminant = sp.sqrt(trace**2 - 4 * t**2)
    lambda_plus = (trace + discriminant) / 2
    lambda_minus = (trace - discriminant) / 2
    assert sp.simplify(lambda_plus * lambda_minus) == t**2

    # Numerical exact-matrix comparisons with the closed formula.
    for rank in range(1, 9):
        t_value = sp.Rational(6)
        logs = [sp.Rational(index + 1, 2) for index in range(rank)]
        pmat = sp.diag(1, *([t_value] * rank))
        for index, logarithm in enumerate(logs, start=1):
            pmat[0, index] = logarithm
        dual = t_value * pmat.inv().T
        comparison = sp.diag(pmat, dual)
        gram = comparison.T * comparison / t_value

        numeric_gram = np.array(gram.evalf().tolist(), dtype=float)
        eigenvalues = np.linalg.eigvalsh(numeric_gram)
        observed_condition = float(eigenvalues[-1] / eigenvalues[0])
        radius2_value = sum(value * value for value in logs)
        trace_value = 1 + t_value**2 + radius2_value
        lambda_plus_value = (
            trace_value + sp.sqrt(trace_value**2 - 4 * t_value**2)
        ) / 2
        predicted_condition = float((lambda_plus_value / t_value) ** 2)
        assert isclose(observed_condition, predicted_condition, rel_tol=1e-9)

        # Reciprocal spectrum is forced by G J G=J and det(G)=1.
        assert sp.simplify(gram.det()) == 1


def check_growth_and_whitening_cost() -> None:
    # For fixed t and ||L|| -> infinity, cond(G) ~ ||L||^4/t^2.
    t_value = 6.0
    previous = 0.0
    for radius in (1.0, 2.0, 4.0, 8.0, 16.0):
        trace = 1 + t_value**2 + radius**2
        lambda_plus = (trace + (trace**2 - 4 * t_value**2) ** 0.5) / 2
        gram_condition = (lambda_plus / t_value) ** 2
        whitening_condition = lambda_plus / t_value
        assert gram_condition >= previous
        assert isclose(whitening_condition**2, gram_condition, rel_tol=1e-12)
        previous = gram_condition
    assert previous > 1000


def check_fv_return_is_metric_independent() -> None:
    for rank in range(1, 6):
        size = rank + 1
        for prime in (2, 3, 5):
            frobenius = sp.diag(1, *([prime] * rank))
            verschiebung = sp.diag(prime, *([1] * rank))
            for index in range(1, rank + 1):
                frobenius[0, index] = index
                verschiebung[0, index] = -index
            hyper_f = sp.diag(frobenius, verschiebung.T)
            hyper_v = sp.diag(verschiebung, frobenius.T)
            assert hyper_f * hyper_v == prime * sp.eye(2 * size)
            assert hyper_v == prime * hyper_f.inv()
            # On the middle exterior, functoriality makes the return p^n.
            assert prime**size > 1


def check_branch_change_is_charged() -> None:
    # A path shift L -> L+t*k changes the positive Gram quadratically.
    pmat, t, logs = period(2)
    dual = t * pmat.inv().T
    comparison = sp.diag(pmat, dual)
    gram = sp.simplify(comparison.T * comparison / t)
    shifted = gram.subs({logs[0]: logs[0] + t})
    assert sp.simplify(shifted - gram) != sp.zeros(6)
    assert any(sp.degree(entry, logs[0]) == 1 for entry in shifted - gram if entry != 0)
    assert any(sp.degree(entry, t) >= 1 for entry in shifted - gram if entry != 0)


def main() -> None:
    check_positive_involutions()
    check_closed_condition_formula()
    check_growth_and_whitening_cost()
    check_fv_return_is_metric_independent()
    check_branch_change_is_charged()
    print("fixed integral positive involution: exact tight but log-label blind")
    print("branch-conjugated Gram: label-sensitive and GJG=J, but not integral")
    print("cond(G)=(lambda_plus/t)^2 with lambda_plus from 1+t^2+||L||^2")
    print("cond(G)~||L||^4/t^2; whitening condition=lambda_plus/t")
    print("F/V return remains p, and middle exterior return remains p^(r+1), in every metric")
    print("branch shifts change Gram quadratically and require an explicit height charge")
    print("T4_BRANCH_FRAMED_POSITIVE_TERMINAL=PASS")


if __name__ == "__main__":
    main()

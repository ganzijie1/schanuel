#!/usr/bin/env python3
"""Exact-Q[lambda] presentation/Fitting audit of the small log border map."""

from __future__ import annotations

import importlib.util
from math import comb, factorial
from pathlib import Path

import sympy as sp

HERE = Path(__file__).resolve().parent
lam = sp.symbols("lambda")


def load(filename, name):
    spec = importlib.util.spec_from_file_location(name, HERE/filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


TOWER = load("check-multilevel-amplitude-tower.py", "fitting_tower")


def newton_matrix_Q(labels, columns):
    maximum = max(q for q, _n in labels)
    B = max(max(a, b) for _i, _j, a, b in columns)+1
    stirling = [[0]*B for _ in range(maximum+1)]
    stirling[0][0] = 1
    for degree in range(1, maximum+1):
        for order in range(1, min(degree, B-1)+1):
            stirling[degree][order] = (
                stirling[degree-1][order-1]
                + order*stirling[degree-1][order])
    coeff = [[sp.Rational(factorial(order)*stirling[degree][order],
                          factorial(degree))
              for degree in range(maximum+1)] for order in range(B)]
    values = []
    for q, n in labels:
        row = []
        for i, j, a, b in columns:
            value = 0
            for amplitude_power in range(min(i+j, q)+1):
                remainder = q-amplitude_power
                numerator = remainder+n-i+j
                if numerator & 1:
                    continue
                p = numerator//2
                s = remainder-p
                if p >= a and s >= b:
                    value += comb(i+j, amplitude_power)*coeff[a][p]*coeff[b][s]
            row.append(value)
        values.append(row)
    return sp.Matrix(values)


def log_shift_Q(kernel, L, axis):
    B = 2*L+1
    faces = (L+1)**2-1
    shifted = sp.zeros(kernel.rows, kernel.cols)
    for face in range(faces):
        offset = face*B*B
        for a in range(B):
            for b in range(B):
                source = offset+a*B+b
                maximum = B-1-(a if axis == "X" else b)
                for step in range(1, maximum+1):
                    aa = a+step if axis == "X" else a
                    bb = b if axis == "X" else b+step
                    target = offset+aa*B+bb
                    scalar = sp.Rational((-1)**(step+1), step)*lam**step
                    shifted[target, :] += scalar*kernel[source, :]
    return shifted


def lambda_valuation(poly):
    polynomial = sp.Poly(sp.expand(poly), lam, domain=sp.QQ)
    if polynomial.is_zero:
        return sp.oo
    return min(monomial[0] for monomial, coefficient in polynomial.terms()
               if coefficient)


def audit(L, axis="X"):
    B, _Q, _rows, _surplus = TOWER.STAIR.ledger(L)
    _basis, labels, _unused = TOWER.STAIR.BASE.central_matrix(L, 1_000_003)
    non_top = [(i, j, a, b) for i in range(L+1) for j in range(L+1)
               if (i, j) != (L, L) for a in range(B) for b in range(B)]
    A = newton_matrix_Q(labels, non_top)
    null = A.nullspace()
    k = len(null)
    if not k:
        return {"L": L, "kernel_dimension": 0}
    kernel = sp.Matrix.hstack(*null)
    pivot_rows = list(kernel.T.rref()[1])
    normalized = kernel*kernel[pivot_rows, :].inv()
    presentation = A*log_shift_Q(normalized, L, axis)
    active_rows = [i for i in range(presentation.rows)
                   if any(presentation[i, j] != 0 for j in range(k))]
    active = presentation[active_rows, :]
    minors = []
    if k == 1:
        minors = [sp.Poly(active[i, 0], lam, domain=sp.QQ)
                  for i in range(active.rows) if active[i, 0] != 0]
    elif k == 2:
        for i in range(active.rows):
            for j in range(i+1, active.rows):
                determinant = sp.expand(active[[i, j], :].det())
                if determinant:
                    minors.append(sp.Poly(determinant, lam, domain=sp.QQ))
    else:
        raise ValueError("small-L checker supports kernel dimension <=2")
    fitting_generator = minors[0]
    for minor in minors[1:]:
        fitting_generator = sp.gcd(fitting_generator, minor)
    fitting_generator = fitting_generator.monic()
    valuation = lambda_valuation(fitting_generator.as_expr())
    specialized_rank = active.subs(lam, 1).rank()
    report = {
        "L": L, "axis": axis, "kernel_dimension": k,
        "presentation_shape": presentation.shape,
        "active_rows": len(active_rows), "maximal_minors": len(minors),
        "active_row_labels": [labels[i] for i in active_rows],
        "fitting_generator": str(sp.factor(fitting_generator.as_expr())),
        "local_length_at_lambda_0": int(valuation),
        "generic_rank": specialized_rank,
        "defect_equals_local_length": int(valuation) == k,
        "normalizing_source_labels": [non_top[i] for i in pivot_rows],
    }
    if L == 1:
        report["active_presentation"] = [
            [str(sp.factor(active[i, j])) for j in range(k)]
            for i in range(active.rows)
        ]
        birth_labels = [(4, 1), (4, 3)] if axis == "X" else [(4, -3), (4, -1)]
        selected = [labels.index(label) for label in birth_labels]
        birth_minor = sp.factor(presentation[selected, :].det())
        report["birth_labels"] = birth_labels
        report["birth_minor"] = str(birth_minor)
        report["birth_minor_at_1"] = str(birth_minor.subs(lam, 1))
    elif L == 2:
        birth_label = (5, 3) if axis == "X" else (5, -3)
        birth_minor = sp.factor(presentation[labels.index(birth_label), 0])
        report["birth_labels"] = [birth_label]
        report["birth_minor"] = str(birth_minor)
        report["birth_minor_at_1"] = str(birth_minor.subs(lam, 1))
    assert specialized_rank == k
    print(report, flush=True)
    return report


if __name__ == "__main__":
    for L in (1, 2):
        for axis in ("X", "Y"):
            audit(L, axis)
    print("PASS over Q[lambda]: small logarithmic-border Fitting ideals")

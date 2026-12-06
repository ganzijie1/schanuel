#!/usr/bin/env python3
"""Exact grading obstruction and endpoint Bernstein homogenizations for L=1,2."""

from __future__ import annotations

import importlib.util
from itertools import combinations
from math import comb
from pathlib import Path

import sympy as sp

HERE = Path(__file__).resolve().parent
lam, s, t = sp.symbols("lambda s t")


def load(filename, name):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


FIT = load("check-log-border-fitting-small-L.py", "grading_fitting")
JET = load("check-log-jet-conjugacy.py", "grading_jet")


def normalized_kernel(L):
    B, _Q, _rows, _surplus = FIT.TOWER.STAIR.ledger(L)
    _basis, labels, _unused = FIT.TOWER.STAIR.BASE.central_matrix(L, 1_000_003)
    faces = [(i, j) for i in range(L + 1) for j in range(L + 1)
             if (i, j) != (L, L)]
    columns = [(i, j, a, b) for i, j in faces
               for a in range(B) for b in range(B)]
    A = FIT.newton_matrix_Q(labels, columns)
    null = A.nullspace()
    K = sp.Matrix.hstack(*null)
    pivots = list(K.T.rref()[1])
    return B, faces, K * K[pivots, :].inv()


def conjugate_kernel(L):
    B, faces, K = normalized_kernel(L)
    T = JET.jet_change(B)
    T2_inverse = sp.kronecker_product(T, T).inv()
    block = B * B
    H = sp.zeros(K.rows, K.cols)
    for face in range(len(faces)):
        start = face * block
        H[start:start + block, :] = T2_inverse * K[start:start + block, :]
    weights = []
    for _face in faces:
        for a in range(B):
            for b in range(B):
                weights.append(a + b)
    return B, H, weights


def grading_audit(L):
    B, H, weights = conjugate_kernel(L)
    W = sp.diag(*weights)
    closure_rank = H.row_join(W * H).rank()
    pieces = []
    for weight in sorted(set(weights)):
        projection = sp.diag(*[1 if value == weight else 0 for value in weights])
        pieces.append(projection * H)
    graded_hull = sp.Matrix.hstack(*pieces)
    hull_rank = graded_hull.rank()
    supports = []
    for column in range(H.cols):
        supports.append(sorted({weights[row] for row in range(H.rows)
                                if H[row, column] != 0}))
    assert closure_rank > H.cols
    assert hull_rank > H.cols
    return {"L": L, "B": B, "kernel_dimension": H.cols,
            "weight_supports_by_basis_column": supports,
            "rank_of_K_plus_WK": closure_rank,
            "graded_hull_dimension": hull_rank,
            "is_weight_graded": False}


def parse_polynomial(value):
    return sp.sympify(value.replace("lambda", "lam"), locals={"lam": lam})


def valuation(poly):
    P = sp.Poly(sp.expand(poly), lam, domain=sp.QQ)
    return min(monomial[0] for monomial, coefficient in P.terms() if coefficient)


def bernstein_coefficients(poly):
    P = sp.Poly(sp.expand(poly), lam, domain=sp.QQ)
    n = P.degree()
    return [sp.factor(sum(sp.Rational(comb(k, j), comb(n, j)) * P.nth(j)
                          for j in range(k + 1)))
            for k in range(n + 1)]


def endpoint_audit(L):
    report = FIT.audit(L, "X")
    minor = parse_polynomial(report["birth_minor"])
    order = valuation(minor)
    reduced = sp.factor(minor / lam ** order)
    degree = sp.Poly(reduced, lam).degree()
    homogenized = sp.factor((s + t) ** degree
                            * reduced.subs(lam, t / (s + t)))
    bernstein = bernstein_coefficients(reduced)
    sign = 1 if all(value > 0 for value in bernstein) else -1
    positive_homogenized = sp.Poly(sp.expand(sign * homogenized), s, t,
                                   domain=sp.QQ)
    assert all(coefficient > 0 for coefficient in positive_homogenized.coeffs())
    # Coefficient of s^(n-k)t^k is binomial(n,k) times Bernstein coefficient.
    for k, value in enumerate(bernstein):
        assert sp.expand(homogenized).coeff(s, degree-k).coeff(t, k) == comb(degree, k) * value
    return {"L": L, "birth_labels": report["birth_labels"],
            "birth_minor": str(sp.factor(minor)),
            "reduced_minor": str(reduced),
            "bernstein_coefficients": [str(value) for value in bernstein],
            "homogenization": str(homogenized),
            "orientation_sign_for_positive_coefficients": sign}


def transformed_exit_sign_regular(maximum=7):
    reports = []
    for B in range(2, maximum + 1):
        T = JET.jet_change(B)
        full_lambda_log = sp.Matrix(
            2 * B - 1, B,
            lambda n, j: ((-1) ** (n-j+1) * lam ** (n-j)
                          / sp.Rational(n-j)) if n > j else 0)
        transformed_lambda = full_lambda_log[B:2 * B - 1, :] * T

        # Remove the common checkerboard sign.  The result factors through
        # a lambda-Cauchy tail and the unsigned finite log-jet triangle.
        unsigned_lambda = sp.Matrix(
            transformed_lambda.rows, transformed_lambda.cols,
            lambda r, a: (-1) ** ((B + r) - a + 1)
            * transformed_lambda[r, a])
        cauchy = sp.Matrix(
            B - 1, B,
            lambda r, j: lam ** ((B + r) - j) / sp.Rational(B + r - j))
        unsigned_jet = sp.Matrix(
            B, B, lambda j, a: (-1) ** (j-a) * T[j, a])
        assert unsigned_lambda == cauchy * unsigned_jet

        # At lambda=1, reversing source-degree columns gives the positive
        # order for the strict sign-regular exit block.
        transformed = transformed_lambda.subs(lam, 1)
        positive = sp.Matrix(
            transformed.rows, transformed.cols,
            lambda r, a: (-1) ** ((B + r) - a + 1)
            * transformed[r, a])[:, ::-1]
        tested = 0
        for size in range(1, min(positive.rows, positive.cols) + 1):
            for rows in combinations(range(positive.rows), size):
                for columns in combinations(range(positive.cols), size):
                    determinant = positive.extract(rows, columns).det()
                    assert determinant > 0
                    tested += 1
        reports.append({"B": B, "shape": positive.shape,
                        "strictly_positive_minors_tested": tested})
    return reports


if __name__ == "__main__":
    exit_blocks = transformed_exit_sign_regular()
    grading = [grading_audit(L) for L in (1, 2)]
    endpoint = [endpoint_audit(L) for L in (1, 2)]
    print({"transformed_exit_sign_regular": exit_blocks,
           "grading": grading, "endpoint": endpoint}, flush=True)
    print("PASS over Q: log-jet kernels are not graded; endpoint wedges homogenize with one sign")

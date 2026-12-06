#!/usr/bin/env python3
"""Exact checks for Note 1663."""

import itertools
import sympy as sp


def entry(i, j, n, t, b, theta, alpha):
    return (i + j * alpha) ** t * b ** (i * n) * theta ** (j * n)


def check_support_formula():
    b, theta, alpha = sp.symbols("b theta alpha")
    cols = [(0, 0), (1, 0), (0, 1), (1, 1)]
    rows = [(0, 0), (0, 1), (1, 0), (1, 1)]
    matrix = sp.Matrix(
        [[entry(i, j, n, t, b, theta, alpha) for i, j in cols]
         for n, t in rows]
    )
    determinant = sp.factor(matrix.det())
    expected = b * (theta - 1) ** 2 - alpha ** 2 * theta * (b - 1) ** 2
    assert sp.expand(determinant - expected) == 0
    support = {monom[0] for monom, _ in sp.Poly(sp.expand(determinant), theta).terms()}
    assert support == {0, 1, 2}

    # Every permutation exponent is sum n_rho*j_pi(rho), hence lies in
    # [0, J*sum n_rho].
    ns = [n for n, _ in rows]
    js = [j for _, j in cols]
    exponents = {
        sum(ns[r] * js[p[r]] for r in range(len(rows)))
        for p in itertools.permutations(range(len(cols)))
    }
    assert min(exponents) >= 0
    assert max(exponents) <= max(js) * sum(ns)
    assert len(exponents) <= min(sp.factorial(len(rows)), 1 + max(js) * sum(ns))


def check_extreme_vandermondes():
    q0, q1, q2 = sp.symbols("q0 q1 q2", nonzero=True)
    beta0, beta1, beta2 = sp.symbols("beta0 beta1 beta2")
    qs = [q0, q1, q2]
    betas = [beta0, beta1, beta2]

    value_matrix = sp.Matrix([[q ** n for q in qs] for n in range(3)])
    value_expected = sp.prod(qs[v] - qs[u] for u in range(3) for v in range(u + 1, 3))
    assert sp.factor(value_matrix.det() - value_expected) == 0

    n = 2
    wronskian = sp.Matrix([[betas[u] ** t * qs[u] ** n for u in range(3)]
                            for t in range(3)])
    wronskian_expected = (
        sp.prod(q ** n for q in qs)
        * sp.prod(betas[v] - betas[u] for u in range(3) for v in range(u + 1, 3))
    )
    assert sp.factor(wronskian.det() - wronskian_expected) == 0


def check_exponent_ledger():
    T = sp.symbols("T", positive=True)
    q = sp.sqrt(T)
    B = T * sp.log(T)
    assert sp.simplify(q ** 3 * B / (T ** sp.Rational(5, 2) * sp.log(T))) == 1
    assert sp.simplify(q ** 2 * B / (T ** 2 * sp.log(T))) == 1
    target = B + q ** 2 * sp.log(q)
    assert sp.simplify(target / (sp.Rational(3, 2) * T * sp.log(T))) == 1


if __name__ == "__main__":
    check_support_formula()
    check_extreme_vandermondes()
    check_exponent_ledger()
    print("Note 1663 checks passed.")

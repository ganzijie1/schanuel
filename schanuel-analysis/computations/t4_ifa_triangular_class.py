"""Exact IFA audit for a weighted monic triangular relation class.

The checked non-coordinate complete intersection is
  (V-X^2, W-XV) in Z[X,V,W], wt(X,V,W)=(1,2,3).
It has the integral normal form Z[X].  The filtered operator
  D=E+g1*d/dV+g2*d/dW+g1*d/dW
is tangent to the ideal and contains a strictly weight-lowering term.
"""

from itertools import product

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


X, V, W = sp.symbols("X V W")
VARS = (X, V, W)
WEIGHTS = (1, 2, 3)
T = 10
G1 = V - X**2
G2 = W - X * V


def monomials(bound):
    if bound < 0:
        return []
    cells = []
    for a, b, c in product(
        range(bound + 1), range(bound // 2 + 1), range(bound // 3 + 1)
    ):
        if a + 2 * b + 3 * c <= bound:
            cells.append((a, b, c))
    return sorted(cells, key=lambda q: (sum(w * e for w, e in zip(WEIGHTS, q)), q))


def exp_weight(q):
    return sum(w * e for w, e in zip(WEIGHTS, q))


def monomial(q):
    return X ** q[0] * V ** q[1] * W ** q[2]


def poly_column(poly, basis):
    p = sp.Poly(sp.expand(poly), *VARS, domain=ZZ)
    index = {q: i for i, q in enumerate(basis)}
    out = sp.zeros(len(basis), 1)
    for q, coefficient in p.terms():
        assert q in index, (q, basis[-1])
        out[index[q], 0] += coefficient
    return out


def operator(poly):
    euler = X * sp.diff(poly, X) + 2 * V * sp.diff(poly, V) + 3 * W * sp.diff(poly, W)
    return sp.expand(
        euler
        + G1 * sp.diff(poly, V)
        + G2 * sp.diff(poly, W)
        + G1 * sp.diff(poly, W)
    )


def operator_matrix(basis):
    return sp.Matrix.hstack(*(poly_column(operator(monomial(q)), basis) for q in basis))


def smith_factors(matrix):
    normal = smith_normal_form(matrix, domain=ZZ)
    return [
        abs(int(normal[i, i]))
        for i in range(min(normal.rows, normal.cols))
        if normal[i, i] != 0
    ]


def build(bound):
    c0 = monomials(bound)
    c1a = monomials(bound - 2)
    c1b = monomials(bound - 3)
    c2 = monomials(bound - 5)

    d1a = sp.Matrix.hstack(*(poly_column(G1 * monomial(q), c0) for q in c1a))
    d1b = sp.Matrix.hstack(*(poly_column(G2 * monomial(q), c0) for q in c1b))
    d1 = d1a.row_join(d1b)

    i1a = {q: i for i, q in enumerate(c1a)}
    i1b = {q: i for i, q in enumerate(c1b)}
    d2 = sp.zeros(len(c1a) + len(c1b), len(c2))
    for col, q in enumerate(c2):
        g2q = sp.Poly(sp.expand(G2 * monomial(q)), *VARS, domain=ZZ)
        for exp, coefficient in g2q.terms():
            d2[i1a[exp], col] += coefficient
        minus_g1q = sp.Poly(sp.expand(-G1 * monomial(q)), *VARS, domain=ZZ)
        for exp, coefficient in minus_g1q.terms():
            d2[len(c1a) + i1b[exp], col] += coefficient

    # Integral normal form V=X^2, W=X^3.  Every degree has the unit lift X^d.
    rho = sp.zeros(bound + 1, len(c0))
    for col, (a, b, c) in enumerate(c0):
        rho[a + 2 * b + 3 * c, col] = 1

    l0 = operator_matrix(c0)
    la = operator_matrix(c1a)
    lb = operator_matrix(c1b)
    # D(g1)=3g1; D(g2)=(1-X)g1+4g2.
    l1 = sp.diag(la, lb)
    l1[: len(c1a), : len(c1a)] += 3 * sp.eye(len(c1a))
    l1[len(c1a) :, len(c1a) :] += 4 * sp.eye(len(c1b))
    for col, q in enumerate(c1b):
        correction = poly_column((1 - X) * monomial(q), c1a)
        l1[: len(c1a), len(c1a) + col] += correction
    l2 = operator_matrix(c2) + 7 * sp.eye(len(c2))

    return c0, c1a, c1b, c2, d1, d2, rho, l0, l1, l2


def main():
    data = build(T)
    c0, c1a, c1b, c2, d1, d2, rho, l0, l1, l2 = data
    assert d1 * d2 == sp.zeros(len(c0), len(c2))
    assert rho * d1 == sp.zeros(T + 1, len(c1a) + len(c1b))
    assert set(smith_factors(d1)) == {1}
    assert set(smith_factors(d2)) == {1}
    assert d2.rank() == len(c2)
    assert len(c1a) + len(c1b) - d1.rank() == d2.rank()
    assert len(c0) - d1.rank() == T + 1

    # Saturation ledger: the columns X^0,...,X^T form an identity minor of rho.
    x_columns = [c0.index((d, 0, 0)) for d in range(T + 1)]
    assert rho[:, x_columns] == sp.eye(T + 1)
    assert set(smith_factors(rho)) == {1}

    # Full tangent lift, including the strictly lowering g1*d/dW term.
    assert operator(G1) == 3 * G1
    assert sp.expand(operator(G2) - ((1 - X) * G1 + 4 * G2)) == 0
    assert l0 * d1 == d1 * l1
    assert l1 * d2 == d2 * l2

    # Adjacent weighted windows are literal restrictions on the common ordered bases.
    smaller = build(T - 1)
    s0, s1a, s1b, s2, sd1, sd2, srho, *_ = smaller
    assert s0 == [q for q in c0 if exp_weight(q) <= T - 1]
    assert s1a == [q for q in c1a if exp_weight(q) <= T - 3]
    assert s1b == [q for q in c1b if exp_weight(q) <= T - 4]
    assert s2 == [q for q in c2 if exp_weight(q) <= T - 6]
    assert d1[: len(s0), : len(s1a)].row_join(
        d1[: len(s0), len(c1a) : len(c1a) + len(s1b)]
    ) == sd1
    assert d2[: len(s1a), : len(s2)].col_join(
        d2[len(c1a) : len(c1a) + len(s1b), : len(s2)]
    ) == sd2
    assert rho[:T, : len(s0)] == srho

    # Evaluation is the same augmentation and the relation endpoint is zero.
    evaluation = sp.Matrix([[2**d for d in range(T + 1)]])
    assert evaluation * rho * d1 == sp.zeros(1, d1.cols)
    assert evaluation[0, 0] == 1

    print(
        {
            "class": "weighted_monic_triangular_complete_intersection",
            "relations": ["V-X^2", "W-XV"],
            "weighted_cutoff": T,
            "ranks_C2_C1_C0_H0": [len(c2), len(c1a) + len(c1b), len(c0), T + 1],
            "all_nonzero_smith_factors": [1],
            "raw_equals_saturated": True,
            "degreewise_integral_exactness": True,
            "lower_filtered_tangent_chain_lift": True,
            "adjacent_window_literal_restriction": True,
            "relation_endpoint_torsion": 0,
            "arbitrary_prime_claim": False,
            "all_checks_exact": True,
        }
    )


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Exact typed Spencer incidence for the primitive-linear Roy endpoint."""

from itertools import product

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


X, Z, W, c, tau = sp.symbols("X Z W c tau")
p = {(i, j): sp.symbols(f"p{i}{j}") for i in range(3) for j in range(2)}
P = sum(p[i, j] * Z**i * W**j for i, j in p)


def Dzw(f):
    return sp.expand(sp.diff(f, Z) + W * sp.diff(f, W))


def dzw_power(f, k):
    for _ in range(k):
        f = Dzw(f)
    return sp.expand(f)


def roles(s, k, cm=c, wm=3):
    assert s >= 1 and k >= 1
    F = dzw_power(P, k - 1).subs({Z: cm * X, W: wm})
    R = sp.expand(k * sp.diff(X**s * F, X))
    S = sp.expand(k * X**s * sp.diff(F, X))
    C = sp.expand(s * k * X ** (s - 1) * F)
    return R, S, C


def check_symbolic_leibniz():
    for s, k in product(range(1, 5), repeat=2):
        R, S, C = roles(s, k)
        assert sp.expand(R - S - C) == 0
        F = dzw_power(P, k - 1).subs({Z: c * X, W: 3})
        expected_theta = c * dzw_power(sp.diff(P, Z), k - 1).subs(
            {Z: c * X, W: 3}
        )
        assert sp.expand(sp.diff(F, X) - expected_theta) == 0


def coeffs_x(f, degree):
    poly = sp.Poly(sp.expand(f), X)
    return sp.Matrix([poly.coeff_monomial(X**i) for i in range(degree + 1)])


def check_global_incidence_and_smith():
    # Numeric primitive-linear chart data but symbolic selected P coefficients.
    cells = [(s, m, k) for s in range(1, 4) for m in range(2) for k in range(1, 4)]
    degree = 5
    columns = []
    for s, m, k in cells:
        columns.extend(coeffs_x(f, degree) for f in roles(s, k, cm=m + 1, wm=3 * 2**m))
    d1 = sp.Matrix.hstack(*columns)
    d2 = sp.zeros(3 * len(cells), len(cells))
    for j in range(len(cells)):
        d2[3 * j, j] = 1
        d2[3 * j + 1, j] = -1
        d2[3 * j + 2, j] = -1
    assert (d1 * d2).applyfunc(sp.expand) == sp.zeros(d1.rows, d2.cols)
    snf = smith_normal_form(d2, domain=ZZ)
    factors = [abs(int(snf[i, i])) for i in range(min(snf.shape)) if snf[i, i]]
    assert factors == [1] * len(cells)

    block = sp.Matrix([[1, 0, 0], [-1, 1, 0], [-1, 0, 1]])
    assert block.det() == 1
    transform = sp.diag(*([block] * len(cells)))
    reduced = d1 * transform
    for j in range(len(cells)):
        assert reduced[:, 3 * j] == sp.zeros(d1.rows, 1)
    assert transform.det() == 1


def collar(q, M, E):
    return {
        (q + 1 - a, m, k - a)
        for m in range(M)
        for k in range(E)
        for a in range(min(k, q + 1) + 1)
    }


def check_collar_support():
    M, E = 2, 4
    for q in range(9):
        Cq = collar(q, M, E)
        expected = M * (E + sum(min(k, q + 1) for k in range(E)))
        assert len(Cq) == expected
        top = {(q + 1, m, k) for m in range(M) for k in range(E)}
        assert top <= Cq
        # The return preserves s-k, so the complement is closed under it.
        old = {(s, m, k) for s in range(q + 1) for m in range(M) for k in range(E)}
        bulk = old - Cq
        for s, m, k in bulk:
            if s and k:
                assert (s - 1, m, k - 1) in bulk
        returns = [
            (q + 1) * k for m in range(M) for k in range(1, E)
        ]
        assert max(returns) == (q + 1) * (E - 1)
        if q >= E - 2:
            assert len(Cq) == M * E * (E + 1) // 2


def phi_entry(t, j, r, s, m, k):
    v = t - s
    if not (0 <= v <= r and r - v <= k):
        return sp.Integer(0)
    falling = sp.prod(k - a for a in range(r - v))
    jpower = k - r + v
    jterm = sp.Integer(1) if jpower == 0 else sp.Integer(j) ** jpower
    return sp.Integer(2) ** (m * j) * sp.binomial(r, v) * sp.Integer(m) ** v * falling * jterm


def check_evaluation_obstructions():
    # Full typed Leibniz cell for Q=V-U, m=0, P=Z, s=k=1, X=1.
    simple_subs = {value: 0 for value in p.values()}
    simple_subs[p[1, 0]] = 1
    R, S, C = [sp.expand(f.subs(simple_subs).subs({c: 1, X: 1})) for f in roles(1, 1)]
    assert (R, S, C) == (2, 1, 1)
    assert R - S - C == 0
    assert R - S == 1 and R - C == 1 and -S - C == -2

    # Direct coefficient-Toeplitz evaluation at (u,j,r)=(1,1,0).
    # Only t=s contributes, and the literal destination (0,0,0) evaluates 1.
    destination_value = sum(
        sp.Integer(1) ** t * phi_entry(t, 1, 0, 0, 0, 0)
        for t in range(3)
    )
    assert destination_value == 1
    raw_return_value = -1 * 1 * destination_value
    assert raw_return_value == -1


def main():
    check_symbolic_leibniz()
    check_global_incidence_and_smith()
    check_collar_support()
    check_evaluation_obstructions()
    print("roy linear-prime typed Spencer incidence: all exact checks passed")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Exact checks for Note 1675: first extra jets and Schur complements."""

import sympy as sp


def orbit_blocks(S):
    b, t, alpha = sp.symbols("b t alpha", nonzero=True)
    xs = [b ** (n + 1) for n in range(S)]
    V = sp.Matrix([[x**i for i in range(S)] for x in xs])
    W = sp.Matrix(
        [[t ** (n + 1) * x**i for i in range(S)] for n, x in enumerate(xs)]
    )
    Vd = sp.Matrix([[i * x**i for i in range(S)] for x in xs])
    Wd = sp.Matrix(
        [
            [(alpha + i) * t ** (n + 1) * x**i for i in range(S)]
            for n, x in enumerate(xs)
        ]
    )
    R = sp.simplify(Wd - Vd * V.inv() * W)
    X = sp.symbols("X")
    Q = sp.prod(X - x for x in xs)
    row_scales = [sp.factor(x * sp.diff(Q, X).subs(X, x)) for x in xs]
    return b, t, alpha, V, W, Vd, Wd, R, row_scales


def check_block_identity():
    a, c, d, e, f, g = sp.symbols("a c d e f g")
    B = sp.Matrix([[a, c], [d, e]])
    W = sp.Matrix([[f], [g]])
    ep, er = sp.symbols("ep0:2"), sp.symbols("er")
    E = sp.Matrix([[ep[0], ep[1]]])
    schur = er - (E * B.inv() * W)[0]
    block = B.row_join(W).col_join(sp.Matrix([[ep[0], ep[1], er]]))
    assert sp.simplify(block.det() - B.det() * schur) == 0


def check_s2():
    b, t, alpha, V, W, Vd, Wd, R, scales = orbit_blocks(2)
    full = V.row_join(W).col_join(Vd.row_join(Wd))
    assert sp.simplify(full.det() - V.det() * R.det()) == 0
    det_d = sp.factor(R.det() / sp.prod(scales))
    expected = (
        t**2 * (b * (t - 1) ** 2 - alpha**2 * t * (b - 1) ** 2)
        / (b**4 * (b - 1) ** 3)
    )
    assert sp.simplify(det_d - expected) == 0


def check_s3():
    b, t, alpha, V, W, Vd, Wd, R, scales = orbit_blocks(3)
    full = V.row_join(W).col_join(Vd.row_join(Wd))
    assert sp.simplify(full.det() - V.det() * R.det()) == 0
    f1 = -alpha * b**2 * t + alpha * t + b * t**2 - b
    f2 = (
        alpha**2 * b**3 * t
        - alpha**2 * b**2 * t
        - alpha**2 * b * t
        + alpha**2 * t
        + alpha * b**2 * t**2
        - alpha * b**2
        - alpha * b * t**2
        + alpha * b
        - 2 * b**2 * t**2
        + 4 * b**2 * t
        - 2 * b**2
        - 2 * b * t**2
        + 4 * b * t
        - 2 * b
    )
    det_d = sp.factor(R.det() / sp.prod(scales))
    expected = t**4 * f1 * f2 / (b**10 * (b - 1) ** 6 * (b + 1) ** 3)
    assert sp.simplify(det_d - expected) == 0
    # A chamber-compatible exact point: b=4, alpha=1/2, t=2.
    assert expected.subs({b: 4, alpha: sp.Rational(1, 2), t: 2}) < 0
    assert f1.subs({b: 4, alpha: sp.Rational(1, 2), t: 2}) < 0
    assert f2.subs({b: 4, alpha: sp.Rational(1, 2), t: 2}) > 0


def check_remainder_values():
    X = sp.symbols("X")
    x1, x2, beta = sp.symbols("x1 x2 beta", positive=True)
    # T=1 Hermite interpolation at two nodes.
    h = X.subs(X, x1) ** beta * (X - x2) / (x1 - x2) + X.subs(
        X, x2
    ) ** beta * (X - x1) / (x2 - x1)
    q = (X - x1) * (X - x2)
    rem = X**beta - h
    for x in (x1, x2):
        quotient_value = sp.simplify(sp.diff(rem, X).subs(X, x) / sp.diff(q, X).subs(X, x))
        if x == x1:
            divided = sp.simplify(
                ((x2**beta - x1**beta) / (x2 - x1) - beta * x1 ** (beta - 1))
                / (x2 - x1)
            )
        else:
            divided = sp.simplify(
                (beta * x2 ** (beta - 1) - (x2**beta - x1**beta) / (x2 - x1))
                / (x2 - x1)
            )
        assert sp.simplify(quotient_value - divided) == 0


def check_euler_row_factor():
    X, x, y = sp.symbols("X x y", nonzero=True)
    q = (X - x) * (X - y)
    for multiplicity in (1, 2, 3):
        f = q**multiplicity
        jet = f
        for _ in range(multiplicity):
            jet = sp.expand(X * sp.diff(jet, X))
        got = sp.factor(jet.subs(X, x))
        expected = (
            sp.factorial(multiplicity)
            * (x * sp.diff(q, X).subs(X, x)) ** multiplicity
        )
        assert sp.simplify(got - expected) == 0


if __name__ == "__main__":
    check_block_identity()
    check_remainder_values()
    check_euler_row_factor()
    check_s2()
    check_s3()
    print("ok: first extra-jet Schur complement and S=2,3 factors")

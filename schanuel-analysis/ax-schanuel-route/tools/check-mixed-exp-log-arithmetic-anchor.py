#!/usr/bin/env python3
"""Exact symbolic checks for Note 1815's finite-descent obstruction."""

import sympy as sp


def main() -> None:
    h, a, E, L, c, w = sp.symbols("h a E L c w", nonzero=True)

    # The local jets contain E, L, and c=(1+a)^(-1).
    order = 7
    exp_jet = E * sum(h**r / sp.factorial(r) for r in range(order))
    log_jet = L + sum((-1) ** (r + 1) * c**r * h**r / r for r in range(1, order))
    assert sp.diff(exp_jet, h, 4).subs(h, 0) == E
    assert sp.diff(log_jet, h, 5).subs(h, 0) == 24 * c**5

    # The logarithmic local coordinate moves c into the exponential jet.
    reparam = E * sp.exp((1 + a) * (sp.exp(w) - 1))
    assert sp.simplify(reparam.subs(w, 0) - E) == 0
    assert sp.simplify(sp.diff(reparam, w).subs(w, 0) - E * (1 + a)) == 0
    second = sp.diff(reparam, w, 2).subs(w, 0)
    assert sp.expand(second - E * ((1 + a) + (1 + a) ** 2)) == 0

    # Trace-zero conjugate centers leave a nonconstant reciprocal invariant.
    y, U = sp.symbols("y U", nonzero=True)
    reciprocal_norm = sp.expand((1 + y) * (1 + 1 / y))
    assert sp.simplify(reciprocal_norm - (2 + y + 1 / y)) == 0
    assert sp.simplify(reciprocal_norm.subs(y + 1 / y, U)) != 2

    # A q-th-root norm removes u but retains the base parameter y.
    u, base, z = sp.symbols("u base z")
    for q in range(2, 8):
        resultant = sp.resultant(u**q - base, u - z, u)
        assert sp.expand(resultant - (-1) ** q * (z**q - base)) == 0

    # Iterating two root covers still lands in a nonconstant base expression.
    v = sp.symbols("v")
    first = sp.resultant(u**3 - base, u - v**2, u)
    second_norm = sp.resultant(v**2 - z, first, v)
    assert base in second_norm.free_symbols
    assert sp.Poly(second_norm, base).degree() > 0

    # A reciprocal Laurent norm can be constant only after unit-like input.
    A, B, d = sp.symbols("A B d", nonzero=True)
    linear_norm = sp.expand((A + B * y) * (A + B * d / y))
    assert y in linear_norm.free_symbols
    assert sp.expand(linear_norm).coeff(y, 1) == A * B
    assert sp.expand(linear_norm).coeff(y, -1) == A * B * d

    print("Note 1815 mixed exp-log arithmetic-anchor audit: PASS")
    print("local jet order checked:", order - 1)
    print("root-cover norms checked: q=2,...,7")
    print("finite norms retain a nonconstant invariant base parameter")


if __name__ == "__main__":
    main()

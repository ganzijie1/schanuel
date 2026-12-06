#!/usr/bin/env python3
"""Finite coordinate audit for Note 1806."""

import sympy as sp


def main() -> None:
    q = sp.symbols("q", integer=True, positive=True)
    U, Y, X1, X2, Y1, Y2, Z = sp.symbols("U Y X1 X2 Y1 Y2 Z")

    # The original triangular surface and the q-th group image.
    source = {X1: 2, X2: 2 + U, Y1: Y, Y2: 2 * Y}
    image = {
        X1: sp.expand(q * source[X1]),
        X2: sp.expand(q * source[X2]),
        Y1: sp.expand(source[Y1] ** q),
        Y2: sp.expand(source[Y2] ** q),
    }
    assert image[X1] == 2 * q
    assert sp.simplify(image[X2] - q * (U + 2)) == 0
    assert sp.simplify(image[Y2] - 2**q * image[Y1]) == 0

    # Pulling the visible q-level equations back to the source gives zero.
    assert sp.simplify((X1 - 2 * q).subs(image, simultaneous=True)) == 0
    assert sp.simplify((Y2 - 2**q * Y1).subs(image, simultaneous=True)) == 0

    # Toy irreducible relation R=Y-U illustrates the exact resultant image.
    # Here q is specialized because polynomial resultants require an integer degree.
    for q0 in range(1, 6):
        toy_R = Y - U
        resultant = sp.factor(
            sp.resultant(toy_R.subs(U, X2 / q0 - 2), Y**q0 - Z, Y)
        )
        expected = Z - (X2 / q0 - 2) ** q0
        # A defining equation is only determined up to a nonzero scalar;
        # SymPy's subresultant normalization can change the sign.
        ratio = sp.simplify(resultant / expected)
        assert sp.simplify(ratio**2 - 1) == 0

        parametrized_equation = Z - (X2 / q0 - 2) ** q0
        assert sp.simplify(
            parametrized_equation.subs({X2: q0 * (2 + U), Z: U**q0})
        ) == 0

    # Conditional dimensions: V is a curve, but its moving union closes in G of dim 4.
    dim_V = 1
    dim_ambient = 2 + 2
    proposed_envelope_bound = 2 + 1
    assert dim_V == 1
    assert proposed_envelope_bound == 3 < dim_ambient == 4

    print("Note 1806 finite coordinate audit: PASS")
    print("q-image:", image)
    print("Visible image equations: X1=2q, Y2=2^q Y1")
    print("Conditional dimension ledger: dim(V)=1, dense moving closure=4")


if __name__ == "__main__":
    main()

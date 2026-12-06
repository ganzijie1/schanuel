#!/usr/bin/env python3
"""Finite exact checks for Note 1899's variable toric quotient ledger."""

from __future__ import annotations

import sympy as sp


def check_determinant_vs_shear() -> None:
    q = sp.symbols("q", integer=True, positive=True)
    expanding = sp.Matrix([[q, 0], [0, 1]])
    shear = sp.Matrix([[1, q], [0, 1]])
    assert sp.factor(expanding.det()) == q
    assert shear.det() == 1
    # The shear norm grows while its finite kernel remains trivial.
    assert sum(abs(x) for x in shear) == q + 2


def check_exact_unimodular_round_trip() -> None:
    y1, y2, z1, z2 = sp.symbols("y1 y2 z1 z2", nonzero=True)
    q = 7
    f = y1**2 + 3 * y1 * y2**2 - 5

    # U_q sends (y1,y2) to (z1,z2)=(y1*y2^q,y2).
    g = f.subs({y1: z1 * z2 ** (-q), y2: z2})
    pulled_back = g.subs({z1: y1 * y2**q, z2: y2})
    assert sp.cancel(pulled_back - f) == 0

    old_coefficients = sorted(sp.Poly(f, y1, y2).coeffs())
    # Clear the Laurent monomial only to inspect the nonzero coefficients;
    # multiplying by a monomial does not change their multiset.
    cleared = sp.expand(g * z2 ** (2 * q))
    new_coefficients = sorted(sp.Poly(cleared, z1, z2).coeffs())
    assert old_coefficients == new_coefficients


def check_formal_window() -> None:
    kappa = 1.0
    codimension = 2.0

    def efficient(beta: float) -> bool:
        return codimension * beta <= kappa

    def height_gain(beta: float) -> bool:
        return beta > 0

    assert efficient(0.25) and height_gain(0.25)
    assert efficient(0.50) and height_gain(0.50)
    assert not efficient(0.75)
    assert efficient(0.0) and not height_gain(0.0)


def check_sample_kernel_orders() -> None:
    matrices = [
        sp.Matrix([[2, 0], [0, 3]]),
        sp.Matrix([[1, 11], [0, 1]]),
        sp.Matrix([[3, 1], [2, 1]]),
    ]
    assert [abs(int(a.det())) for a in matrices] == [6, 1, 1]


def main() -> None:
    check_determinant_vs_shear()
    check_exact_unimodular_round_trip()
    check_formal_window()
    check_sample_kernel_orders()
    print("Note 1899 variable-quotient checks: PASS")


if __name__ == "__main__":
    main()


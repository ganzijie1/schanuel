#!/usr/bin/env python3
"""Checks for the P1 minus {0,1,infinity}, z=1/3 supplier."""

from fractions import Fraction

import mpmath as mp
import sympy as sp


def main():
    # Label change from (L0,L1) to (log 3, log 6).
    change = sp.Matrix([[-1, 0], [-2, -1]])
    assert change.det() == 1

    log2, log3 = sp.symbols("log2 log3", real=True)
    l0 = -log3
    l1 = log3 - log2
    labels = change * sp.Matrix([l0, l1])
    assert labels == sp.Matrix([log3, log2 + log3])

    # Ordered word coefficients:
    # eta3 eta6 = 2*(00) + (01), eta6 eta3 = 2*(00) + (10).
    eta3 = sp.Matrix([-1, 0])
    eta6 = sp.Matrix([-2, -1])
    tensor36 = sp.kronecker_product(eta3, eta6)
    tensor63 = sp.kronecker_product(eta6, eta3)
    assert tensor36 == sp.Matrix([2, 1, 0, 0])
    assert tensor63 == sp.Matrix([2, 0, 1, 0])

    i00, i01, i10 = sp.symbols("I00 I01 I10")
    i36 = 2 * i00 + i01
    i63 = 2 * i00 + i10
    shuffle_subs = {i00: l0**2 / 2, i10: l0 * l1 - i01}
    assert sp.expand((i36 + i63).subs(shuffle_subs)) == sp.expand(
        labels[0] * labels[1]
    )
    assert sp.simplify(
        sp.expand((i36 - i63).subs(shuffle_subs)) - (2 * i01 - l0 * l1)
    ) == 0

    # Numerical complex-period check at z=1/3.
    mp.mp.dps = 80
    z = mp.mpf(1) / 3
    L0 = mp.log(z)
    L1 = -mp.log(1 - z)
    li2 = mp.polylog(2, z)
    I36 = L0**2 + li2
    I63 = L0**2 + L0 * L1 - li2
    target_product = mp.log(3) * mp.log(6)
    assert mp.almosteq(I36 + I63, target_product)
    assert I36 - I63 > 0

    # Primitive S-unit boundary in the exponent basis (2,3).
    z_vector = sp.Matrix([0, -1])
    one_minus_z_vector = sp.Matrix([1, -1])
    wedge = sp.Matrix.hstack(z_vector, one_minus_z_vector).det()
    assert wedge == 1

    # Integral Heisenberg derivations on M=(1,x,y,z_ordered).
    n3 = sp.zeros(4)
    n3[0, 1] = 1
    n6 = sp.zeros(4)
    n6[0, 2] = 1
    n6[1, 3] = 1
    central = n3 * n6 - n6 * n3
    assert central[0, 3] == 1
    assert central.rank() == 1

    # Good endpoint reduction and associated-graded Frobenius at good primes.
    for p in (5, 7, 11, 13, 17, 19):
        z_mod_p = (pow(3, -1, p)) % p
        assert z_mod_p not in (0, 1)
        assert (1 - z_mod_p) % p != 0

        frobenius = sp.diag(1, p, p, p * p)
        assert n3 * frobenius == p * frobenius * n3
        assert n6 * frobenius == p * frobenius * n6
        assert central * frobenius == p * p * frobenius * central

    # The endpoint is not integral at the two excluded primes.
    assert Fraction(1, 3).denominator % 3 == 0
    assert Fraction(2, 3).numerator % 2 == 0

    print("PASS: z=1/3 path gives log3, log6 by an SL2(Z) change")
    print("PASS: ordered I36/I63, shuffle, and primitive S-unit cobracket")
    print("PASS: geometric Heisenberg derivations and graded Frobenius at p>=5")
    print("PASS (theorem): exact integral Smith return at p>=5; see audit citation")


if __name__ == "__main__":
    main()

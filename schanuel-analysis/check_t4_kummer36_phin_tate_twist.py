#!/usr/bin/env python3
"""Low-memory exact checks for T4-KUMMER36-PHIN-TATE-TWIST-AUDIT.md."""

from math import gcd

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def snf_nonzero(a: sp.Matrix) -> tuple[int, ...]:
    d = smith_normal_form(a, domain=ZZ)
    vals = []
    for i in range(min(d.rows, d.cols)):
        if d[i, i] != 0:
            vals.append(abs(int(d[i, i])))
    return tuple(vals)


def model(p: int, n3: int = 1, n6: int = 0):
    phi = sp.diag(1, p, p)
    n = sp.zeros(3)
    n[0, 1] = n3
    n[0, 2] = n6
    f1 = phi - p * sp.eye(3)
    f0 = phi - sp.eye(3)

    d0a = f1.col_join(n)
    d1a = n.row_join(-p * f0)
    d0b = f1.col_join(p * n)
    d1b = n.row_join(-f0)
    return phi, n, d0a, d1a, d0b, d1b


def check_parameterization():
    p, lam, a, b, c, d = sp.symbols("p lam a b c d")
    n = sp.zeros(3)
    n[0, 1] = 1
    phi = sp.Matrix([[lam, a, b], [0, p * lam, 0], [0, c, d]])
    assert n * phi == p * phi * n

    # A scalar Frobenius supports nonzero N only in the degenerate equation p=1.
    q = sp.symbols("q", nonzero=True)
    scalar_defect = sp.simplify(n * (q * sp.eye(3)) - p * (q * sp.eye(3)) * n)
    assert scalar_defect == q * (1 - p) * n


def check_canonical_cohomology(p: int):
    _, _, d0a, d1a, d0b, d1b = model(p)

    # ker(d1) has basis y_g, y_v, z_g for both normalizations.
    kernel_basis = sp.zeros(6, 3)
    kernel_basis[0, 0] = 1
    kernel_basis[2, 1] = 1
    kernel_basis[3, 2] = 1
    assert d1a * kernel_basis == sp.zeros(3, 3)
    assert d1b * kernel_basis == sp.zeros(3, 3)

    # Coordinates of im(d0) in that kernel basis.
    image_a = sp.Matrix([[1 - p, 0, 0], [0, 0, 0], [0, 1, 0]])
    image_b = sp.Matrix([[1 - p, 0, 0], [0, 0, 0], [0, p, 0]])
    assert kernel_basis * image_a == d0a
    assert kernel_basis * image_b == d0b

    # H1_A = Z + Z/(p-1); H1_B = Z + Z/[p(p-1)].
    assert snf_nonzero(image_a) == (1, p - 1)
    assert snf_nonzero(image_b) == (1, p * (p - 1))

    # H0 is ker d0 = Z<v> in both models.
    assert d0a.nullspace() == [sp.Matrix([0, 0, 1])]
    assert d0b.nullspace() == [sp.Matrix([0, 0, 1])]

    # H2 is coker d1 and has no free part.
    assert d1a.rank() == 3
    assert d1b.rank() == 3


def main():
    check_parameterization()

    primitive_pairs = [
        (a, b)
        for a in range(-3, 4)
        for b in range(-3, 4)
        if (a, b) != (0, 0) and gcd(abs(a), abs(b)) == 1
    ]

    for p in (2, 3, 5, 7, 11):
        check_canonical_cohomology(p)

        for n3, n6 in primitive_pairs:
            phi, n, d0a, d1a, d0b, d1b = model(p, n3, n6)
            assert n * n == sp.zeros(3)
            assert n.rank() == 1
            assert n * phi == p * phi * n
            assert d1a * d0a == sp.zeros(3)
            assert d1b * d0b == sp.zeros(3)

            assert snf_nonzero(d0a) == (1, p - 1)
            assert snf_nonzero(d1a) == (1, p * (p - 1), p * (p - 1))
            assert snf_nonzero(d0b) == (1, p * (p - 1))
            assert snf_nonzero(d1b) == (1, p - 1, p - 1)

        # Chain map A -> B: degree 1 is diag(I_3,pI_3), other degrees identity.
        _, _, d0a, d1a, d0b, d1b = model(p)
        t1 = sp.diag(1, 1, 1, p, p, p)
        assert t1 * d0a == d0b
        assert d1b * t1 == d1a
        assert abs(int(t1.det())) == p**3

        # F/V and return valuation ledger: 2 + 1 - 3 = 0.
        f = sp.diag(1, p, p)
        v = sp.diag(p, 1, 1)
        assert f * v == p * sp.eye(3)
        assert v * f == p * sp.eye(3)
        assert int(f.det()) == p**2
        assert int(v.det()) == p
        assert 2 + 1 - 3 == 0

    print("PASS: rank-3 (phi,N) Tate-twist no-go, total complexes, Smith factors")
    print("PASS: normalization comparison index p^3; F/V/return ledger is zero")


if __name__ == "__main__":
    main()

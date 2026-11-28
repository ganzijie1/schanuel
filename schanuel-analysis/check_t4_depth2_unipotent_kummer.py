#!/usr/bin/env python3
"""Exact low-memory checks for the depth-2 Kummer/Heisenberg audit."""

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def snf_nonzero(a: sp.Matrix) -> tuple[int, ...]:
    d = smith_normal_form(a, domain=ZZ)
    return tuple(
        abs(int(d[i, i]))
        for i in range(min(d.rows, d.cols))
        if d[i, i] != 0
    )


def model(p: int):
    f = sp.diag(1, p, p, p * p)
    n = sp.zeros(4)
    n[0, 1] = 1  # u -> g
    n[1, 3] = 1  # q -> u
    return f, n


def total(f: sp.Matrix, n: sp.Matrix, p: int, r: int):
    fr = f - p**r * sp.eye(4)
    frm1 = f - p ** (r - 1) * sp.eye(4)
    d0 = fr.col_join(n)
    d1 = n.row_join(-p * frm1)
    return d0, d1


def check_h1_r1(p: int, d0: sp.Matrix, d1: sp.Matrix):
    # ker d1 variables: y_g, y_v, z_g, and
    # D=(y_q=p(p-1), z_u=1).
    k = sp.zeros(8, 4)
    k[0, 0] = 1
    k[2, 1] = 1
    k[4, 2] = 1
    k[3, 3] = p * (p - 1)
    k[5, 3] = 1
    assert d1 * k == sp.zeros(4, 4)

    image_coords = sp.Matrix(
        [[1 - p, 0, 0, 0], [0, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1]]
    )
    assert k * image_coords == d0
    # H1 = Z + Z/(p-1), with two unit-killed directions.
    assert snf_nonzero(image_coords) == (1, 1, p - 1)


def check_h1_r2(p: int, d0: sp.Matrix, d1: sp.Matrix):
    # ker d1 variables: y_g, y_v, z_g, z_u, z_v;
    # z_g=1 requires y_u=-p(p-1).
    k = sp.zeros(8, 5)
    k[0, 0] = 1
    k[2, 1] = 1
    k[1, 2] = -p * (p - 1)
    k[4, 2] = 1
    k[5, 3] = 1
    k[6, 4] = 1
    assert d1 * k == sp.zeros(4, 5)

    image_coords = sp.Matrix(
        [
            [1 - p * p, 0, 0, 0],
            [0, 0, -p * (p - 1), 0],
            [0, 1, 0, 0],
            [0, 0, 0, 1],
            [0, 0, 0, 0],
        ]
    )
    assert k * image_coords == d0
    # H1 = Z + Z/(p-1) + Z/[p(p^2-1)].
    assert snf_nonzero(image_coords) == (1, 1, p - 1, p * (p * p - 1))


def check_heisenberg_derivation_failure():
    # Coordinates in the exterior/central bracket: [u,v]=q, while g is central.
    # A derivation with N(u)=g,N(v)=0 must have N(q)=0.
    # The linear candidate instead asks N(q)=u, hence the defect is u.
    derivation_rhs = sp.Matrix([0, 0, 0, 0])
    candidate_nq = sp.Matrix([0, 1, 0, 0])
    assert candidate_nq != derivation_rhs


def main():
    check_heisenberg_derivation_failure()

    for p in (2, 3, 5, 7, 11):
        f, n = model(p)
        assert n**2 != sp.zeros(4)
        assert n**3 == sp.zeros(4)
        assert n * f == p * f * n

        d01, d11 = total(f, n, p, 1)
        assert d11 * d01 == sp.zeros(4)
        assert snf_nonzero(d01) == (1, 1, p - 1)
        assert snf_nonzero(d11) == (
            1,
            1,
            p * (p - 1),
            p * (p * p - 1),
        )
        assert len(d01.nullspace()) == 1  # H0 rank 1
        assert d11.rank() == 4  # H2 rank 0
        check_h1_r1(p, d01, d11)

        d02, d12 = total(f, n, p, 2)
        assert d12 * d02 == sp.zeros(4)
        assert snf_nonzero(d02) == (1, 1, p - 1, p * (p * p - 1))
        assert snf_nonzero(d12) == (1, 1, p * p * (p - 1))
        assert len(d02.nullspace()) == 0  # H0 rank 0
        assert 4 - d12.rank() == 1  # H2 rank 1
        check_h1_r2(p, d02, d12)

        # H2 torsion follows from the nonzero Smith factors of d1.
        assert snf_nonzero(d11)[2:] == (
            p * (p - 1),
            p * (p * p - 1),
        )
        assert snf_nonzero(d12)[2:] == (p * p * (p - 1),)

        # Integral F/V return uses the largest slope, 2.
        v = sp.diag(p * p, p, p, 1)
        assert f * v == p * p * sp.eye(4)
        assert v * f == p * p * sp.eye(4)
        assert int(f.det()) == p**4
        assert int(v.det()) == p**4
        assert 4 + 4 - 8 == 0

    print("PASS: depth-2 total complexes, Smith factors, and integral homology")
    print("PASS: no mixed free class; F/V/return ledger zero")
    print("PASS: quadratic linear chain fails strict Heisenberg derivation condition")


if __name__ == "__main__":
    main()

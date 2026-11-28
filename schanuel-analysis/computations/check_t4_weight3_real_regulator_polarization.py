#!/usr/bin/env python3
"""Checks for the real single-valued weight-three polarization audit."""

import mpmath as mp
import sympy as sp


def real_single_valued_l3(z: mp.mpf) -> mp.mpf:
    """Goncharov-Zagier L_3 on the real interval (0,1)."""
    ell = mp.log(z)
    return (
        mp.polylog(3, z)
        - ell * mp.polylog(2, z)
        - mp.mpf(1) / 3 * ell**2 * mp.log(1 - z)
    )


def real_single_valued_l3_derivative(z: mp.mpf) -> mp.mpf:
    ell = mp.log(z)
    m = mp.log(1 - z)
    return (m * ell / z + ell**2 / (1 - z)) / 3


def main() -> None:
    X, Y, A, B = sp.symbols("X Y A B", real=True)

    # Standard log-product sectors of L3(1/3) and L3(2/3), in the
    # formal label basis X=log(2), Y=log(3).
    cubic_13 = -sp.Rational(1, 3) * (X - Y) * Y**2
    cubic_23 = sp.Rational(1, 3) * Y * (X - Y) ** 2
    H13 = sp.hessian(cubic_13, (X, Y))
    H23 = sp.hessian(cubic_23, (X, Y))
    assert sp.factor(H13.det()) == -sp.Rational(4, 9) * Y**2
    assert sp.factor(H23.det()) == -sp.Rational(4, 9) * (X - Y) ** 2

    # Every nonzero real linear combination is indefinite at the actual
    # point because the quadratic Q(A,B) below is positive definite.
    H = sp.hessian(A * cubic_13 + B * cubic_23, (X, Y))
    Q = A**2 * Y**2 - A * B * Y * (X - Y) + B**2 * (X - Y) ** 2
    assert sp.simplify(H.det() + sp.Rational(4, 9) * Q) == 0
    q_matrix = sp.Matrix(
        [
            [Y**2, -Y * (X - Y) / 2],
            [-Y * (X - Y) / 2, (X - Y) ** 2],
        ]
    )
    assert sp.factor(q_matrix.det()) == sp.Rational(3, 4) * Y**2 * (X - Y) ** 2

    # Analytic z differentiation is one-dimensional.  The two local
    # log-coordinate tangents are independent only before identifying them
    # with the common (X,Y) constraint curve.
    local_tangents = sp.Matrix([[2, -1], [1, -2]])
    assert local_tangents.det() == -3
    assert local_tangents.T * local_tangents == sp.Matrix([[5, -4], [-4, 5]])
    assert sorted((local_tangents.T * local_tangents).eigenvals()) == [1, 9]

    # At 1/3: (a,b)=(-Y,X-Y); at 2/3: (a,b)=(X-Y,-Y).
    P13 = sp.Matrix([[0, -1], [1, -1]])
    P23 = sp.Matrix([[1, -1], [0, -1]])
    global_tangent_13 = P13.inv() * sp.Matrix([2, -1])
    global_tangent_23 = P23.inv() * sp.Matrix([1, -2])
    assert global_tangent_13 == sp.Matrix([-3, -2])
    assert global_tangent_23 == sp.Matrix([3, 2])
    assert sp.Matrix.hstack(global_tangent_13, global_tangent_23).rank() == 1

    # The same common tangent follows directly from e^Y=1+e^X:
    # 3 dY = 2 dX at (log 2,log 3).
    constraint_row = sp.Matrix([[-2, 3]])
    assert constraint_row * sp.Matrix([3, 2]) == sp.zeros(1, 1)

    mp.mp.dps = 80
    z13 = mp.mpf(1) / 3
    z23 = mp.mpf(2) / 3
    r13 = real_single_valued_l3(z13)
    r23 = real_single_valued_l3(z23)
    assert r13 > 0 and r23 > 0
    for z in (z13, z23):
        numerical_d1 = mp.diff(real_single_valued_l3, z)
        exact_d1 = real_single_valued_l3_derivative(z)
        assert mp.almosteq(numerical_d1, exact_d1)
        # This sign is a statement only on the one-dimensional z-curve.
        assert mp.diff(real_single_valued_l3, z, 2) < 0

    # Squaring any chosen two-label operator produces a positive Gram, but
    # its support normalization is its largest singular value.  For the
    # primitive local-tangent frame, stacking I_2 gives beta^2=2/10.
    stacked_gram = sp.eye(2) + local_tangents.T * local_tangents
    assert sorted(stacked_gram.eigenvals()) == [2, 10]
    assert sp.Rational(2, 10) == sp.Rational(1, 5)

    print("PASS: complete L3 log-product Hessians are individually indefinite")
    print("PASS: every nonzero real combination at 1/3 and 2/3 is indefinite")
    print("PASS: analytic z derivatives pull back to one common label tangent")
    print("PASS: positive Gram squaring remains operator-norm owned (beta^2=1/5)")
    print("T4_WEIGHT3_REAL_REGULATOR_POLARIZATION=PASS")


if __name__ == "__main__":
    main()

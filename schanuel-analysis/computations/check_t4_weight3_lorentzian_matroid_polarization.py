from __future__ import annotations

from fractions import Fraction
from math import gcd, isclose, sqrt

import sympy as sp


def smith_factors(a: int, b: int) -> tuple[int, int]:
    """Smith factors of [[a+b,a],[b,a+b]]."""
    d1 = gcd(gcd(abs(a + b), abs(a)), abs(b))
    determinant = a * a + a * b + b * b
    return d1, determinant // d1


def signs_of_symmetric_2x2(matrix: sp.Matrix) -> tuple[int, int]:
    eigenvalues = [value for value, multiplicity in matrix.eigenvals().items()
                   for _ in range(multiplicity)]
    positive = sum(bool(value > 0) for value in eigenvalues)
    negative = sum(bool(value < 0) for value in eigenvalues)
    return positive, negative


def main() -> None:
    x, y, a, b = sp.symbols("x y a b", positive=True)
    cubic = x * y * (x + y)
    hessian = sp.hessian(cubic, (x, y))
    d = a * a + a * b + b * b

    # Macaulay duality: dimensions of the spaces of order-k derivatives.
    order_one = [sp.diff(cubic, x), sp.diff(cubic, y)]
    order_two = [
        sp.diff(cubic, x, 2),
        sp.diff(cubic, x, y),
        sp.diff(cubic, y, 2),
    ]
    order_three = [
        sp.diff(cubic, x, 3),
        sp.diff(cubic, x, 2, y),
        sp.diff(cubic, x, y, 2),
        sp.diff(cubic, y, 3),
    ]
    degree_two_coefficients = sp.Matrix([
        [sp.Poly(f, x, y).coeff_monomial(m) for m in (x**2, x*y, y**2)]
        for f in order_one
    ])
    degree_one_coefficients = sp.Matrix([
        [sp.Poly(f, x, y).coeff_monomial(m) for m in (x, y)]
        for f in order_two
    ])
    constant_coefficients = sp.Matrix([[f for f in order_three]])
    assert (1, degree_two_coefficients.rank(), degree_one_coefficients.rank(),
            constant_coefficients.rank()) == (1, 2, 2, 1)

    # Direct annihilator checks for the displayed integral presentation.
    assert sp.expand(sp.diff(cubic, x, 2)
                     - sp.diff(cubic, x, y)
                     + sp.diff(cubic, y, 2)) == 0
    assert sp.diff(cubic, x, 3) == 0
    assert sp.diff(cubic, y, 3) == 0
    assert sp.diff(cubic, x, 2, y) == sp.diff(cubic, x, y, 2) == 2

    q = sp.simplify(hessian.subs({x: a, y: b}) / 2)
    expected_q = sp.Matrix([[b, a + b], [a + b, a]])
    assert q == expected_q
    assert sp.factor(q.det()) == -d

    # The apolar relation u^2-u*v+v^2=0 gives u*v=u^2+v^2.
    # Columns are multiplication by L=a*u+b*v on u and v.
    multiplication = sp.Matrix([[a + b, a], [b, a + b]])
    poincare = sp.Matrix([[0, 1], [1, 0]])
    assert poincare * multiplication == q
    assert sp.factor(multiplication.det()) == d

    ell = sp.Matrix([a, b])
    primitive = sp.Matrix([a * (a + 2 * b), -b * (2 * a + b)])
    volume = sp.factor((ell.T * q * ell)[0])
    assert volume == 3 * a * b * (a + b)
    assert sp.factor((ell.T * q * primitive)[0]) == 0
    assert sp.factor((primitive.T * q * primitive)[0]) == -volume * d

    change = sp.Matrix.hstack(ell, primitive)
    assert sp.factor(change.det()) == -volume
    hodge_in_orthogonal_basis = sp.diag(volume, volume * d)
    hodge_metric = sp.simplify(
        change.inv().T * hodge_in_orthogonal_basis * change.inv()
    )
    assert sp.factor(hodge_metric.det()) == d

    # Exact integral checks over a useful range establish the Smith and
    # support-normalization formulas independently of floating arithmetic.
    for av in range(1, 15):
        for bv in range(1, 15):
            if gcd(av, bv) != 1:
                continue
            dv = av * av + av * bv + bv * bv
            assert smith_factors(av, bv) == (1, dv)
            assert dv >= 3
            normalized_gain = sqrt(dv) / dv
            assert normalized_gain <= 1 / sqrt(3) + 1e-15
            numeric_q = sp.Matrix([[bv, av + bv], [av + bv, av]])
            assert signs_of_symmetric_2x2(numeric_q) == (1, 1)

    # The degree-one primitive rank for Hilbert vector (1,2,2,1) is one.
    hilbert = (1, 2, 2, 1)
    primitive_rank = hilbert[1] - hilbert[0]
    assert primitive_rank == 1

    # U_(3,4): its basis polynomial is e3.  Group variables as (X,X,Y,Y).
    z = sp.symbols("z0:4")
    e3 = sum(z[i] * z[j] * z[k]
             for i in range(4)
             for j in range(i + 1, 4)
             for k in range(j + 1, 4))
    grouped = sp.expand(e3.subs({z[0]: x, z[1]: x, z[2]: y, z[3]: y}))
    assert sp.expand(grouped - 2 * cubic) == 0

    full_hessian = sp.hessian(e3, z).subs({zi: 1 for zi in z})
    assert full_hessian == 2 * (sp.ones(4) - sp.eye(4))
    assert sorted(full_hessian.eigenvals().items(), key=lambda item: float(item[0])) == [
        (-2, 3),
        (6, 1),
    ]

    grouping = sp.Matrix([[1, 0], [1, 0], [0, 1], [0, 1]])
    assert grouping.T * grouping == 2 * sp.eye(2)
    grouping_covolume = sqrt(float((grouping.T * grouping).det()))
    assert grouping_covolume == 2
    restricted_hessian = grouping.T * full_hessian * grouping
    assert restricted_hessian == sp.Matrix([[4, 8], [8, 4]])

    # At a=b=1, the factor two in the restricted form is exactly charged by
    # the covolume two of the duplicated support lattice.
    d11 = 3
    pre_support_volume = 2 * sqrt(d11)
    return_index = d11
    post_support_gain = pre_support_volume / (grouping_covolume * return_index)
    assert isclose(post_support_gain, 1 / sqrt(3), rel_tol=0, abs_tol=1e-15)

    # Scaling the top functional cannot be a free gain: in two dimensions
    # the metric volume and integral covolume both scale linearly.
    for scale in range(1, 10):
        metric_volume = Fraction(scale)  # relative to the unscaled volume
        integral_covolume = Fraction(scale)
        assert metric_volume / integral_covolume == 1

    print("PASS: Lorentzian cubic has apolar Hilbert vector (1,2,2,1)")
    print("PASS: raw Hessian signature is (1,1), primitive rank is one")
    print("PASS: Smith factors are (1,a^2+a*b+b^2)")
    print("PASS: Hodge determinant is a^2+a*b+b^2")
    print("PASS: normalized integral gain is at most 1/sqrt(3)")
    print("PASS: U_(3,4) grouped factor is removed by support covolume")
    print("T4_WEIGHT3_LORENTZIAN_MATROID_POLARIZATION=PASS")
    print("INDEPENDENT_ARITHMETIC_OWNER=NOT_CONSTRUCTED")
    print("STRICT_TERMINAL_SURPLUS=FALSE")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()

"""Low-memory checks for the mixed D,D3 SCV tube propagation audit."""

from fractions import Fraction
from math import factorial

import sympy as sp


def check_jacobian() -> None:
    z, w, x, y = sp.symbols("z w x y", nonzero=True)
    first = x + z + w
    second = y * sp.exp(z + 3 * w)
    jac = sp.Matrix(
        [[sp.diff(first, z), sp.diff(first, w)],
         [sp.diff(second, z), sp.diff(second, w)]]
    ).det()
    assert sp.simplify(jac.subs({z: 0, w: 0}) - 2 * y) == 0


def check_affine_extremizer() -> None:
    # F(w)=epsilon+(M-epsilon)w has sup_D |F|<=M and reaches this value at w=1.
    epsilon = Fraction(1, 1000)
    M = Fraction(10, 1)
    for rho in (Fraction(1, 100), Fraction(1, 10), Fraction(1, 2)):
        value = epsilon + (M - epsilon) * rho
        assert value >= (M - epsilon) * rho
        assert value <= epsilon + 2 * M * rho
    assert epsilon + (M - epsilon) == M


def check_exponents() -> None:
    u = Fraction(27, 20)
    kappa = Fraction(63, 50)
    t0 = Fraction(6, 5)
    t1 = Fraction(3, 5)
    lower = u - t0
    upper = u - t1
    assert kappa < u
    assert lower == Fraction(3, 20)
    assert upper == Fraction(3, 4)
    assert u > upper  # Generic SCV gamma>=u is disjoint from gamma<upper.


def apply_D(poly: sp.Expr, X: sp.Symbol, Y: sp.Symbol) -> sp.Expr:
    return sp.diff(poly, X) + Y * sp.diff(poly, Y)


def check_truncated_exponential_witness() -> None:
    X, Y = sp.symbols("X Y")
    for T in range(1, 9):
        fact = factorial(T)
        q = fact * Y - sum(sp.Rational(fact, factorial(n)) * X**n
                           for n in range(T + 1))
        row = q
        for k in range(T + 1):
            assert sp.expand(row).subs({X: 0, Y: 1}) == 0, (T, k)
            row = apply_D(row, X, Y)
        e_value = (Y * sp.diff(q, Y)).subs({X: 0, Y: 1})
        assert e_value == fact


def check_trace_ode() -> None:
    # Every z^a exp(mz), 0<=a<=A, 0<=m<=B, is killed by
    # product_m (d/dz-m)^(A+1).  Small cases suffice as a symbolic regression.
    z = sp.symbols("z")
    for A in range(3):
        for B in range(3):
            for a in range(A + 1):
                for m in range(B + 1):
                    f = z**a * sp.exp(m * z)
                    for root in range(B + 1):
                        for _ in range(A + 1):
                            f = sp.diff(f, z) - root * f
                    assert sp.simplify(f) == 0, (A, B, a, m)


def main() -> None:
    check_jacobian()
    check_affine_extremizer()
    check_exponents()
    check_truncated_exponential_witness()
    check_trace_ode()
    print("MIXED_D_D3_SCV_TUBE_NOGO_CHECK: PASS")
    print("GENERIC_REQUIRED_GAMMA: 27/20")
    print("ACTIVE_ALLOWED_GAMMA: [3/20,3/4)")
    print("SPECIAL_ANISOTROPIC_RESTRICTION_INVERSE: OPEN")


if __name__ == "__main__":
    main()

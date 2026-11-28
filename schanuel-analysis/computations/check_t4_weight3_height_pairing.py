"""Exact and high-precision checks for the weight-three height audit."""

from __future__ import annotations

from fractions import Fraction

import mpmath as mp
import sympy as sp


def valuation(value: Fraction, prime: int) -> int:
    numerator = abs(value.numerator)
    denominator = value.denominator
    result = 0
    while numerator and numerator % prime == 0:
        numerator //= prime
        result += 1
    while denominator % prime == 0:
        denominator //= prime
        result -= 1
    return result


def unit_residue(value: Fraction, prime: int) -> int:
    power = valuation(value, prime)
    if power >= 0:
        unit = value / Fraction(prime**power, 1)
    else:
        unit = value * Fraction(prime ** (-power), 1)
    numerator = unit.numerator % prime
    denominator = unit.denominator % prime
    return numerator * pow(denominator, -1, prime) % prime


def mod_power(value: int, exponent: int, prime: int) -> int:
    if exponent >= 0:
        return pow(value, exponent, prime)
    return pow(pow(value, -1, prime), -exponent, prime)


def tame_symbol(a: Fraction, b: Fraction, prime: int) -> int:
    va = valuation(a, prime)
    vb = valuation(b, prime)
    ua = unit_residue(a, prime)
    ub = unit_residue(b, prime)
    sign = -1 if (va * vb) % 2 else 1
    result = sign * mod_power(ua, vb, prime) * mod_power(ub, -va, prime)
    return result % prime


def radial_second_derivative(z: mp.mpf) -> mp.mpf:
    u = mp.log(z)
    return (
        mp.log(1 - z)
        + u * z / (1 - z)
        + u**2 * z / (1 - z) ** 2
    ) / 3


def main() -> None:
    # Symbolic verification of the single-valued trilogarithm derivative.
    u = sp.symbols("u", real=True)
    z = sp.exp(u)
    q = (
        sp.polylog(3, z)
        - u * sp.polylog(2, z)
        - sp.Rational(1, 3) * u**2 * sp.log(1 - z)
    )
    target = sp.Rational(1, 3) * (
        sp.log(1 - z) + u * z / (1 - z) + u**2 * z / (1 - z) ** 2
    )
    difference = sp.diff(q, u, 2) - target
    difference = difference.subs(sp.polylog(1, z), -sp.log(1 - z))
    assert sp.simplify(difference) == 0

    # Rational interval proof that a,b are positive.  A=log(3), B=log(3/2).
    mp.mp.dps = 70
    actual_a_log = mp.log(3)
    actual_b_log = mp.log(mp.mpf(3) / 2)
    assert mp.mpf(1098) / 1000 < actual_a_log < mp.mpf(1099) / 1000
    assert mp.mpf(405) / 1000 < actual_b_log < mp.mpf(406) / 1000
    a_lower = (
        sp.Rational(405, 1000)
        + sp.Rational(1098, 1000) / 2
        - sp.Rational(3, 4) * sp.Rational(1099, 1000) ** 2
    ) / 3
    b_lower = (
        sp.Rational(1098, 1000)
        + 2 * sp.Rational(405, 1000)
        - 6 * sp.Rational(406, 1000) ** 2
    ) / 3
    assert a_lower > 0
    assert b_lower > 0

    q1 = radial_second_derivative(mp.mpf(1) / 3)
    q2 = radial_second_derivative(mp.mpf(2) / 3)
    assert q1 < 0 and q2 < 0
    a = -q1
    b = -q2

    # Exact formal Hessian algebra.
    aa, bb = sp.symbols("a b", positive=True)
    v1 = sp.Matrix([[-1, 0]])
    v2 = sp.Matrix([[-2, 1]])
    h_symbolic = aa * (v1.T * v1) + bb * (v2.T * v2)
    assert h_symbolic == sp.Matrix([[aa + 4 * bb, -2 * bb], [-2 * bb, bb]])
    assert sp.factor(h_symbolic.det()) == aa * bb
    assert sp.trace(h_symbolic) == aa + 5 * bb

    h00 = a + 4 * b
    h01 = -2 * b
    h11 = b
    trace = h00 + h11
    determinant = h00 * h11 - h01**2
    discriminant = mp.sqrt(trace**2 - 4 * determinant)
    lambda_min = (trace - discriminant) / 2
    lambda_max = (trace + discriminant) / 2
    assert determinant > 0 and lambda_min > 0

    support_cost_squared = a + 5 * b
    normalized_beta_squared = lambda_min / support_cost_squared
    normalized_beta = mp.sqrt(normalized_beta_squared)
    assert normalized_beta < 1

    # The genuine geometric log locus exp(u)+exp(v)=1 has tangent rank one.
    tangent_one_third = sp.Matrix([[sp.Rational(1, 3), sp.Rational(2, 3)]])
    tangent_two_thirds = sp.Matrix([[sp.Rational(2, 3), sp.Rational(1, 3)]])
    assert tangent_one_third.rank() == 1
    assert tangent_two_thirds.rank() == 1

    # Finite-place support and tame-symbol distinction.
    one_third = Fraction(1, 3)
    two_thirds = Fraction(2, 3)
    valuation_matrix = sp.Matrix([
        [valuation(one_third, 2), valuation(one_third, 3)],
        [valuation(two_thirds, 2), valuation(two_thirds, 3)],
    ])
    assert valuation_matrix == sp.Matrix([[0, -1], [1, -1]])
    assert valuation_matrix.det() == 1
    assert tame_symbol(one_third, two_thirds, 2) == 1
    assert tame_symbol(one_third, two_thirds, 3) == 1
    for prime in (5, 7, 11, 13):
        assert valuation(one_third, prime) == 0
        assert valuation(two_thirds, prime) == 0

    print("T4_WEIGHT3_HEIGHT_PAIRING: PASS")
    print(f"a={mp.nstr(a, 18)}")
    print(f"b={mp.nstr(b, 18)}")
    print(f"formal_hessian_det={mp.nstr(determinant, 18)}")
    print(f"formal_lambda_min={mp.nstr(lambda_min, 18)}")
    print(f"formal_lambda_max={mp.nstr(lambda_max, 18)}")
    print(f"support_normalized_beta={mp.nstr(normalized_beta, 18)}")
    print("genuine_geometric_tangent_rank=1")
    print("bad_prime_exponent_support_determinant=1")
    print("tame_symbol_2=1")
    print("tame_symbol_3=1")
    print("WEIGHT3_POSITIVE_HEIGHT_STRICT_TERMINAL=NOT_CONSTRUCTED")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()

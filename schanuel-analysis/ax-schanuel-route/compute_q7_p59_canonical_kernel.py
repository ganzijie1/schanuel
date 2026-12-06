#!/usr/bin/env python3
"""Compute the canonical-subgroup kernel polynomial for Q=7, p=59.

The output is the distinguished factor W(t) modulo p^2 or p^3, where t=-x/y and
[p](t)/t = U(t) W(t), U a unit, W monic of degree p-1.
Only the Python standard library is required.
"""

from __future__ import annotations

import argparse
import json
import time
from fractions import Fraction


P = 59
DEGREE = P - 1
A = Fraction(-7, 12)
B = Fraction(-5, 54)


def mul(left, right, length):
    result = [Fraction(0)] * length
    for i, x in enumerate(left[:length]):
        if not x:
            continue
        for j, y in enumerate(right[: length - i]):
            if y:
                result[i + j] += x * y
    return result


def inverse(series, length):
    result = [Fraction(0)] * length
    result[0] = Fraction(1) / series[0]
    for degree in range(1, length):
        result[degree] = -sum(
            (series[i] * result[degree - i] for i in range(1, degree + 1)),
            Fraction(0),
        ) / series[0]
    return result


def compose(outer, inner, length):
    result = [Fraction(0)] * length
    power = [Fraction(0)] * length
    power[0] = 1
    for coefficient in outer[:length]:
        if coefficient:
            for degree, value in enumerate(power):
                if value:
                    result[degree] += coefficient * value
        power = mul(power, inner, length)
    return result


def formal_logarithm(length):
    # Put u=1/x=t^2*v.  The curve equation gives
    # v=1+A*t^4*v^2+B*t^6*v^3 and dx/(2y)=1+t*v'/(2v).
    v = [Fraction(0)] * length
    v[0] = 1
    for _ in range(length):
        v2 = mul(v, v, length)
        v3 = mul(v2, v, length)
        updated = [Fraction(0)] * length
        updated[0] = 1
        for i in range(length - 4):
            updated[i + 4] += A * v2[i]
        for i in range(length - 6):
            updated[i + 6] += B * v3[i]
        if updated == v:
            break
        v = updated
    else:
        raise RuntimeError("formal x-coordinate iteration did not stabilize")

    half_t_v_prime = [Fraction(0)] * length
    for i in range(1, length):
        half_t_v_prime[i] = Fraction(i, 2) * v[i]
    omega = mul(half_t_v_prime, inverse(v, length), length)
    omega[0] += 1
    logarithm = [Fraction(0)] * length
    for i in range(length - 1):
        logarithm[i + 1] = omega[i] / Fraction(i + 1)
    return logarithm


def compositional_inverse(series, length):
    result = [Fraction(0)] * length
    result[1] = 1
    for degree in range(2, length):
        result[degree] = -compose(series, result, degree + 1)[degree]
    return result


def p_series(length):
    logarithm = formal_logarithm(length)
    exponential = compositional_inverse(logarithm, length)
    return compose(exponential, [P * x for x in logarithm], length)


def rational_mod(value, modulus):
    if value.denominator % P == 0:
        raise ArithmeticError("unexpected p-adic denominator")
    return value.numerator * pow(value.denominator, -1, modulus) % modulus


def canonical_kernel_mod_p2():
    # To determine W mod p^2, U mod p is needed through degree p-2.
    # Since [p](t)/t mod p=t^(p-1)U_0(t), this requires [p] through
    # degree 2(p-1).
    length = 2 * DEGREE + 2
    multiplication = p_series(length)
    modulus = P * P
    divided = [rational_mod(multiplication[i + 1], modulus) for i in range(length - 1)]

    unit_mod_p = [divided[DEGREE + i] % P for i in range(DEGREE)]
    if unit_mod_p[0] != (-4) % P:
        raise AssertionError("Hasse coefficient does not equal a_59 mod 59")

    low_div_p = []
    for i in range(DEGREE):
        if divided[i] % P:
            raise AssertionError("low coefficient of [p](t)/t is not divisible by p")
        low_div_p.append((divided[i] // P) % P)

    inverse_unit = [0] * DEGREE
    inverse_unit[0] = pow(unit_mod_p[0], -1, P)
    for degree in range(1, DEGREE):
        inverse_unit[degree] = (
            -sum(unit_mod_p[i] * inverse_unit[degree - i] for i in range(1, degree + 1))
            * inverse_unit[0]
        ) % P

    w1 = [
        sum(inverse_unit[j] * low_div_p[i - j] for j in range(i + 1)) % P
        for i in range(DEGREE)
    ]

    # Verify U_0*w_1=([p](t)/t)_low/p modulo (p,t^(p-1)).
    for degree in range(DEGREE):
        check = sum(unit_mod_p[j] * w1[degree - j] for j in range(degree + 1)) % P
        if check != low_div_p[degree]:
            raise AssertionError("Weierstrass preparation check failed")

    coefficient_t_p = rational_mod(multiplication[P], P)
    if coefficient_t_p != (-4) % P:
        raise AssertionError("formal p-series and point-count trace disagree")
    return w1, coefficient_t_p


def convolution_coefficient(left, right, degree):
    return sum(
        left[j] * right[degree - j]
        for j in range(max(0, degree - len(right) + 1), min(len(left) - 1, degree) + 1)
    )


def canonical_kernel_mod_p3():
    # The second Weierstrass digit needs U_0 through degree 2d-1, hence
    # [p](t) through degree 3d, where d=p-1.
    length = 3 * DEGREE + 1
    multiplication = p_series(length)
    modulus = P**3
    divided = [rational_mod(multiplication[i + 1], modulus) for i in range(length - 1)]
    unit0 = [divided[DEGREE + i] % P for i in range(2 * DEGREE)]
    if unit0[0] != (-4) % P:
        raise AssertionError("Hasse coefficient does not equal a_59 mod 59")

    inverse_unit0 = [0] * DEGREE
    inverse_unit0[0] = pow(unit0[0], -1, P)
    for degree in range(1, DEGREE):
        inverse_unit0[degree] = (
            -sum(unit0[i] * inverse_unit0[degree - i] for i in range(1, degree + 1))
            * inverse_unit0[0]
        ) % P

    low_digit1 = []
    for i in range(DEGREE):
        if divided[i] % P:
            raise AssertionError("low coefficient is not divisible by p")
        low_digit1.append((divided[i] // P) % P)
    w1 = [
        sum(inverse_unit0[j] * low_digit1[i - j] for j in range(i + 1)) % P
        for i in range(DEGREE)
    ]

    unit1 = []
    for n in range(DEGREE):
        index = DEGREE + n
        numerator = divided[index] - unit0[n]
        if numerator % P:
            raise AssertionError("first unit digit is not integral")
        unit1.append(
            (numerator // P - convolution_coefficient(unit0, w1, index)) % P
        )

    second_rhs = []
    for i in range(DEGREE):
        numerator = divided[i] - P * convolution_coefficient(unit0, w1, i)
        if numerator % (P * P):
            raise AssertionError("second kernel digit is not integral")
        second_rhs.append(
            (numerator // (P * P) - convolution_coefficient(unit1, w1, i)) % P
        )
    w2 = [
        sum(inverse_unit0[j] * second_rhs[i - j] for j in range(i + 1)) % P
        for i in range(DEGREE)
    ]

    for i in range(DEGREE):
        predicted = (
            P * convolution_coefficient(unit0, w1, i)
            + P * P * (
                convolution_coefficient(unit0, w2, i)
                + convolution_coefficient(unit1, w1, i)
            )
        ) % modulus
        if predicted != divided[i]:
            raise AssertionError("mod-p^3 Weierstrass preparation check failed")
    return w1, w2, rational_mod(multiplication[P], P)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--json", action="store_true", help="emit machine-readable output")
    parser.add_argument("--precision", type=int, choices=(2, 3), default=2)
    args = parser.parse_args()
    started = time.time()
    if args.precision == 2:
        w1, hasse = canonical_kernel_mod_p2()
        w2 = None
    else:
        w1, w2, hasse = canonical_kernel_mod_p3()
    nonzero = [[i, value] for i, value in enumerate(w1) if value]
    result = {
        "prime": P,
        "parameter": "t=-x/y",
        "curve": "y^2=x^3-(7/12)x-5/54",
        "a_59": -4,
        "hasse_coefficient_mod_59": hasse,
        "kernel_degree": DEGREE,
        "modulus": P ** args.precision,
        "formula": (
            "W(t)=t^58+59*w1(t) mod 59^2"
            if w2 is None
            else "W(t)=t^58+59*w1(t)+59^2*w2(t) mod 59^3"
        ),
        "w1_coefficients_low_to_high": w1,
        "w1_nonzero_terms": nonzero,
        "self_checks": [
            "coefficient of t^59 in [59](t) is -4 mod 59",
            "W(t) is t^58 mod 59",
            "U0*w1 equals the low part of ([59](t)/t)/59 mod (59,t^58)",
        ],
        "elapsed_seconds": round(time.time() - started, 3),
    }
    if w2 is not None:
        result["w2_coefficients_low_to_high"] = w2
        result["w2_nonzero_terms"] = [[i, value] for i, value in enumerate(w2) if value]
        result["self_checks"].append(
            "low 58 coefficients of [59](t)/t=U(t)W(t) agree mod 59^3"
        )
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(result["formula"])
        print("Hasse coefficient:", hasse)
        print("nonzero w1 terms:", nonzero)
        if w2 is not None:
            print("nonzero w2 terms:", result["w2_nonzero_terms"])
        print("self-checks: PASS")


if __name__ == "__main__":
    main()

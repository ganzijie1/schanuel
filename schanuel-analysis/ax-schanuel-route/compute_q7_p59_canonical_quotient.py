#!/usr/bin/env python3
"""Compute the canonical 59-quotient in the differential-factor-59 gauge.

The calculation uses FLINT rational power series, p-adic Weierstrass
preparation through p^15, and scaled finite-flat traces.  It never adjoins
the 58 nonzero canonical-subgroup points.
"""

from __future__ import annotations

import argparse
import json
import time

from flint import ctx, fmpq, fmpq_series


P = 59
D = P - 1
PRECISION = 15
MODULUS = P**PRECISION
A_Q = fmpq(-7, 12)
B_Q = fmpq(-5, 54)

EXPECTED_W1 = {
    0: 44, 4: 33, 6: 2, 8: 22, 10: 32, 12: 3, 14: 54, 16: 27,
    18: 41, 20: 22, 22: 11, 24: 6, 26: 47, 28: 25, 30: 33,
    32: 25, 34: 52, 36: 15, 38: 32, 40: 18, 42: 13, 44: 4,
    46: 26, 48: 9, 50: 7, 52: 17, 54: 34, 56: 36,
}
EXPECTED_W2 = {
    0: 41, 2: 18, 4: 2, 6: 10, 8: 49, 10: 8, 12: 10, 14: 21,
    16: 9, 18: 19, 20: 17, 22: 21, 24: 28, 26: 5, 28: 3,
    30: 49, 32: 22, 34: 54, 36: 13, 38: 17, 40: 22, 42: 52,
    44: 40, 46: 49, 48: 14, 50: 3, 52: 27, 54: 24, 56: 48,
}


def qmod(value, modulus=MODULUS):
    return int(value.p) % modulus * pow(int(value.q), -1, modulus) % modulus


def convolution(left, right, length, modulus=MODULUS):
    result = [0] * length
    for i, x in enumerate(left):
        if not x:
            continue
        for j, y in enumerate(right[: length - i]):
            result[i + j] = (result[i + j] + x * y) % modulus
    return result


def inverse_series(series, length, modulus=MODULUS):
    result = [0] * length
    result[0] = pow(series[0], -1, modulus)
    for degree in range(1, length):
        result[degree] = (
            -result[0]
            * sum(series[i] * result[degree - i] for i in range(1, degree + 1))
        ) % modulus
    return result


def formal_data():
    unit_length = (PRECISION + 1) * D
    length = D + unit_length + 2
    ctx.cap = length
    variable = fmpq_series([0, 1])

    # 1/x=t^2*v and v=1+A*t^4*v^2+B*t^6*v^3.
    v = fmpq_series([1])
    for _ in range((length + 3) // 4 + 3):
        v = 1 + A_Q * variable**4 * v**2 + B_Q * variable**6 * v**3

    omega = 1 + variable * v.derivative() / (2 * v)
    logarithm = omega.integral()
    multiplication = logarithm.reversion()(P * logarithm)
    divided = [qmod(multiplication[i + 1]) for i in range(length - 1)]

    # Solve F=U*(t^58+w) by p-adic contraction.  The low polynomial w is
    # divisible by p, so each pass gains at least one p-adic digit.
    w = [0] * D
    for _ in range(PRECISION + 2):
        unit = divided[D : D + unit_length]
        for _ in range(PRECISION + 2):
            product = convolution(unit, w, unit_length + D)
            updated = [
                (divided[D + n] - product[D + n]) % MODULUS
                for n in range(unit_length)
            ]
            if updated == unit:
                break
            unit = updated
        updated_w = convolution(inverse_series(unit, D), divided[:D], D)
        if updated_w == w:
            break
        w = updated_w

    product = convolution(unit, w, unit_length + D)
    if any((divided[i] - product[i]) % MODULUS for i in range(D)):
        raise AssertionError("low Weierstrass factorization failed modulo 59^15")

    hasse = qmod(multiplication[P], P)
    if hasse != (-4) % P:
        raise AssertionError("formal p-series Hasse coefficient is not -4 mod 59")
    for degree in range(D):
        if (w[degree] // P) % P != EXPECTED_W1.get(degree, 0):
            raise AssertionError("fast preparation disagrees with verified w1")
        if (w[degree] // P**2) % P != EXPECTED_W2.get(degree, 0):
            raise AssertionError("fast preparation disagrees with verified w2")

    return w, 1 / v, length, hasse


def quotient_coefficients(w, inverse_v, series_length):
    def reduce_polynomial(poly):
        poly = [coefficient % MODULUS for coefficient in poly]
        for degree in range(len(poly) - 1, D - 1, -1):
            coefficient = poly[degree]
            if coefficient:
                for j in range(D):
                    poly[degree - D + j] = (
                        poly[degree - D + j] - coefficient * w[j]
                    ) % MODULUS
        return (poly[:D] + [0] * D)[:D]

    def multiply(left, right):
        return reduce_polynomial(convolution(left, right, len(left) + len(right) - 1))

    inverse_v_reduced = reduce_polynomial(
        [qmod(inverse_v[i]) for i in range(series_length - 1)]
    )

    # z=p/t is integral.  From W(t)=0 and W(0)=p*u0,
    # z=-(t^(D-1)+w_(D-1)t^(D-2)+...+w_1)/u0.
    if w[0] % P:
        raise AssertionError("canonical constant coefficient is not divisible by 59")
    u0 = (w[0] // P) % P ** (PRECISION - 1)
    inverse_u0 = pow(u0, -1, P ** (PRECISION - 1))
    z = [0] * D
    for degree in range(D - 1):
        z[degree] = -(w[degree + 1] % MODULUS) * inverse_u0 % MODULUS
    z[D - 1] = -inverse_u0 % MODULUS

    parameter = [0, 1] + [0] * (D - 2)
    parameter_times_z = multiply(parameter, z)
    if parameter_times_z[0] != P or any(parameter_times_z[1:]):
        raise AssertionError("finite-flat identity t*(p/t)=p failed")

    # X=p^2*x=(p/t)^2/v is integral in the subgroup algebra.
    scaled_x = multiply(multiply(z, z), inverse_v_reduced)

    # Newton sums for the roots of W.
    power_sums = [0] * D
    power_sums[0] = D
    for k in range(1, D):
        value = k * w[D - k]
        value += sum(w[D - j] * power_sums[k - j] for j in range(1, k))
        power_sums[k] = -value % MODULUS

    def trace(element):
        return sum(element[i] * power_sums[i] for i in range(D)) % MODULUS

    scaled_x2 = multiply(scaled_x, scaled_x)
    scaled_x3 = multiply(scaled_x2, scaled_x)
    trace_x = trace(scaled_x)
    trace_x2 = trace(scaled_x2)
    trace_x3 = trace(scaled_x3)
    a = qmod(A_Q)
    b = qmod(B_Q)

    # Standard Velu has differential factor 1.  Scaling the target so that
    # q^*omega'=p*omega divides A_V and B_V by p^4 and p^6.  Since
    # x=scaled_x/p^2, the integral numerators below must be divisible by
    # p^8 and p^12 respectively.
    numerator_a = (
        P**4 * a - 5 * (3 * trace_x2 + P**4 * D * a)
    ) % MODULUS
    numerator_b = (
        P**6 * b
        - 7 * (5 * trace_x3 + 3 * a * P**4 * trace_x + 2 * b * D * P**6)
    ) % MODULUS

    if numerator_a % P**8 or numerator_b % P**12:
        raise AssertionError("Velu sums do not have the required Igusa divisibility")
    target_modulus = P**3
    target_a = numerator_a // P**8 % target_modulus
    target_b = numerator_b // P**12 % target_modulus
    return target_a, target_b, numerator_a, numerator_b


def valuation(value):
    if value == 0:
        return PRECISION
    result = 0
    while value % P == 0:
        result += 1
        value //= P
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    started = time.time()
    w, inverse_v, series_length, hasse = formal_data()
    target_a, target_b, numerator_a, numerator_b = quotient_coefficients(
        w, inverse_v, series_length
    )

    modulus = P**3
    discriminant = -16 * (4 * target_a**3 + 27 * target_b**2) % P
    target_j = 1728 * 4 * target_a**3 * pow(
        (4 * target_a**3 + 27 * target_b**2) % P, -1, P
    ) % P
    source_a = qmod(A_Q, P)
    source_b = qmod(B_Q, P)
    source_j = 1728 * 4 * source_a**3 * pow(
        (4 * source_a**3 + 27 * source_b**2) % P, -1, P
    ) % P
    if not discriminant or target_j != source_j:
        raise AssertionError("target is not a smooth Frobenius lift modulo 59")

    result = {
        "prime": P,
        "working_precision": PRECISION,
        "working_modulus": MODULUS,
        "target_modulus": modulus,
        "gauge": "q^*omega_target=59*omega_source",
        "A_target_mod_59^3": target_a,
        "B_target_mod_59^3": target_b,
        "velu_A_numerator_valuation": valuation(numerator_a),
        "velu_B_numerator_valuation": valuation(numerator_b),
        "target_discriminant_mod_59": discriminant,
        "source_j_mod_59": source_j,
        "target_j_mod_59": target_j,
        "hasse_coefficient_mod_59": hasse,
        "kernel_constant_base59_digits": [
            (w[0] // P**digit) % P for digit in range(1, PRECISION)
        ],
        "elapsed_seconds": round(time.time() - started, 3),
        "self_checks": [
            "fast p-adic preparation reproduces every verified w1 and w2 coefficient",
            "low coefficients of [59](t)/t=U(t)W(t) vanish modulo 59^15",
            "t*(59/t)=59 in the finite-flat kernel algebra",
            "Velu numerators have valuations at least 8 and 12",
            "target discriminant is a unit and target j equals source j modulo 59",
        ],
    }
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"E': y^2=x^3+{target_a}*x+{target_b} mod 59^3")
        print("Velu numerator valuations:", valuation(numerator_a), valuation(numerator_b))
        print("source/target j mod 59:", source_j, target_j)
        print("target discriminant mod 59:", discriminant)
        print("self-checks: PASS")


if __name__ == "__main__":
    main()

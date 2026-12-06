#!/usr/bin/env python3
"""Independent audit of the Q=7, p=59 canonical quotient coefficients.

The kernel polynomial is imported from the preparation routine, but all
finite-flat traces below are recomputed as traces of multiplication matrices,
not from the Newton sums used by the quotient implementation.
"""

import compute_q7_p59_canonical_quotient as source


P = source.P
D = source.D
MODULUS = source.MODULUS


def convolution(left, right):
    result = [0] * (len(left) + len(right) - 1)
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            result[i + j] = (result[i + j] + x * y) % MODULUS
    return result


def valuation(value):
    if value == 0:
        return source.PRECISION
    result = 0
    while value % P == 0:
        value //= P
        result += 1
    return result


def point_count(a, b):
    return 1 + sum(
        1 + (0 if rhs == 0 else 1 if pow(rhs, (P - 1) // 2, P) == 1 else -1)
        for x in range(P)
        for rhs in [(x**3 + a * x + b) % P]
    )


def main():
    w, inverse_v, series_length, _ = source.formal_data()

    def reduce_polynomial(poly):
        result = [coefficient % MODULUS for coefficient in poly]
        for degree in range(len(result) - 1, D - 1, -1):
            leading = result[degree]
            if leading:
                for j in range(D):
                    result[degree - D + j] = (
                        result[degree - D + j] - leading * w[j]
                    ) % MODULUS
        return (result[:D] + [0] * D)[:D]

    def multiply(left, right):
        return reduce_polynomial(convolution(left, right))

    def multiplication_trace(element):
        # Column j is multiplication by element on t^j; only its j-th
        # coefficient contributes to the matrix trace.
        result = 0
        basis = [1] + [0] * (D - 1)
        parameter = [0, 1] + [0] * (D - 2)
        for j in range(D):
            result = (result + multiply(element, basis)[j]) % MODULUS
            basis = multiply(basis, parameter)
        return result

    # Recompute [59](t)/t and check the full polynomial remainder modulo W.
    # This is stronger than checking only the low coefficient identity used
    # while constructing the fixed point.
    source.ctx.cap = series_length
    variable = source.fmpq_series([0, 1])
    v = 1 / inverse_v
    omega = 1 + variable * v.derivative() / (2 * v)
    logarithm = omega.integral()
    multiplication = logarithm.reversion()(P * logarithm)
    divided = [
        source.qmod(multiplication[i + 1])
        for i in range(series_length - 1)
    ]
    assert reduce_polynomial(divided) == [0] * D

    inverse_v_reduced = reduce_polynomial(
        [source.qmod(inverse_v[i]) for i in range(series_length - 1)]
    )
    u0 = (w[0] // P) % P ** (source.PRECISION - 1)
    inverse_u0 = pow(u0, -1, P ** (source.PRECISION - 1))
    z = [0] * D
    for degree in range(D - 1):
        z[degree] = -w[degree + 1] * inverse_u0 % MODULUS
    z[D - 1] = -inverse_u0 % MODULUS

    scaled_x = multiply(multiply(z, z), inverse_v_reduced)
    scaled_x2 = multiply(scaled_x, scaled_x)
    scaled_x3 = multiply(scaled_x2, scaled_x)
    trace_x = multiplication_trace(scaled_x)
    trace_x2 = multiplication_trace(scaled_x2)
    trace_x3 = multiplication_trace(scaled_x3)

    a = source.qmod(source.A_Q)
    b = source.qmod(source.B_Q)
    numerator_a = (
        P**4 * a - 5 * (3 * trace_x2 + P**4 * D * a)
    ) % MODULUS
    numerator_b = (
        P**6 * b
        - 7 * (5 * trace_x3 + 3 * a * P**4 * trace_x + 2 * b * D * P**6)
    ) % MODULUS
    assert valuation(numerator_a) == 8
    assert valuation(numerator_b) == 12
    target_a = numerator_a // P**8 % P**3
    target_b = numerator_b // P**12 % P**3
    assert (target_a, target_b) == (28274, 152128)

    source_curve = (24, 1)
    target_curve = (target_a % P, target_b % P)
    assert target_curve == (13, 26)
    assert point_count(*source_curve) == 64
    assert point_count(*target_curve) == 64
    scaling_units = [
        u for u in range(1, P)
        if (source_curve[0] * u**4 % P, source_curve[1] * u**6 % P)
        == target_curve
    ]
    assert scaling_units == [15, 44]

    print("multiplication-matrix valuations: 8, 12")
    print("full truncated [59](t)/t remainder modulo W: zero")
    print("target coefficients mod 59^3: 28274, 152128")
    print("source/target point counts: 64, 64")
    print("F_59 scaling units source -> target: 15, 44")


if __name__ == "__main__":
    main()

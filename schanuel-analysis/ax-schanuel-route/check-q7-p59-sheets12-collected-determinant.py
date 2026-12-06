#!/usr/bin/env python3
"""Collected Q=7, p=59, sheets (1,2), K=4 determinant at lambda=0.

The calculation is performed in F_59[[lambda]]/(lambda^N).  It constructs
the two division packets and every matrix entry before DVR elimination, so
equal-order terms are collected automatically.  The universal characteristic
59 Hasse relation gives 19 unavoidable factors of 59; the matrix eliminated
below is the canonically once-divided (p-saturated) matrix.  This is
deliberately not a single Cauchy--Binet summand calculation.
"""

import argparse
import time

from flint import fmpz_mod_poly_ctx


P = 59
SIZE = 48


class TruncatedRing:
    def __init__(self, precision, modulus=P, center=(0, 1)):
        self.precision = precision
        self.modulus = modulus
        self.ctx = fmpz_mod_poly_ctx(modulus)
        self.zero = self.ctx.zero()
        self.one = self.ctx.one()
        center_value = (
            center[0] % modulus * pow(center[1] % modulus, -1, modulus) % modulus
        )
        self.parameter = self.ctx([0, 1])
        self.lam = self.ctx([center_value, 1])

    def scalar(self, numerator, denominator=1):
        return self.ctx([
            (numerator % self.modulus)
            * pow(denominator % self.modulus, -1, self.modulus)
            % self.modulus
        ])

    def mul(self, left, right):
        return left.mul_low(right, self.precision)


def trim(poly, zero):
    while poly and poly[-1] == zero:
        poly.pop()
    return poly


def xp_add(a, b, ring, subtract=False):
    out = [ring.zero] * max(len(a), len(b))
    for i in range(len(out)):
        av = a[i] if i < len(a) else ring.zero
        bv = b[i] if i < len(b) else ring.zero
        out[i] = av - bv if subtract else av + bv
    return trim(out, ring.zero)


def xp_scale(a, scalar, ring):
    if scalar == ring.zero:
        return []
    return trim([ring.mul(value, scalar) for value in a], ring.zero)


def xp_mul(a, b, ring):
    if not a or not b:
        return []
    out = [ring.zero] * (len(a) + len(b) - 1)
    for i, av in enumerate(a):
        if av == ring.zero:
            continue
        for j, bv in enumerate(b):
            if bv != ring.zero:
                out[i + j] += ring.mul(av, bv)
    return trim(out, ring.zero)


def xp_pow(a, exponent, ring):
    result = [ring.one]
    base = a
    while exponent:
        if exponent & 1:
            result = xp_mul(result, base, ring)
        exponent >>= 1
        if exponent:
            base = xp_mul(base, base, ring)
    return result


def xp_derivative(a, ring):
    return trim([ring.ctx(i) * a[i] for i in range(1, len(a))], ring.zero)


def xp_divmod_monic(numerator, denominator, ring):
    assert denominator and denominator[-1] == ring.one
    remainder = numerator[:]
    quotient = [ring.zero] * max(0, len(numerator) - len(denominator) + 1)
    while len(remainder) >= len(denominator):
        shift = len(remainder) - len(denominator)
        coefficient = remainder[-1]
        quotient[shift] = coefficient
        if coefficient != ring.zero:
            for j, value in enumerate(denominator):
                remainder[shift + j] -= ring.mul(coefficient, value)
        trim(remainder, ring.zero)
    return trim(quotient, ring.zero), remainder


def pair_add(a, b, ring, subtract=False):
    return (
        xp_add(a[0], b[0], ring, subtract),
        xp_add(a[1], b[1], ring, subtract),
    )


def pair_mul(a, b, curve, ring):
    # (a0+a1*y)(b0+b1*y), with y^2=curve.
    constant = xp_add(
        xp_mul(a[0], b[0], ring),
        xp_mul(xp_mul(a[1], b[1], ring), curve, ring),
        ring,
    )
    linear = xp_add(
        xp_mul(a[0], b[1], ring), xp_mul(a[1], b[0], ring), ring
    )
    return constant, linear


def pair_pow(a, exponent, curve, ring):
    result = ([ring.one], [])
    base = a
    while exponent:
        if exponent & 1:
            result = pair_mul(result, base, curve, ring)
        exponent >>= 1
        if exponent:
            base = pair_mul(base, base, curve, ring)
    return result


def division_polynomials(ring, q=7):
    one = ring.one
    lam = ring.lam
    # y^2=x^3+A*x+B for the translated Legendre family.
    a = -(ring.scalar(1, 3) * (ring.mul(lam, lam) - lam + one))
    b = -ring.scalar(1, 27) * ring.mul(
        ring.mul(lam + one, 2 * lam - one), lam - 2 * one
    )
    curve = [b, a, ring.zero, one]
    x = [ring.zero, one]

    psi = {
        0: ([], []),
        1: ([one], []),
        2: ([], [ring.ctx(2)]),
    }
    psi[3] = (
        [-(ring.mul(a, a)), 12 * b, 6 * a, ring.zero, ring.ctx(3)],
        [],
    )
    inside = [
        -(8 * ring.mul(b, b) + ring.mul(ring.mul(a, a), a)),
        -4 * ring.mul(a, b),
        -5 * ring.mul(a, a),
        20 * b,
        5 * a,
        ring.zero,
        one,
    ]
    psi[4] = ([], xp_scale(inside, ring.ctx(4), ring))

    def get(n):
        if n in psi:
            return psi[n]
        if n % 2:
            m = (n - 1) // 2
            value = pair_add(
                pair_mul(get(m + 2), pair_pow(get(m), 3, curve, ring), curve, ring),
                pair_mul(get(m - 1), pair_pow(get(m + 1), 3, curve, ring), curve, ring),
                ring,
                subtract=True,
            )
        else:
            m = n // 2
            pm = get(m)
            bracket = pair_add(
                pair_mul(get(m + 2), pair_pow(get(m - 1), 2, curve, ring), curve, ring),
                pair_mul(get(m - 2), pair_pow(get(m + 1), 2, curve, ring), curve, ring),
                ring,
                subtract=True,
            )
            numerator = pair_mul(pm, bracket, curve, ring)
            if not numerator[0]:
                value = (xp_scale(numerator[1], ring.scalar(1, 2), ring), [])
            else:
                assert not numerator[1]
                quotient, remainder = xp_divmod_monic(numerator[0], curve, ring)
                assert not remainder
                value = ([], xp_scale(quotient, ring.scalar(1, 2), ring))
        psi[n] = value
        return value

    psi_q = get(q)
    assert not psi_q[1]
    phi = pair_add(
        pair_mul((x, []), pair_pow(psi_q, 2, curve, ring), curve, ring),
        pair_mul(get(q + 1), get(q - 1), curve, ring),
        ring,
        subtract=True,
    )
    assert not phi[1]
    return a, b, curve, psi_q[0], phi[0]


def monic_square_root(square, degree, ring):
    assert len(square) == 2 * degree + 1 and square[-1] == ring.one
    root = [ring.zero] * degree + [ring.one]
    inverse_two = ring.scalar(1, 2)
    for j in range(degree - 1, -1, -1):
        target_degree = degree + j
        known = ring.zero
        for left in range(j + 1, degree):
            right = target_degree - left
            if j < right < degree + 1:
                known += ring.mul(root[left], root[right])
        root[j] = ring.mul(square[target_degree] - known, inverse_two)
    assert xp_mul(root, root, ring) == square
    return root


def packet_polynomial(torsion, psi_q, phi, degree, ring):
    numerator = xp_add(phi, xp_scale(xp_mul(psi_q, psi_q, ring), torsion, ring), ring,
                       subtract=True)
    divisor = [-torsion, ring.one]
    square, remainder = xp_divmod_monic(numerator, divisor, ring)
    assert not remainder
    return monic_square_root(square, degree, ring)


def build_raw_matrix(
    precision, modulus_value, center=(0, 1), q=7, sheets=(1, 2), weight=4
):
    ring = TruncatedRing(precision, modulus_value, center)
    a, b, _, psi_q, phi = division_polynomials(ring, q)
    lam = ring.lam
    torsions = (
        -ring.scalar(1, 3) * (ring.one + lam),
        ring.scalar(1, 3) * (2 * ring.one - lam),
        ring.scalar(1, 3) * (2 * lam - ring.one),
    )
    packet_degree = (q * q - 1) // 2
    packet1 = packet_polynomial(
        torsions[sheets[0]], psi_q, phi, packet_degree, ring
    )
    packet2 = packet_polynomial(
        torsions[sheets[1]], psi_q, phi, packet_degree, ring
    )
    modulus = xp_mul(packet1, packet2, ring)
    size = q * q - 1
    assert len(modulus) == size + 1 and modulus[-1] == ring.one

    g2 = -4 * a
    g3 = -4 * b
    cubic = [-g3, -g2, ring.zero, ring.ctx(4)]
    quadratic = [-ring.scalar(1, 2) * g2, ring.zero, ring.ctx(6)]
    wanted = {weight // 2 - 1 + 3 * row: row for row in range(size)}
    matrix = [None] * size
    value = [ring.zero, ring.one]
    for index in range(max(wanted) + 1):
        if index in wanted:
            _, remainder = xp_divmod_monic(value, modulus, ring)
            remainder += [ring.zero] * (size - len(remainder))
            matrix[wanted[index]] = remainder
        if index != max(wanted):
            first = xp_derivative(value, ring)
            second = xp_derivative(first, ring)
            value = xp_add(
                xp_mul(cubic, second, ring), xp_mul(quadratic, first, ring), ring
            )
    # Hasse invariant: coefficient of x^(p-1) in curve^((p-1)/2).
    curve = [b, a, ring.zero, ring.one]
    hasse = xp_pow(curve, (P - 1) // 2, ring)[P - 1]
    return matrix, ring, packet1, packet2, hasse


def divide_series_by_p(series, source_ring, target_ring):
    coefficients = []
    for degree in range(source_ring.precision):
        value = int(series[degree]) if degree < len(series) else 0
        assert value % P == 0
        coefficients.append((value // P) % target_ring.modulus)
    return target_ring.ctx(coefficients)


def build_matrix(
    precision, center=(0, 1), q=7, sheets=(1, 2), weight=4,
    target_power=1,
):
    target_modulus = P**target_power
    raw, lifted_ring, packet1, packet2, hasse = build_raw_matrix(
        precision, P * target_modulus, center, q, sheets, weight
    )
    ring = TruncatedRing(precision, target_modulus, center)
    if center == (-1, 2):
        assert int(hasse[0]) % P == P - 4
    elif center == (0, 1):
        fixed_parameter = -pow(2, -1, P * P)
        assert int(hasse(fixed_parameter)) % P == P - 4
    multiplier = lifted_ring.mul(lifted_ring.mul(hasse, hasse), hasse)
    matrix = []
    size = q * q - 1
    period = (P - 1) // 2
    for row in range(min(period, size)):
        matrix.append([
            ring.ctx([
                int(entry[i]) % target_modulus for i in range(len(entry))
            ])
            for entry in raw[row]
        ])
    for residue in range(max(0, size - period)):
        if residue >= period:
            raise NotImplementedError("multi-page Hasse saturation is not implemented")
        matrix.append([
            divide_series_by_p(
                raw[period + residue][column]
                - lifted_ring.mul(multiplier, raw[residue][column]),
                lifted_ring,
                ring,
            )
            for column in range(size)
        ])
    packet1_mod_p = [
        ring.ctx([
            int(coefficient[i]) % target_modulus
            for i in range(len(coefficient))
        ])
        for coefficient in packet1
    ]
    packet2_mod_p = [
        ring.ctx([
            int(coefficient[i]) % target_modulus
            for i in range(len(coefficient))
        ])
        for coefficient in packet2
    ]
    return matrix, ring, packet1_mod_p, packet2_mod_p, hasse


def valuation(series, precision):
    for degree in range(min(len(series), precision)):
        if int(series[degree]) % P:
            return degree
    return precision


def determinant_dvr(matrix, ring):
    precision = ring.precision
    size = len(matrix)
    pivots = []
    unit = 1
    sign = 1
    for k in range(size):
        pivot_value, pivot_row, pivot_column = min(
            (valuation(matrix[i][j], precision), i, j)
            for i in range(k, size) for j in range(k, size)
        )
        if pivot_value == precision:
            raise RuntimeError(f"precision {precision} exhausted after {k} pivots")
        if pivot_row != k:
            matrix[k], matrix[pivot_row] = matrix[pivot_row], matrix[k]
            sign = -sign
        if pivot_column != k:
            for row in matrix:
                row[k], row[pivot_column] = row[pivot_column], row[k]
            sign = -sign
        pivot = matrix[k][k]
        unit = unit * int(pivot[pivot_value]) % P
        inverse = pivot.right_shift(pivot_value).inverse_series_trunc(
            precision - pivot_value
        )
        for i in range(k + 1, size):
            entry = matrix[i][k]
            if entry == ring.zero:
                continue
            assert valuation(entry, precision) >= pivot_value
            quotient = entry.right_shift(pivot_value).mul_low(
                inverse, precision - pivot_value
            )
            for j in range(k, size):
                matrix[i][j] = matrix[i][j].sub_trunc(
                    quotient.mul_low(matrix[k][j], precision), precision
                )
        pivots.append(pivot_value)
    return sum(pivots), pivots, unit if sign > 0 else (-unit) % P


def run(precision, center=(0, 1), q=7, sheets=(1, 2), weight=4):
    started = time.time()
    matrix, ring, packet1, packet2, hasse = build_matrix(
        precision, center, q, sheets, weight
    )
    built = time.time()
    determinant = determinant_dvr(matrix, ring)
    expected = {
        (0, 1): (24, [0] * 47 + [24], 40),
        (-1, 2): (1, [0] * 47 + [1], 11),
    }
    if (q, sheets, weight) == (7, (1, 2), 4) and center in expected:
        assert determinant == expected[center]
    return determinant, {
        "packet1_lambda0": [int(c[0]) if len(c) else 0 for c in packet1],
        "packet2_lambda0": [int(c[0]) if len(c) else 0 for c in packet2],
        "hasse_lambda0_mod_p2": int(hasse[0]),
        "build_seconds": built - started,
        "total_seconds": time.time() - started,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--precision", type=int, default=64)
    parser.add_argument(
        "--center", choices=("cusp", "fixed"), default="cusp",
        help="cusp: parameter lambda; fixed: parameter u=lambda+1/2",
    )
    args = parser.parse_args()
    if args.center == "cusp" and args.precision <= 24:
        raise SystemExit("precision must exceed the certified lambda-valuation 24")
    center = (0, 1) if args.center == "cusp" else (-1, 2)
    (value, pivots, unit), metadata = run(args.precision, center)
    variable = "lambda" if args.center == "cusp" else "u"
    print(f"precision={args.precision}")
    print(f"center={args.center}, variable={variable}")
    print(f"v_{variable}(det saturated by 59^19)={value}")
    print(f"pivot valuations={pivots}")
    print(f"leading saturated {variable}-unit mod 59={unit}")
    if args.center == "cusp":
        print(f"v_t(det saturated by 59^19)={7 * value} "
              "under lambda=16*t^7+O(t^14)")
        print(f"leading t-unit mod 59={unit * pow(16, value, P) % P}")
    print("raw determinant = 59^19 * saturated determinant")
    print(f"packet1({variable}=0)={metadata['packet1_lambda0']}")
    print(f"packet2({variable}=0)={metadata['packet2_lambda0']}")
    print(f"Hasse({variable}=0) mod 59^2={metadata['hasse_lambda0_mod_p2']}")
    print(f"build seconds={metadata['build_seconds']:.2f}")
    print(f"total seconds={metadata['total_seconds']:.2f}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Numerically compare the high pivot matrix with its Gosper endpoint channels."""

import argparse
import math
import itertools
import random

import mpmath as mp


def poly_mul(a, b):
    out = [mp.mpf("0")] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def poly_shift(a):
    """Coefficients of A(r+1)."""
    out = [mp.mpf("0")] * len(a)
    for k, x in enumerate(a):
        for j in range(k + 1):
            out[j] += x * math.comb(k, j)
    return out


def gosper_certificate(w, s):
    """Return A, lambda with W=-(r+s+1)A(r+1)-A(r)+lambda."""
    rem = list(w)
    a = [mp.mpf("0")] * max(1, len(w) - 1)
    for degree in range(len(rem) - 1, 0, -1):
        coeff = rem[degree]
        if not coeff:
            continue
        addition = [mp.mpf("0")] * degree
        addition[degree - 1] = -coeff
        a[degree - 1] -= coeff
        shifted = poly_shift(addition)
        image = [-x for x in shifted]
        image.append(mp.mpf("0"))
        for k, x in enumerate(shifted):
            image[k + 1] -= x
            image[k] -= s * x
        for k, x in enumerate(addition):
            image[k] -= x
        for k, x in enumerate(image):
            rem[k] -= x
    assert max(abs(x) for x in rem[1:]) < mp.mpf("1e-60") * max(1, max(abs(x) for x in w))
    return a, rem[0]


def rising_linear(offset, count):
    out = [mp.mpf(1)]
    for k in range(count):
        out = poly_mul(out, [offset + k, 1])
    return out


def phi_shift(h, offset):
    out = [mp.mpf(0)]
    for ell in range(h + 1):
        term = [mp.mpf(math.comb(h, ell))]
        term = poly_mul(term, rising_linear(offset + 1, ell))
        if len(out) < len(term):
            out += [mp.mpf(0)] * (len(term) - len(out))
        for k, x in enumerate(term):
            out[k] += x
    return out


def evaluate(poly, x):
    value = mp.mpf(0)
    for coefficient in reversed(poly):
        value = value * x + coefficient
    return value


def audit(n_scale):
    mp.mp.dps = 160
    h, s, length, g = 2 * n_scale, 7 * n_scale, 59 * n_scale, 4 * n_scale
    anchor, beta = 59 * n_scale, 59 * n_scale + 1
    endpoint = mp.matrix(g, g)
    other = mp.matrix(g, g)
    full = mp.matrix(g, g)
    residual = mp.fsum([(-1) ** r * mp.factorial(r + s) for r in range(1, length + 1)])
    rho = mp.fsum([(-1) ** r * mp.factorial(r + s) / (r + anchor) for r in range(1, length + 1)])
    for row, d in enumerate(range(-1, g - 1)):
        for j in range(g):
            p = [mp.mpf(0)] * j + [mp.mpf(1)]
            exceptional = mp.mpf(0)
            if d >= 0:
                w = poly_mul(p, rising_linear(beta, d))
                w = poly_mul(w, phi_shift(h, anchor + d))
            else:
                numerator = poly_mul(p, phi_shift(h, anchor - 1))
                exceptional = (-anchor) ** j
                # Synthetic division by r+anchor after removing the remainder.
                quotient = [mp.mpf(0)] * (len(numerator) - 1)
                carry = numerator[-1]
                quotient[-1] = carry
                for k in range(len(numerator) - 2, 0, -1):
                    carry = numerator[k] - anchor * carry
                    quotient[k - 1] = carry
                w = quotient
            certificate, scalar = gosper_certificate(w, s)
            lead = (-1) ** (length + 1) * mp.factorial(length + s + 1) * evaluate(certificate, length + 1)
            rest = mp.factorial(s + 1) * evaluate(certificate, 1) + residual * scalar
            if d == -1:
                rest += rho * exceptional
            endpoint[row, j] = lead
            other[row, j] = rest
            full[row, j] = lead + rest
    normalized_error = mp.norm(endpoint ** -1 * other, p=mp.inf)
    print({
        "scale": n_scale,
        "det_endpoint_sign": mp.sign(mp.det(endpoint)),
        "det_full_sign": mp.sign(mp.det(full)),
        "relative_channel_norm": mp.nstr(normalized_error, 20),
        "det_ratio": mp.nstr(mp.det(full) / mp.det(endpoint), 20),
    })

    # Test whether the row-function minors absorb the checkerboard signs in
    # Cauchy--Binet.  If true this would turn the determinant into a positive
    # sum; mixed values rigorously rule out that shortcut.
    row_polynomials = {}
    for d in range(-1, g - 1):
        if d == -1:
            row_polynomials[d] = phi_shift(h, anchor - 1)
        else:
            row_polynomials[d] = poly_mul(
                rising_linear(beta, d), phi_shift(h, anchor + d))

    def row_function(d, rr):
        x = mp.mpf(rr + anchor)
        if d == -1:
            return evaluate(row_polynomials[d], rr) / (rr + anchor)
        return evaluate(row_polynomials[d], rr)

    subsets = list(itertools.combinations(range(1, min(length, g + 7) + 1), g))
    rng = random.Random(1929 + n_scale)
    for _ in range(100):
        subsets.append(tuple(sorted(rng.sample(range(1, length + 1), g))))
    row_values = {(d, rr): row_function(d, rr)
                  for d in range(-1, g - 1)
                  for rr in range(1, length + 1)}
    signatures = set()
    raw_signatures = set()
    for subset in subsets:
        minor = mp.matrix([[row_values[d, rr] for rr in subset]
                           for d in range(-1, g - 1)])
        minor_sign = int(mp.sign(mp.det(minor)))
        raw_signatures.add(minor_sign)
        signatures.add(minor_sign * (-1) ** sum(subset))
    print({
        "scale": n_scale,
        "row_minor_signs": sorted(raw_signatures),
        "checkerboard_minor_signs": sorted(signatures),
    })


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-scale", type=int, default=2)
    args = parser.parse_args()
    for scale in range(1, args.max_scale + 1):
        audit(scale)

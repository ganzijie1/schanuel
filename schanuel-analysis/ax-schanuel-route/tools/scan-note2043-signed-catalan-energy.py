#!/usr/bin/env python3
"""Exact primitive reconnaissance for proportional signed Catalan packets.

This deliberately goes beyond Note 2002 in three directions: L-n is
proportional to n, beta parameters may grow with n, and the D channel may
carry a row/feature dependent integral phase mask.  It is a finite search,
not an asymptotic proof.
"""

import argparse
import importlib.util
from fractions import Fraction
from functools import lru_cache
from math import factorial, gcd, lcm
from pathlib import Path

import mpmath as mp
from flint import fmpq_poly, fmpz_mat


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "catalan", HERE / "explore-cauchy-lift-catalan-rows.py")
CAT = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(CAT)


def derangements(limit):
    ans = [0] * (limit + 1)
    ans[0] = 1
    if limit:
        ans[1] = 0
    for j in range(2, limit + 1):
        ans[j] = (j - 1) * (ans[j - 1] + ans[j - 2])
    return ans


@lru_cache(maxsize=None)
def beta(m, k, b, q):
    return Fraction(factorial(m + b + k) * factorial(q),
                    factorial(m + b + k + q + 1))


@lru_cache(maxsize=None)
def blocks(n, g, h, cap_c, length):
    prows, drows = CAT.catalan_rows(n, g, h, cap_c)
    top = max([p.degree() for p in prows] +
              [d.degree() for d in drows if not d.is_zero]) + length - 1
    facts, ders = [factorial(j) for j in range(top + 1)], derangements(top)
    out = [[[0] * length for _ in range(n)] for _ in range(4)]
    for r in range(n):
        for m in range(length):
            for channel, poly in enumerate((prows[r], drows[r])):
                if poly.is_zero:
                    continue
                aa = bb = 0
                for (degree,), coefficient in poly.terms():
                    j = degree + m
                    signed = int(coefficient) * (-1) ** j
                    aa += signed * ders[j]
                    bb += signed * facts[j]
                out[2 * channel][r][m] = aa
                out[2 * channel + 1][r][m] = bb
    return tuple(out)


def primitive(c0, c1):
    n = len(c0)
    vals = [int(fmpz_mat([[c0[i][j] + x * c1[i][j]
                           for j in range(n)] for i in range(n)]).det())
            for x in range(n + 1)]
    diffs, layer = [], vals
    while layer:
        diffs.append(layer[0])
        layer = [layer[j + 1] - layer[j] for j in range(len(layer) - 1)]
    x, choose, poly = fmpq_poly([0, 1]), fmpq_poly([1]), fmpq_poly([])
    for j, value in enumerate(diffs):
        if j:
            choose = choose * (x - (j - 1)) / j
        poly += value * choose
    ints = [int(c.p) for c in poly.coeffs()]
    assert all(c.q == 1 for c in poly.coeffs())
    content = 0
    for value in ints:
        content = gcd(content, abs(value))
    if not content:
        return (), 0
    out = tuple(value // content for value in ints)
    while out and out[-1] == 0:
        out = out[:-1]
    if out and out[-1] < 0:
        out = tuple(-value for value in out)
    return out, content


@lru_cache(maxsize=1)
def e_plus_pi_interval():
    """Rigorous rational enclosure using Taylor and Machin series."""
    e_lo = sum(Fraction(1, factorial(j)) for j in range(41))
    e_hi = e_lo + Fraction(1, factorial(40) * 40)

    def atan_pair(q, terms=20):
        values = []
        for count in (terms, terms + 1):
            values.append(sum(Fraction((-1) ** j, (2 * j + 1) * q ** (2 * j + 1))
                              for j in range(count)))
        return values[0], values[1]  # even count is lower; odd is upper

    a5_lo, a5_hi = atan_pair(5)
    a239_lo, a239_hi = atan_pair(239)
    pi_lo = 16 * a5_lo - 4 * a239_hi
    pi_hi = 16 * a5_hi - 4 * a239_lo
    assert pi_lo < pi_hi
    return e_lo + pi_lo, e_hi + pi_hi


def interval_mul(left, right):
    products = tuple(a * b for a in left for b in right)
    return min(products), max(products)


def polynomial_interval(coefficients):
    point = e_plus_pi_interval()
    ans = (Fraction(0), Fraction(0))
    for coefficient in reversed(coefficients):
        lo, hi = interval_mul(ans, point)
        ans = lo + coefficient, hi + coefficient
    return ans


def certified_abs_gt_one(coefficients):
    lo, hi = polynomial_interval(coefficients)
    return lo > 1 or hi < -1


def phase_mask(name, n, g, length):
    if not isinstance(name, str):
        assert len(name) == n and all(len(row) == length for row in name)
        return tuple(tuple(int(value) for value in row) for row in name)

    def row(r):
        d = abs(r - g)
        if name in ("row-alt", "checker"):
            return (-1) ** d
        if name == "row-ramp":
            return max(1, d)
        if name == "row-mod4":
            return (1, 1, -1, -1)[d % 4]
        return 1

    def feature(m):
        if name in ("feature-alt", "checker"):
            return (-1) ** m
        if name == "feature-step":
            return 1 if 2 * m < length else -1
        if name == "feature-ramp":
            return 2 * m - length + 1
        if name == "feature-mod4":
            return (1, 0, -1, 0)[m % 4]
        return 1

    return tuple(tuple(row(r) * feature(m) for m in range(length))
                 for r in range(n))


def packet(n, g, h, cap_c, length, left, right, phase):
    pa, pb, da, db = blocks(n, g, h, cap_c, length)
    mask = phase_mask(phase, n, g, length)
    c0, c1 = [[0] * n for _ in range(n)], [[0] * n for _ in range(n)]
    denominator_product = 1
    for k in range(n):
        lv = [beta(m, k, *left) for m in range(length)]
        rv = [beta(m, k, *right) for m in range(length)]
        delta = 1
        for value in lv + rv:
            delta = lcm(delta, value.denominator)
        denominator_product *= delta
        for r in range(n):
            for m in range(length):
                li = lv[m].numerator * (delta // lv[m].denominator)
                ri = rv[m].numerator * (delta // rv[m].denominator)
                signed_ri = mask[r][m] * ri
                c1[r][k] += pa[r][m] * li + da[r][m] * signed_ri
                c0[r][k] -= pb[r][m] * li + db[r][m] * signed_ri
    coeffs, content = primitive(c0, c1)
    if len(coeffs) < 2 or sum(value != 0 for value in coeffs) < 2:
        return None
    value = mp.polyval(tuple(reversed(coeffs)), mp.e + mp.pi)
    return {
        "parameters": (n, g, h, cap_c, length, left, right,
                       phase if isinstance(phase, str) else "explicit-mask"),
        "degree": len(coeffs) - 1,
        "energy": float(mp.log(abs(value)) / (n * n)),
        "content": content,
        "denominator_product": denominator_product,
        "coefficients": coeffs,
        "certified_abs_gt_one": certified_abs_gt_one(coeffs),
    }


def scaled_weights(n):
    a, b = max(1, n // 3), max(1, 2 * n // 3)
    return ((0, 0), (0, a), (a, 0), (a, a), (a, b), (b, a), (n, a),
            (a, n), (n, n))


def scan(min_n, max_n, keep):
    phases = ("global", "row-alt", "row-ramp", "row-mod4",
              "feature-alt", "feature-step", "feature-ramp",
              "feature-mod4", "checker")
    best, zeros, uncertified, tested = [], 0, 0, 0
    for n in range(min_n, max_n + 1):
        g = (n - 1) // 2
        distance = max(g, n - 1 - g)
        weights = scaled_weights(n)
        for length in sorted({n + 1, 2 * n, 3 * n}):
            for h in (0, 1):
                for cap_c in sorted({distance + 1, length + g}):
                    for left in weights:
                        for right in weights:
                            if left == right:
                                continue
                            for phase in phases:
                                tested += 1
                                result = packet(n, g, h, cap_c, length,
                                                left, right, phase)
                                if result is None:
                                    zeros += 1
                                    continue
                                if not result["certified_abs_gt_one"]:
                                    uncertified += 1
                                best.append(result)
                                best.sort(key=lambda item: item["energy"])
                                del best[keep:]
        print({"finished_n": n, "tested": tested, "degenerate": zeros,
               "not_certified_positive": uncertified,
               "best": best[:3]}, flush=True)
    return best, tested, zeros, uncertified


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--min-n", type=int, default=3)
    parser.add_argument("--max-n", type=int, default=7)
    parser.add_argument("--keep", type=int, default=20)
    parser.add_argument("--precision", type=int, default=100)
    args = parser.parse_args()
    mp.mp.dps = args.precision
    best, tested, zeros, uncertified = scan(args.min_n, args.max_n, args.keep)
    print({"tested": tested, "degenerate": zeros,
           "not_certified_positive": uncertified})
    for item in best:
        print(item)


if __name__ == "__main__":
    main()

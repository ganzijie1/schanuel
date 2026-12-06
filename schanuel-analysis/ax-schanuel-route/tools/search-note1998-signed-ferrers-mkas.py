#!/usr/bin/env python3
"""Exact primitive search for signed/nonconsecutive two-channel MKAS packets."""

import argparse
import importlib.util
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, product
from math import factorial, gcd, lcm, log
from pathlib import Path

import mpmath as mp
from flint import fmpq_poly, fmpz_mat


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "cauchy1895", HERE / "explore-cauchy-lift-catalan-rows.py"
)
CAUCHY = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(CAUCHY)


def derangements(limit):
    out = [0] * (limit + 1)
    out[0] = 1
    if limit:
        out[1] = 0
    for n in range(2, limit + 1):
        out[n] = (n - 1) * (out[n - 1] + out[n - 2])
    return out


def endpoints(poly, m, facts, ders):
    aa = bb = 0
    for (degree,), coefficient in poly.terms():
        j = degree + m
        c = int(coefficient) * (-1) ** j
        aa += c * ders[j]
        bb += c * facts[j]
    return aa, bb


@lru_cache(maxsize=None)
def beta(m, k, b, q):
    return Fraction(
        factorial(m + b + k) * factorial(q),
        factorial(m + b + k + q + 1),
    )


def primitive_determinant(c0, c1):
    n = len(c0)
    values = [
        int(fmpz_mat([[c0[i][j] + x * c1[i][j] for j in range(n)]
                      for i in range(n)]).det())
        for x in range(n + 1)
    ]
    differences, layer = [], values
    while layer:
        differences.append(layer[0])
        layer = [layer[i + 1] - layer[i] for i in range(len(layer) - 1)]
    x = fmpq_poly([0, 1])
    choose = fmpq_poly([1])
    polynomial = fmpq_poly([])
    for k, value in enumerate(differences):
        if k:
            choose = choose * (x - (k - 1)) / k
        polynomial += value * choose
    coefficients = polynomial.coeffs()
    assert all(c.q == 1 for c in coefficients)
    integers = [int(c.p) for c in coefficients]
    content = 0
    for c in integers:
        content = gcd(content, abs(c))
    if not content:
        return (), 0
    primitive = tuple(c // content for c in integers)
    while primitive and primitive[-1] == 0:
        primitive = primitive[:-1]
    if primitive[-1] < 0:
        primitive = tuple(-c for c in primitive)
    return primitive, content


def evaluate(coefficients, value):
    answer = mp.mpf(0)
    for coefficient in reversed(coefficients):
        answer = answer * value + coefficient
    return answer


@lru_cache(maxsize=None)
def endpoint_blocks(n, g, h, c_parameter, nodes):
    p_rows, d_rows = CAUCHY.catalan_rows(n, g, h, c_parameter)
    max_degree = max([p.degree() for p in p_rows] +
                     [d.degree() for d in d_rows if not d.is_zero])
    limit = max_degree + max(nodes)
    facts = [factorial(i) for i in range(limit + 1)]
    ders = derangements(limit)
    pa = [[0] * len(nodes) for _ in range(n)]
    pb = [[0] * len(nodes) for _ in range(n)]
    da = [[0] * len(nodes) for _ in range(n)]
    db = [[0] * len(nodes) for _ in range(n)]
    for r in range(n):
        for j, m in enumerate(nodes):
            pa[r][j], pb[r][j] = endpoints(p_rows[r], m, facts, ders)
            if not d_rows[r].is_zero:
                da[r][j], db[r][j] = endpoints(d_rows[r], m, facts, ders)

    return pa, pb, da, db


def packet(n, g, h, c_parameter, nodes, left_weight, right_weight, sign):
    nodes = tuple(nodes)
    pa, pb, da, db = endpoint_blocks(n, g, h, c_parameter, nodes)
    b1, q1 = left_weight
    b2, q2 = right_weight
    c0 = [[0] * n for _ in range(n)]
    c1 = [[0] * n for _ in range(n)]
    denominator_bits = 0
    denominator_product = 1
    for k in range(n):
        left = [beta(m, k, b1, q1) for m in nodes]
        right = [beta(m, k, b2, q2) for m in nodes]
        delta = 1
        for value in left + right:
            delta = lcm(delta, value.denominator)
        denominator_bits += delta.bit_length()
        denominator_product *= delta
        for r in range(n):
            for j in range(len(nodes)):
                lv = left[j].numerator * (delta // left[j].denominator)
                rv = right[j].numerator * (delta // right[j].denominator)
                c1[r][k] += pa[r][j] * lv + sign * da[r][j] * rv
                c0[r][k] -= pb[r][j] * lv + sign * db[r][j] * rv
    primitive, content = primitive_determinant(c0, c1)
    if not primitive:
        return None
    nonzero_terms = sum(c != 0 for c in primitive)
    value = evaluate(primitive, mp.e + mp.pi)
    if not value:
        energy = mp.ninf
    else:
        energy = mp.log(abs(value)) / (n * n)
    return {
        "n": n, "g": g, "h": h, "C": c_parameter,
        "nodes": tuple(nodes), "left": left_weight, "right": right_weight,
        "sign": sign, "degree": len(primitive) - 1,
        "terms": nonzero_terms, "energy": float(energy),
        "content_bits": content.bit_length(),
        "content": content,
        "denominator_bits": denominator_bits,
        "denominator_product": denominator_product,
        "coefficients": primitive,
    }


def search(min_n, max_n, keep, max_extra):
    best = []
    weights = list(product(range(3), range(3)))
    for n in range(min_n, max_n + 1):
        node_sets = [
            nodes
            for size in range(n, n + max_extra + 1)
            for nodes in combinations(range(n + max_extra), size)
        ]
        for g in range(n):
            max_distance = max(g, n - 1 - g)
            for h in range(3):
                # The smallest polynomial support and two modest shifts.
                for c_parameter in range(max_distance + 1, max_distance + 4):
                    for nodes in node_sets:
                        for left in weights:
                            for right in weights:
                                if left == right:
                                    continue
                                for sign in (-1, 1):
                                    result = packet(
                                        n, g, h, c_parameter, nodes,
                                        left, right, sign,
                                    )
                                    if result is None or result["terms"] < 2:
                                        continue
                                    best.append(result)
                                    best.sort(key=lambda item: item["energy"])
                                    del best[keep:]
        print("finished n=", n, "best=", best[:3], flush=True)
    return best


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--min-n", type=int, default=3)
    parser.add_argument("--max-n", type=int, default=5)
    parser.add_argument("--keep", type=int, default=20)
    parser.add_argument("--max-extra", type=int, default=2)
    parser.add_argument("--precision", type=int, default=100)
    args = parser.parse_args()
    mp.mp.dps = args.precision
    for result in search(args.min_n, args.max_n, args.keep, args.max_extra):
        print(result)


if __name__ == "__main__":
    main()

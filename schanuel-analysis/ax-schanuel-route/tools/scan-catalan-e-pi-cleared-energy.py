#!/usr/bin/env python3
"""Numerical real-place audit of the Catalan-ratio e+pi split packet."""

import argparse
import importlib.util
from fractions import Fraction
from math import factorial, gcd, lcm
from pathlib import Path

import mpmath as mp


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "cauchy1895", HERE / "explore-cauchy-lift-catalan-rows.py"
)
CAUCHY = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(CAUCHY)


def derangements(limit):
    values = [0] * (limit + 1)
    values[0] = 1
    if limit:
        values[1] = 0
    for n in range(2, limit + 1):
        values[n] = (n - 1) * (values[n - 1] + values[n - 2])
    return values


def endpoint_fast(poly, m, at_one, facts, ders):
    total = 0
    for (degree,), coefficient in poly.terms():
        n = degree + m
        moment = ders[n] if at_one else facts[n]
        total += int(coefficient) * (-1) ** n * moment
    return total


def beta_fraction(m, k, b, q):
    return Fraction(factorial(m + b + k) * factorial(q),
                    factorial(m + b + k + q + 1))


def exact_polynomial_content(c0, c1, degree_bound):
    from flint import fmpq_poly, fmpz_mat

    values = []
    for point in range(degree_bound + 1):
        values.append(int(fmpz_mat([
            [c0[r][k] + point*c1[r][k] for k in range(len(c0))]
            for r in range(len(c0))
        ]).det()))
    leading_differences = []
    layer = values
    while layer:
        leading_differences.append(layer[0])
        layer = [layer[j+1]-layer[j] for j in range(len(layer)-1)]
    x = fmpq_poly([0, 1])
    choose_poly = fmpq_poly([1])
    polynomial = fmpq_poly([])
    for k, coefficient in enumerate(leading_differences):
        if k:
            choose_poly = choose_poly*(x-(k-1))/k
        polynomial += coefficient*choose_poly
    coefficients = polynomial.coeffs()
    assert all(value.q == 1 for value in coefficients)
    content = 0
    for value in coefficients:
        content = gcd(content, abs(int(value.p)))
    return polynomial.degree(), content


def audit(scale, exact_content=False):
    n, b, q, g, h = 48*scale, 7*scale, 4*scale, 4*scale, 2*scale
    length = n + b + q
    c_parameter = length + g
    p_rows, d_rows = CAUCHY.catalan_rows(n, g, h, c_parameter)
    max_degree = max(max(p.degree() for p in p_rows),
                     max(d.degree() for d in d_rows if not d.is_zero))
    facts = [factorial(j) for j in range(max_degree + length + 1)]
    ders = derangements(max_degree + length)

    pa = [[endpoint_fast(p_rows[r], m, True, facts, ders)
           for m in range(length)] for r in range(n)]
    db = [[endpoint_fast(d_rows[r], m, False, facts, ders)
           for m in range(length)] for r in range(n)]

    deltas = []
    vcols, wcols = [], []
    for k in range(n):
        vf = [beta_fraction(m, k, b, q) for m in range(length)]
        wf = [beta_fraction(m, k, b + 1, q) for m in range(length)]
        delta = 1
        for value in vf + wf:
            delta = lcm(delta, value.denominator)
        deltas.append(delta)
        vcols.append(vf)
        wcols.append(wf)

    s_value = mp.e + mp.pi
    matrix = mp.matrix(n)
    c0 = [[0 for _ in range(n)] for _ in range(n)]
    c1 = [[0 for _ in range(n)] for _ in range(n)]
    for r in range(n):
        for k in range(n):
            delta = deltas[k]
            for m in range(length):
                vf = vcols[k][m]
                wf = wcols[k][m]
                vscaled = vf.numerator * (delta // vf.denominator)
                wscaled = wf.numerator * (delta // wf.denominator)
                c1[r][k] += pa[r][m] * vscaled
                c0[r][k] -= db[r][m] * wscaled
            matrix[r, k] = c0[r][k] + s_value*c1[r][k]

    determinant = mp.det(matrix)
    logabs = mp.log(abs(determinant))
    log_delta = mp.fsum(mp.log(delta) for delta in deltas)
    result = {
        "scale": scale,
        "parameters": (n, b, q, g, h, length, c_parameter),
        "degree_upper_bound": n,
        "log_abs_column_cleared_det": mp.nstr(logabs, 30),
        "cleared_energy_per_n2": mp.nstr(logabs/(n*n), 30),
        "raw_energy_per_n2": mp.nstr((logabs-log_delta)/(n*n), 30),
        "column_denominator_cost_per_n2": mp.nstr(log_delta/(n*n), 30),
        "min_column_delta_bits": min(d.bit_length() for d in deltas),
        "max_column_delta_bits": max(d.bit_length() for d in deltas),
    }
    if exact_content:
        pairs = min(g, n-1-g)
        degree_bound = n-pairs
        degree, content = exact_polynomial_content(c0, c1, degree_bound)
        result.update({
            "exact_polynomial_degree": degree,
            "content_bits": content.bit_length(),
            "primitive_energy_per_n2": mp.nstr(
                (logabs-mp.log(content))/(n*n), 30),
        })
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--min-scale", type=int, default=1)
    parser.add_argument("--max-scale", type=int, default=1)
    parser.add_argument("--precision", type=int, default=300)
    parser.add_argument("--exact-content", action="store_true")
    args = parser.parse_args()
    mp.mp.dps = args.precision
    for scale in range(args.min_scale, args.max_scale + 1):
        print(audit(scale, exact_content=args.exact_content))


if __name__ == "__main__":
    main()

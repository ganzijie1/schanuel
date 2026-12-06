#!/usr/bin/env python3
"""Exact terminal and modular subterminal toric base-locus search.

The terminal spaces use the all-degree explicit Mahler spanning vectors from
the even/odd checkers.  Since every packet is homogeneous in x,y, saturation
by xy is tested exactly on x=1.  Subterminal screens reconstruct the complete
kernel modulo declared primes; they are counterexample searches, not Q proofs.
"""

from __future__ import annotations

import argparse
import importlib.util
from fractions import Fraction
from math import comb
from pathlib import Path

import sympy as sp
from flint import nmod_mat


HERE = Path(__file__).resolve().parent


def load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


EVEN = load("even_terminal_transfer", "check-even-terminal-transfer.py")
ODD = load("odd_terminal_directions", "check-odd-terminal-two-directions.py")
A, R = sp.symbols("a r")


def apply_delta(polynomial, which, modulus=None):
    """Sparse action on (a-degree,x-degree,y-degree) coefficient dictionaries."""
    answer = {}
    for (i, j, k), value in polynomial.items():
        eigenvalue = j if which == 1 else k
        if eigenvalue:
            key = (i, j, k)
            answer[key] = answer.get(key, 0) + eigenvalue * value
        if i:
            key = (i - 1, j, k)
            sign = -1 if which == 1 else 1
            answer[key] = answer.get(key, 0) + sign * i * value
    if modulus:
        return {key: value % modulus for key, value in answer.items() if value % modulus}
    return {key: value for key, value in answer.items() if value}


def packet_chart(vectors, columns, order, modulus=None):
    generators = []
    for vector in vectors:
        polynomial = {
            (i, s - k, k): int(value) % modulus if modulus else int(value)
            for value, (s, k, i) in zip(vector, columns)
            if value
        }
        d1_chain = [polynomial]
        for _ in range(order):
            d1_chain.append(apply_delta(d1_chain[-1], 1, modulus))
        for u in range(order + 1):
            value = d1_chain[u]
            for _ in range(order - u):
                value = apply_delta(value, 2, modulus)
            expression = sum(
                coefficient * A**i * R**k
                for (i, _j, k), coefficient in value.items()
            )
            if expression != 0:
                generators.append(expression)
    return generators


def unit_groebner(generators, modulus=None):
    kwargs = {"modulus": modulus} if modulus else {}
    basis = sp.groebner(generators, A, R, order="grevlex", method="f5b", **kwargs)
    return (
        len(basis.polys) == 1 and basis.polys[0].as_expr() == 1,
        [polynomial.as_expr() for polynomial in basis.polys],
    )


def terminal_vectors(degree):
    columns = EVEN.columns(degree)
    if degree % 2 == 0:
        vectors = [EVEN.explicit_transfer_vector(degree, columns)]
    else:
        vectors = list(ODD.explicit_directions(degree, columns))
    return columns, vectors


def exact_terminal(degree):
    order = ((degree + 2) ** 2) // 4
    columns, vectors = terminal_vectors(degree)
    generators = packet_chart(vectors, columns, order)
    unit, basis = unit_groebner(generators)
    assert unit, (degree, basis)
    d = degree // 2
    lowest_block = max(1, d - 1)
    return {
        "D": degree,
        "T": order,
        "terminal_dimension": len(vectors),
        "lowest_boundary_power": lowest_block,
        "chart_x=1_groebner": basis,
        "toric_saturation": "unit",
    }


def source_abc(degree):
    return [
        (i, j, total - i - j)
        for total in range(degree + 1)
        for i in range(total + 1)
        for j in range(total - i + 1)
    ]


def log_powers_mod(degree, cutoff, prime):
    logarithm = [0] * cutoff
    for q in range(1, cutoff):
        logarithm[q] = (-1 if q % 2 == 0 else 1) * pow(q, -1, prime) % prime
    powers = [[0] * cutoff for _ in range(degree + 1)]
    powers[0][0] = 1
    for exponent in range(1, degree + 1):
        for old_degree, coefficient in enumerate(powers[exponent - 1]):
            if coefficient:
                for q in range(1, cutoff - old_degree):
                    powers[exponent][old_degree + q] = (
                        powers[exponent][old_degree + q]
                        + coefficient * logarithm[q]
                    ) % prime
    return powers


def subterminal_kernel_mod(degree, prime):
    terminal = ((degree + 2) ** 2) // 4
    order = terminal - 1
    source = source_abc(degree)
    powers = log_powers_mod(degree, order + 1, prime)
    rows = []
    for total in range(order):
        for ub in range(total + 1):
            vc = total - ub
            row = []
            for i, j, k in source:
                value = 0
                for rr in range(i + 1):
                    db, dc = ub - j, vc - k
                    if db >= 0 and dc >= 0:
                        value += (
                            comb(i, rr)
                            * (-1) ** (i - rr)
                            * powers[i - rr][db]
                            * powers[rr][dc]
                        )
                row.append(value % prime)
            rows.append(row)
    matrix = nmod_mat(rows, prime)
    kernel, nullity = matrix.nullspace()
    vectors = [
        [int(kernel[column, vector]) for column in range(len(source))]
        for vector in range(nullity)
    ]
    assert all(
        sum(rows[row][column] * vectors[v][column] for column in range(len(source)))
        % prime
        == 0
        for row in range(len(rows))
        for v in range(nullity)
    )
    return order, source, vectors


def abc_to_xy_mod(source, vector, prime):
    polynomial = {}
    for coefficient, (i, j, k) in zip(vector, source):
        if not coefficient:
            continue
        for px in range(j + 1):
            cx = comb(j, px) * (-1) ** (j - px)
            for py in range(k + 1):
                cy = comb(k, py) * (-1) ** (k - py)
                key = (i, px, py)
                polynomial[key] = (
                    polynomial.get(key, 0) + coefficient * cx * cy
                ) % prime
    return polynomial


def modular_subterminal(degree, prime):
    order, source, kernel = subterminal_kernel_mod(degree, prime)
    vectors = [abc_to_xy_mod(source, vector, prime) for vector in kernel]
    # packet_chart expects vectors in block-column form, so operate directly.
    generators = []
    for polynomial in vectors:
        d1_chain = [polynomial]
        for _ in range(order):
            d1_chain.append(apply_delta(d1_chain[-1], 1, prime))
        for u in range(order + 1):
            value = d1_chain[u]
            for _ in range(order - u):
                value = apply_delta(value, 2, prime)
            expression = sum(
                coefficient * A**i * R**k
                for (i, _j, k), coefficient in value.items()
            )
            if expression != 0:
                generators.append(expression)
    unit, basis = unit_groebner(generators, prime)
    assert unit, (degree, prime, basis)
    return {
        "D": degree,
        "T": order,
        "prime": prime,
        "kernel_dimension": len(kernel),
        "chart_x=1_groebner": basis,
        "modular_toric_screen": "unit",
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--terminal-through", type=int, default=9)
    parser.add_argument("--subterminal-through", type=int, default=7)
    parser.add_argument("--primes", nargs="+", type=int, default=[1009, 1013])
    args = parser.parse_args()

    exact = [exact_terminal(degree) for degree in range(2, args.terminal_through + 1)]
    modular = [
        modular_subterminal(degree, prime)
        for degree in range(6, args.subterminal_through + 1)
        for prime in args.primes
    ]
    for record in exact + modular:
        print(record, flush=True)
    print("terminal exact and subterminal modular toric-radical search: passed")


if __name__ == "__main__":
    main()

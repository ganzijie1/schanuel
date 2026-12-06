#!/usr/bin/env python3
"""High-precision diagnostics for the odd-scale combined row system."""

from math import comb, factorial
import itertools
import random

import mpmath as mp
import sympy as sp


def rising(value, count):
    out = mp.mpf(1)
    for offset in range(count):
        out *= value + offset
    return out


def audit():
    mp.mp.dps = 100
    n_scale = 1
    h, g, length = 2, 4, 59

    def component(m, c_parameter, u):
        return mp.fsum(
            mp.mpf(factorial(m)) / factorial(m - d)
            * rising(c_parameter - 1, m - d) * u ** d
            for d in range(m + 1)
        )

    def row(k, x):
        u = 1 / (1 + x)
        y = x ** length / (1 + x ** length)
        low = mp.fsum(comb(h, ell) * component(k + ell, length + 1, u)
                      for ell in range(h + 1))
        high = mp.fsum(comb(h, ell) * component(k + ell, 2 * length + 1, u)
                       for ell in range(h + 1))
        return (1 - y) * low + y * high

    node_sets = [
        (mp.mpf(".1"), mp.mpf(".5"), mp.mpf(2), mp.mpf(10)),
        (mp.mpf(".01"), mp.mpf(".9"), mp.mpf("1.1"), mp.mpf(100)),
        (mp.mpf(1) / 3, mp.mpf(2) / 3, mp.mpf("1.5"), mp.mpf(3)),
        (mp.mpf(".0001"), mp.mpf(".001"), mp.mpf(".1"), mp.mpf("1.2")),
        (mp.mpf(".0001"), mp.mpf(".002"), mp.mpf(".2"), mp.mpf("1.2")),
    ]
    signs = set()
    minor_witnesses = {}
    rng = random.Random(1935)
    for _ in range(200):
        node_sets.append(tuple(sorted(mp.power(10, rng.uniform(-4, 4))
                                      for _ in range(g))))
    for nodes in node_sets:
        matrix = mp.matrix([[row(k, node) for node in nodes] for k in range(g)])
        signature = int(mp.sign(mp.det(matrix)))
        signs.add(signature)
        minor_witnesses.setdefault(signature, tuple(mp.nstr(node, 8) for node in nodes))
    print({"sample_minor_signs": sorted(signs), "minor_witnesses": minor_witnesses})

    wronskian_signs = {order: set() for order in range(1, g + 1)}
    wronskian_witnesses = {}
    scan_points = [mp.power(10, -4 + mp.mpf(8) * index / 80)
                   for index in range(81)]
    for point in scan_points:
        for order in range(1, g + 1):
            matrix = mp.matrix([[mp.diff(lambda z, kk=k: row(kk, z), point, d)
                                 for d in range(order)] for k in range(order)])
            signature = int(mp.sign(mp.det(matrix)))
            wronskian_signs[order].add(signature)
            wronskian_witnesses.setdefault((order, signature), mp.nstr(point, 8))
    print({"wronskian_signs": {key: sorted(value) for key, value in wronskian_signs.items()},
           "witnesses": wronskian_witnesses})

    # Exact maximal minors of the connection to the globally ordered
    # low/high polynomial clusters after clearing common denominators.
    max_degree = g + h - 1
    def coefficient_packet(c_parameter):
        return [[sum(comb(h, ell) * factorial(k + ell)
                     // factorial(k + ell - d)
                     * int(rising(c_parameter - 1, k + ell - d))
                     for ell in range(h + 1) if d <= k + ell)
                 for d in range(max_degree + 1)] for k in range(g)]
    low_coefficients = coefficient_packet(length + 1)
    high_coefficients = coefficient_packet(2 * length + 1)
    connection = [
        [low_coefficients[k][max_degree - q] for q in range(max_degree + 1)]
        + [high_coefficients[k][max_degree - q] for q in range(max_degree + 1)]
        for k in range(g)
    ]
    connection_signs = set()
    for columns in itertools.combinations(range(2 * (max_degree + 1)), g):
        minor = sp.Matrix([[connection[k][j] for j in columns]
                           for k in range(g)]).det()
        connection_signs.add(int(sp.sign(minor)))
    print({"global_basis_connection_minor_signs": sorted(connection_signs)})


if __name__ == "__main__":
    audit()

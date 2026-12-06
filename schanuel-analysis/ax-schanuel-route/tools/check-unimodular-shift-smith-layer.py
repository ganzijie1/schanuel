"""Exact audits for Note 1778: unimodular shift and local Smith layer."""

import importlib.util
from functools import reduce
from math import gcd
from pathlib import Path

import sympy as s
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def load_note_1772_checker():
    source = Path(__file__).with_name(
        "check-cofactor-basis-primitive-ratio.py")
    spec = importlib.util.spec_from_file_location("note1772", source)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def transforms(G, n, bb):
    d = n + 1
    t0 = -bb**d
    T = s.Matrix([
        [s.binomial(j, i) * t0**(j-i) if i <= j else 0
         for j in range(n + 1)]
        for i in range(n + 1)
    ])
    U = s.Matrix([
        [s.functions.combinatorial.numbers.stirling(i, j, kind=2)
         if j <= i else 0 for j in range(n + 1)]
        for i in range(n + 1)
    ])
    return T, U, T * G * U


def smith_diagonal(matrix):
    normal = smith_normal_form(matrix, domain=ZZ)
    return [abs(int(normal[i, i])) for i in range(normal.rows)]


def remove_primes(value, primes):
    for prime in primes:
        while value % prime == 0:
            value //= prime
    return value


if __name__ == "__main__":
    note1772 = load_note_1772_checker()
    evaluator = note1772.load_fast_evaluator()
    safe_diagonals = {}

    for m in range(4, 11):
        n = m - 3
        for bb in (2, 3):
            _, G = note1772.full_lower_block(evaluator, m, s.Integer(bb))
            T, U, K = transforms(G, n, bb)
            assert T.det() == 1 and U.det() == 1
            assert smith_diagonal(G) == smith_diagonal(K)

            exponent = 1 + n * (n + 1) // 2
            content = (
                bb**exponent
                * s.prod(s.factorial(j) for j in range(1, n + 2))
            )
            row_content = reduce(gcd, [abs(int(x)) for x in K.row(0)])
            assert row_content == content

            diagonal = smith_diagonal(G)
            safe = [remove_primes(entry, (2, 3)) for entry in diagonal]
            safe_diagonals[bb, n] = safe

        # Primes at least five avoid b(b-1) for both anchors 2 and 3.
        assert safe_diagonals[2, n] == safe_diagonals[3, n]

    expected = {
        (2, 5): [0, 1, 2],
        (2, 7): [0, 0, 1],
        (3, 5): [0, 1, 2, 3],
        (3, 7): [0, 1, 2, 3],
        (4, 7): [0, 1, 2, 3, 4],
        (4, 11): [0, 0, 0, 0, 1],
        (5, 11): [0, 0, 0, 1, 2, 3],
        (5, 13): [0, 0, 0, 0, 0, 1],
        (6, 11): [0, 0, 1, 2, 3, 4, 5],
        (6, 13): [0, 0, 0, 0, 1, 2, 3],
    }
    for (n, prime), valuations in expected.items():
        diagonal = safe_diagonals[2, n]
        actual = []
        for entry in diagonal:
            valuation = 0
            while entry % prime == 0:
                entry //= prime
                valuation += 1
            actual.append(valuation)
        assert actual == valuations

    print("PASS: unimodular shift isolates the checked universal Smith layer")

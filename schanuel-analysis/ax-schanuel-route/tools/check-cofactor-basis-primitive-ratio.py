"""Exact audits for Note 1772: cofactor basis and primitive affine ratios."""

import importlib.util
from fractions import Fraction
from functools import reduce
from math import gcd
from pathlib import Path

import sympy as s


def load_fast_evaluator():
    source = Path(__file__).with_name("check-phi-sharp-degree-profile.py")
    spec = importlib.util.spec_from_file_location("phi_profile", source)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def full_lower_block(module, m, bb):
    d = m - 2
    n = m - 3
    raw = module.coefficient_matrix(m, d, bb)
    coefficient = s.Matrix([[raw[r][k] for r in range(m)]
                            for k in range(m)])
    z = s.symbols("z")
    rows, quotients = [], []
    for ss in range(n + 1):
        ell = ss + 2
        polynomial = sum(
            s.factorial(k) // s.factorial(k - ell)
            * bb ** (d * (k - ell))
            * sum(coefficient[k, r] * z**r for r in range(m))
            for k in range(ell, m)
        )
        quotient, remainder = s.div(
            s.expand(polynomial / s.factorial(ell)),
            (z - d) * (z - d - 1),
        )
        assert remainder == 0
        quotients.append([s.expand(quotient).coeff(z, j)
                          for j in range(n + 1)])
        rows.append([s.expand(polynomial).subs(z, k)
                     for k in range(n + 1)])
    return s.Matrix(rows), s.Matrix(quotients)


def lcm(a, b):
    return a // gcd(a, b) * b


if __name__ == "__main__":
    evaluator = load_fast_evaluator()
    for m in range(4, 11):
        n, d = m - 3, m - 2
        for bb in (2, 3, 4):
            D, G = full_lower_block(evaluator, m, s.Integer(bb))
            R = s.diag(*[s.factorial(j + 2) for j in range(n + 1)])
            E = s.Matrix([[k**j for k in range(n + 1)]
                          for j in range(n + 1)])
            W = s.diag(*[(k - d) * (k - d - 1)
                         for k in range(n + 1)])
            assert D == R * G * E * W
            assert D.det() == R.det() * G.det() * E.det() * W.det()
            expected_rho = s.Rational(
                (-1)**n,
                4 * bb ** (1 + n * (n + 1) // 2)
                * s.prod(s.factorial(j) for j in range(3, n + 3)),
            )
            assert s.factor(D.inv()[0, 0]) == expected_rho
            assert D[1:, 1:].det() == D.det() * expected_rho

    exact_solutions = {
        4: [Fraction(-1, 995328)],
        5: [Fraction(5, 2972033482752),
            Fraction(-25, 330225942528)],
        6: [Fraction(-1, 17748888853923495936),
            Fraction(19, 8874444426961747968),
            Fraction(-13, 246512345193381888)],
        7: [Fraction(7, 254389911050850701227012915200),
            Fraction(-161, 152633946630510420736207749120),
            Fraction(329, 15263394663051042073620774912),
            Fraction(-1967, 5087798221017014024540258304)],
    }
    expected_bits = {4: 20, 5: 42, 6: 64, 7: 100}
    for m, solution in exact_solutions.items():
        denominator = reduce(lcm, [entry.denominator for entry in solution], 1)
        coordinates = [denominator] + [
            entry.numerator * (denominator // entry.denominator)
            for entry in solution
        ]
        assert reduce(gcd, [abs(entry) for entry in coordinates]) == 1
        assert max(abs(entry).bit_length() for entry in coordinates) == expected_bits[m]

    print("PASS: cofactor basis and primitive affine ratios")

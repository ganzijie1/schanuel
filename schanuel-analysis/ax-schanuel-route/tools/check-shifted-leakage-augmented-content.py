"""Exact audits for Note 1780: shifted leakage and augmented content."""

import importlib.util
from functools import reduce
from math import gcd
from pathlib import Path

import sympy as s


def load_checker(name):
    source = Path(__file__).with_name(name)
    spec = importlib.util.spec_from_file_location(name, source)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def primitive_data(K, rhs):
    denominator = s.ilcm(*[s.denom(entry) for entry in rhs])
    integral_rhs = (denominator * rhs).applyfunc(int)
    determinant = int(K.det())
    minors = []
    for column in range(K.cols):
        replaced = K.copy()
        replaced[:, column] = integral_rhs
        minors.append(int(replaced.det()))
    content = reduce(gcd, [abs(int(denominator) * determinant)]
                     + [abs(entry) for entry in minors])
    coordinates = [int(denominator) * determinant] + minors
    height = max(abs(entry // content).bit_length() for entry in coordinates)
    return int(denominator), integral_rhs, content, height


if __name__ == "__main__":
    note1772 = load_checker("check-cofactor-basis-primitive-ratio.py")
    note1778 = load_checker("check-unimodular-shift-smith-layer.py")
    evaluator = note1772.load_fast_evaluator()
    bb = s.Integer(3)

    # Full node-coordinate solutions z=(0,z_1,...,z_n), independently
    # audited by the Note 1758 checker.
    solutions = {
        1: [0, -s.Rational(1, 995328)],
        2: [0, s.Rational(5, 2972033482752),
            -s.Rational(25, 330225942528)],
        3: [0, -s.Rational(1, 17748888853923495936),
            s.Rational(19, 8874444426961747968),
            -s.Rational(13, 246512345193381888)],
        4: [0, s.Rational(7, 254389911050850701227012915200),
            -s.Rational(161, 152633946630510420736207749120),
            s.Rational(329, 15263394663051042073620774912),
            -s.Rational(1967, 5087798221017014024540258304)],
    }
    expected_denominators = {
        1: 2**11 * 3**5,
        2: 2**23 * 3**10,
        3: 2**35 * 3**16,
        4: 2**52 * 3**24 * 5,
    }
    expected_heights = {1: 19, 2: 39, 3: 61, 4: 93}

    for n, entries in solutions.items():
        m, d = n + 3, n + 1
        _, G = note1772.full_lower_block(evaluator, m, bb)
        T, U, K = note1778.transforms(G, n, bb)
        E = s.Matrix([[node**degree for node in range(n + 1)]
                      for degree in range(n + 1)])
        W = s.diag(*[(node-d)*(node-d-1)
                     for node in range(n + 1)])
        z = s.Matrix(entries)
        xprime = U.inv() * E * W * z
        shifted_rhs = K * xprime
        assert shifted_rhs[0] == 0

        denominator, integral_rhs, content, height = primitive_data(
            K, shifted_rhs)
        primitive_denominator = abs(denominator * int(K.det())) // content
        assert primitive_denominator == expected_denominators[n]
        assert height == expected_heights[n]

        first = [int(entry) for entry in K.row(0)]
        row_content = reduce(gcd, [abs(entry) for entry in first])
        primitive = [entry // row_content for entry in first]
        assert primitive[-1] == 1

        # Move the last column first, then clear its primitive row.
        order = [n] + list(range(n))
        P = s.zeros(n + 1)
        for new, old in enumerate(order):
            P[old, new] = 1
        moved = K * P
        clear = s.eye(n + 1)
        moved_first = [int(entry // row_content) for entry in moved.row(0)]
        assert moved_first[0] == 1
        for column in range(1, n + 1):
            clear[0, column] = -moved_first[column]
        reduced = moved * clear
        assert reduced[0, 0] == row_content
        assert reduced[0, 1:] == s.zeros(1, n)
        assert integral_rhs[0] == 0

        lower = reduced[1:, 1:]
        lower_rhs = integral_rhs[1:, :]
        lower_minors = []
        for column in range(n):
            replaced = lower.copy()
            replaced[:, column] = lower_rhs
            lower_minors.append(int(replaced.det()))
        lower_content = reduce(
            gcd, [abs(denominator * int(lower.det()))]
            + [abs(entry) for entry in lower_minors])
        assert content == row_content * lower_content

    print("PASS: shifted leakage kills the first augmented Smith layer")

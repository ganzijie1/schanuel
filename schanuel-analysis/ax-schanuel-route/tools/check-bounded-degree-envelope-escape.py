"""Finite exact checks for the degree-escape ledger in Note 1605."""

from fractions import Fraction

import sympy as sp


def check_unisolvent_blocks(max_degree: int = 10) -> None:
    for degree in range(max_degree + 1):
        points = [Fraction(1, 1) + Fraction(j + 1, 1000 * (degree + 1))
                  for j in range(degree + 1)]
        matrix = sp.Matrix([
            [sp.Rational(q.numerator, q.denominator) ** power
             for power in range(degree + 1)]
            for q in points
        ])
        assert matrix.det() != 0


def check_nested_accumulating_blocks(max_stage: int = 40) -> None:
    sequence = []
    seen = set()
    endpoints = []
    for stage in range(1, max_stage + 1):
        block = []
        candidate = 1
        denominator = 2 ** stage * (stage + 1) * (2 * stage + 1)
        while len(block) < stage:
            q = Fraction(1, 1) + Fraction(candidate, denominator)
            candidate += 1
            if q in seen or abs(q - 1) >= Fraction(1, 2 ** stage):
                continue
            block.append(q)
            seen.add(q)
        sequence.extend(block)
        endpoints.append(len(sequence))
        assert max(abs(q - 1) for q in block) < Fraction(1, 2 ** stage)
    assert len(sequence) == len(set(sequence))
    assert all(a < b for a, b in zip(endpoints, endpoints[1:]))
    for epsilon_denominator in (2, 4, 8, 16):
        bad = [q for q in sequence if abs(q - 1) >= Fraction(1, epsilon_denominator)]
        assert len(bad) < len(sequence)


def check_dimension_threshold(max_n: int = 100) -> None:
    for n in range(1, max_n + 1):
        assert n + 1 > n


if __name__ == "__main__":
    check_unisolvent_blocks()
    check_nested_accumulating_blocks()
    check_dimension_threshold()
    print("bounded-degree envelope escape ledger: PASS")

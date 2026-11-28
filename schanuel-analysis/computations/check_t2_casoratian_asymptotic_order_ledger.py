"""Symbolic order ledger for the T2 projective difference Casoratian.

This checker verifies conditional formal-valuation statements and finite
compatibility diagnostics.  It does not certify an asymptotic expansion of
the actual nonlocal orbit.
"""

from __future__ import annotations

import argparse
import itertools
import re
from pathlib import Path

import sympy as sp

from check_t2_fundamental_gauge_casoratian import local_plane
from check_t2_projective_difference_casoratian import audit


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T2-CASORATIAN-POLYHOMOGENEOUS-ORDER-LEDGER.md"

# Candidate base powers for graph columns 2,...,9.  Row one is shifted by
# two powers relative to row zero.
Q = (-2, -1, -1, -1, -1, -1, -1, -3)
POWERS = (Q, tuple(value + 2 for value in Q))


def falling(value: int, order: int) -> int:
    return int(sp.prod(value - index for index in range(order)))


def pure_laurent_valuation(power: int, order: int) -> int:
    """First generic x=1/B valuation after Delta^order of a Laurent row."""
    for correction in range(20):
        exponent = power - correction
        if falling(exponent, order) != 0:
            return correction - power + order
    raise AssertionError("valuation search bound exhausted")


def tropical_determinant(matrix: list[list[int]]) -> tuple[int, int]:
    values = []
    for permutation in itertools.permutations(range(8)):
        values.append(sum(matrix[row][permutation[row]] for row in range(8)))
    minimum = min(values)
    return minimum, values.count(minimum)


def order_matrices() -> tuple[list[list[int]], list[list[int]]]:
    pure = []
    logarithmic = []
    for order in range(1, 5):
        for row in range(2):
            pure.append([
                pure_laurent_valuation(POWERS[row][column], order)
                for column in range(8)
            ])
            # Delta^k(B^p log B) starts at B^(p-k), including at the
            # polynomial resonances where Delta^k(B^p) itself vanishes.
            logarithmic.append([
                order - POWERS[row][column] for column in range(8)
            ])
    return pure, logarithmic


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--deep", action="store_true")
    args = parser.parse_args()

    text = REPORT.read_text(encoding="utf-8")
    flat = re.sub(r"\s+", " ", text)
    for anchor in (
        "ORDER LEDGER PROVED CONDITIONALLY; ACTUAL EXPANSION OPEN",
        "pure Laurent model starts no earlier than B^(-26)",
        "logarithmic polyhomogeneous model has tropical order B^(-23)",
        "rank(L_B J) remains independent",
    ):
        assert anchor in flat

    # Exact finite-difference leading coefficient for a monomial.
    z, p = sp.symbols("z p")
    for order in range(1, 5):
        expression = sum(
            (-1) ** (order - index) * sp.binomial(order, index)
            * (1 + 2 * index * z) ** p
            for index in range(order + 1)
        )
        coefficient = sp.expand(expression.series(z, 0, order + 1).removeO()).coeff(z, order)
        assert sp.factor(coefficient - 2**order * sp.prod(p - j for j in range(order))) == 0

    pure, logarithmic = order_matrices()
    expected_pure = [
        [3, 2, 2, 2, 2, 2, 2, 4],
        [2, 0, 0, 0, 0, 0, 0, 2],
        [4, 3, 3, 3, 3, 3, 3, 5],
        [3, 3, 3, 3, 3, 3, 3, 3],
        [5, 4, 4, 4, 4, 4, 4, 6],
        [4, 4, 4, 4, 4, 4, 4, 4],
        [6, 5, 5, 5, 5, 5, 5, 7],
        [5, 5, 5, 5, 5, 5, 5, 5],
    ]
    expected_logarithmic = [
        [3, 2, 2, 2, 2, 2, 2, 4],
        [1, 0, 0, 0, 0, 0, 0, 2],
        [4, 3, 3, 3, 3, 3, 3, 5],
        [2, 1, 1, 1, 1, 1, 1, 3],
        [5, 4, 4, 4, 4, 4, 4, 6],
        [3, 2, 2, 2, 2, 2, 2, 4],
        [6, 5, 5, 5, 5, 5, 5, 7],
        [4, 3, 3, 3, 3, 3, 3, 5],
    ]
    assert pure == expected_pure
    assert logarithmic == expected_logarithmic
    assert tropical_determinant(pure) == (26, 4320)
    assert tropical_determinant(logarithmic) == (23, 40320)

    finite_weight_diagnostics = []
    if args.deep:
        # Exact rational values; conversion is presentation-only.  These
        # bounds show compatibility with the candidate powers, not limits.
        for B in (63, 64, 79, 80):
            plane = local_plane(B)
            graph = plane[:, (0, 1)].inv(method="DM") * plane
            scaled = []
            for row in range(2):
                for column in range(8):
                    value = abs(graph[row, column + 2] / B**POWERS[row][column])
                    assert sp.Rational(1, 10) < value < 25
                    scaled.append(value)
            finite_weight_diagnostics.append({
                "B": B,
                "minimum_scaled": str(sp.N(min(scaled), 8)),
                "maximum_scaled": str(sp.N(max(scaled), 8)),
            })

        # Retain exact separation between the scalar finite diagnostic and a
        # theorem about its asymptotic order.
        odd = audit(49)
        even = audit(50)
        assert odd["sign"] == -1 and even["sign"] == 1
        assert 1100 < odd["scaled_25"] < 1200
        assert 250 < even["scaled_25"] < 300

    print({
        "candidate_entry_base_powers": POWERS,
        "pure_Laurent_tropical_order": 26,
        "log_polyhomogeneous_tropical_order": 23,
        "orders_23_and_24_must_cancel_for_B_minus_25": True,
        "finite_weight_diagnostics": finite_weight_diagnostics,
        "actual_entrywise_expansion_proved": False,
        "B_minus_25_asymptotic_proved": False,
        "central_rank_proved": False,
        "T2_CASORATIAN_ASYMPTOTIC_ORDER_LEDGER": "PASS",
    })


if __name__ == "__main__":
    main()

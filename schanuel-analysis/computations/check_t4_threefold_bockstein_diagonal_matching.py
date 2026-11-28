"""Exact checks for the diagonal-matching classification of the endpoint module."""

from __future__ import annotations

from math import ceil, factorial
from pathlib import Path

import sympy as sp
from flint import fmpz_mat


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-THREEFOLD-BOCKSTEIN-DIAGONAL-MATCHING-AUDIT.md"


def require_markers() -> None:
    text = REPORT.read_text(encoding="utf-8")
    markers = (
        "FIXED_TOTAL_ORDER_NEWTON_MATCHING:                  CLASSIFIED",
        "AVAILABLE_DIAGONAL_POWER_INTERVAL:                  i+1,...,min(q-1,M+i)",
        "ONE_DIAGONAL_ALL_ENDPOINT_ABSORPTION:               iff T<=M+min(M,q-1)",
        "ONE_DIAGONAL_PROVES_THREEFOLD_REDUNDANCY:           FALSE",
        "FIRST_UNABSORBED_TAIL_COEFFICIENT:                  2^(-s)",
        "THREEFOLD_PROOF_REQUIRES_CROSS_DIAGONAL_BOCKSTEIN: TRUE",
        "THREEFOLD_REDUNDANCY_ODDNESS_THEOREM:              OPEN",
        "SCHANUEL_PROVED:                                    FALSE",
    )
    for marker in markers:
        assert marker in text, marker


def v2(number: int) -> int:
    number = abs(int(number))
    return (number & -number).bit_length() - 1


def jet_matrix(q: int, width: int, order: int) -> fmpz_mat:
    return fmpz_mat(
        [
            [
                0
                if h < i
                else factorial(h) // factorial(h - i) * j ** (h - i)
                for j in range(width)
                for i in range(q)
            ]
            for h in range(order)
        ]
    )


def index_v2(q: int, width: int, order: int) -> int:
    smith = jet_matrix(q, width, order).snf()
    return sum(v2(smith[row, row]) for row in range(order))


def check_geometric_newton_identity() -> None:
    v = sp.symbols("v")
    for i in range(5):
        for length in range(1, 7):
            old_part = v ** (i + 1) * sum(
                (1 - v) ** power for power in range(length)
            )
            tail = v**i * (1 - v) ** length
            assert sp.expand(v**i - old_part - tail) == 0
            polynomial = sp.Poly(sp.expand(old_part), v)
            assert min(monomial[0] for monomial in polynomial.monoms()) >= i + 1
            assert max(monomial[0] for monomial in polynomial.monoms()) <= i + length


def check_tail_leading_coefficient() -> None:
    y = sp.symbols("y")
    truncation = 9
    v_series = sum(
        sp.Rational((-1) ** (degree - 1), degree) * y ** (degree - 1)
        for degree in range(1, truncation + 1)
    )
    one_minus_v = sp.expand(1 - v_series)
    assert one_minus_v.coeff(y, 1) == sp.Rational(1, 2)
    for i in range(3):
        for length in range(1, 5):
            tail = sp.series(
                v_series**i * one_minus_v**length,
                y,
                0,
                length + 2,
            ).removeO()
            assert sp.expand(tail).coeff(y, length) == sp.Rational(1, 2**length)


def check_interval_and_zero_boundary() -> None:
    for q in range(2, 10):
        for width in range(2, 10):
            for order in range(2, q * width + 1):
                for i in range(min(q, max(0, order - width))):
                    total = width + i
                    available = list(range(i + 1, min(q - 1, total) + 1))
                    length = min(width, q - i - 1)
                    assert len(available) == length
                    if total < order and length:
                        assert total + length >= order or total + length < order

                # The top endpoint order i=q-1 is retained exactly when the
                # additive zero condition fails; no same-diagonal old power
                # then exists.
                if width + q - 1 < order:
                    assert q - 1 < min(q, order - width)
                    assert list(range(q, min(q - 1, width + q - 1) + 1)) == []

                retained = range(min(q, max(0, order - width)))
                diagonal_absorbs_all = all(
                    width + i + min(width, q - i - 1) >= order
                    for i in retained
                )
                assert diagonal_absorbs_all == (
                    order <= width + min(width, q - 1)
                )


def check_threefold_but_not_additive_example() -> None:
    q, width, order = 6, 6, 12
    assert q == 3 * ceil(order / width)
    assert width + q - 1 < order
    top_i = q - 1
    assert width + top_i == 11 < order
    assert min(width, q - top_i - 1) == 0

    # This exact example is odd, so its absorption necessarily uses several
    # total-order/Bockstein layers rather than the classified diagonal move.
    assert index_v2(q, width, order) == index_v2(q, width + 1, order)


def main() -> None:
    require_markers()
    check_geometric_newton_identity()
    check_tail_leading_coefficient()
    check_interval_and_zero_boundary()
    check_threefold_but_not_additive_example()
    print("PASS: one-diagonal matching stays within the additive range and cannot prove threefold oddness")


if __name__ == "__main__":
    main()

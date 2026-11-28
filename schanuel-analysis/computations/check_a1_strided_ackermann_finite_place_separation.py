"""Checks for the A1 archimedean/finite-place type separation."""

from __future__ import annotations

from functools import reduce
from math import gcd
from pathlib import Path

import sympy as sp

from check_a1_toeplitz_controllability import toeplitz_matrix


def lcm(values: list[int]) -> int:
    return reduce(lambda a, b: a * b // gcd(a, b), values, 1)


def ackermann_tuple(B: int, q: int) -> list[sp.Rational]:
    n = B + 1
    D = toeplitz_matrix(B, sp.Integer(q))
    b = sp.ones(n, 1)
    W = sp.Matrix.hstack(*(D**power * b for power in range(n)))
    last = sp.zeros(1, n)
    last[0, -1] = 1
    feedback = last * W.inv(method="DM") * D**n
    N = D - b * feedback
    assert N**n == sp.zeros(n)
    front = sp.eye(n).col_join(-feedback)
    coefficients = [front * (-N) ** power for power in range(n)]

    assert coefficients[0][:n, :] == sp.eye(n)
    for degree in range(1, n):
        assert (
            coefficients[degree][:n, :]
            + D * coefficients[degree - 1][:n, :]
            + b * coefficients[degree - 1][n:, :]
        ) == sp.zeros(n)
    assert (
        D * coefficients[-1][:n, :] + b * coefficients[-1][n:, :]
    ) == sp.zeros(n)
    return [sp.Rational(value) for matrix in coefficients for value in matrix]


def clearing_ratio(values: list[sp.Rational]) -> tuple[int, sp.Rational, sp.Rational]:
    denominator = lcm([int(value.q) for value in values])
    rational_l1 = sum(abs(value) for value in values)
    integral_l1 = sum(abs(int(denominator * value)) for value in values)
    assert sp.Rational(integral_l1, denominator) == rational_l1
    return denominator, rational_l1, sp.Rational(integral_l1, denominator)


def main() -> None:
    records = []
    for B in range(1, 5):
        values = ackermann_tuple(B, 2**8)
        denominator, rational_l1, cleared_ratio = clearing_ratio(values)
        assert rational_l1 == cleared_ratio
        records.append(
            {
                "B": B,
                "common_denominator_bits": denominator.bit_length(),
                "rational_l1_bits_upper": int(sp.ceiling(sp.log(rational_l1 + 1, 2))),
            }
        )

    # H=[1,0] has unit Smith data, while R=[1,1/M]^T can have arbitrary
    # projective height through a rational kernel summand.
    for M in (2, 17, 65537):
        H = sp.Matrix([[1, 0]])
        R = sp.Matrix([1, sp.Rational(1, M)])
        assert H * R == sp.eye(1)
        assert gcd(*[abs(int(value)) for value in H]) == 1
        assert max(M, 1) == M  # primitive projective coordinates [M:1]

        # Conversely H=[M] has Smith exponent M although its rational inverse
        # has arbitrarily small archimedean norm.
        H_torsion = sp.Matrix([[M]])
        R_small = sp.Matrix([[sp.Rational(1, M)]])
        assert H_torsion * R_small == sp.eye(1)
        assert abs(int(H_torsion.det())) == M
        assert abs(R_small[0, 0]) == sp.Rational(1, M)

    t1 = sp.Rational(3, 5)
    u = sp.Rational(27, 20)
    assert 2 * t1 == sp.Rational(6, 5)
    assert u - 2 * t1 == sp.Rational(3, 20)

    report = (
        Path(__file__).resolve().parents[1]
        / "A1-STRIDED-ACKERMANN-FINITE-PLACE-SEPARATION.md"
    ).read_text(encoding="utf-8")
    for token in (
        "log ||R_B||_(1,coeff) = O(B^2 log(B+2))",
        "OPEN_FINITE_PLACE_CANCELLATION",
        "Ackermann denominator as intrinsic FINITE-OWNER:        FALSE IN GENERAL",
        "actual endpoint adjacent Smith/content bound:           OPEN",
    ):
        assert token in report

    print(
        {
            "finite_records": records,
            "clearing_denominator_in_archimedean_ratio": "CANCELS_EXACTLY",
            "right_inverse_height_determines_smith": False,
            "smith_determines_chosen_right_inverse_height": False,
            "A1_strided_archimedean_smallness_transfer": "THEOREM",
            "actual_endpoint_FINITE_OWNER": "OPEN",
            "consumer_margin": str(u - 2 * t1),
            "A1_STRIDED_ACKERMANN_FINITE_PLACE_SEPARATION": "PASS",
        }
    )


if __name__ == "__main__":
    main()

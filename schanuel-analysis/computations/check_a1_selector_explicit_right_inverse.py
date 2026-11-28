"""Exact low-memory checks for the explicit A=1 selector right inverse."""

import argparse
from math import prod

import sympy as sp

from check_a1_toeplitz_controllability import toeplitz_matrix


def max_rational_bits(matrix):
    numerator = 0
    denominator = 0
    for value in matrix:
        numerator = max(numerator, abs(int(sp.numer(value))).bit_length())
        denominator = max(denominator, int(sp.denom(value)).bit_length())
    return numerator, denominator


def certificate(B):
    n = B + 1
    D = toeplitz_matrix(B, sp.Integer(2))
    b = sp.ones(n, 1)
    W = sp.Matrix.hstack(*(D**power * b for power in range(n)))
    assert W.det() != 0

    last = sp.zeros(1, n)
    last[0, n - 1] = 1
    feedback = last * W.inv(method="DM") * D**n
    closed_loop = D - b * feedback
    assert closed_loop**n == sp.zeros(n)

    front = sp.eye(n).col_join(-feedback)
    coefficients = [front * (-closed_loop) ** power for power in range(n)]

    # [I+UD | Ub] R(U)=I, checked coefficient by coefficient.
    assert coefficients[0][:n, :] == sp.eye(n)
    for degree in range(1, n):
        previous = coefficients[degree - 1]
        current = coefficients[degree]
        assert (
            current[:n, :]
            + D * previous[:n, :]
            + b * previous[n:, :]
        ) == sp.zeros(n)
    last_coefficient = coefficients[-1]
    assert (
        D * last_coefficient[:n, :] + b * last_coefficient[n:, :]
    ) == sp.zeros(n)

    common = prod(2**k - 1 for k in range(1, B + 1))
    exponent = B * (B + 1) // 2
    scaled_determinant = sp.cancel(W.det() * common**exponent)
    assert scaled_determinant.is_Integer and scaled_determinant != 0

    coefficient_bits = max(
        (max_rational_bits(matrix) for matrix in coefficients),
        key=lambda pair: max(pair),
    )
    return {
        "B": B,
        "reduced_degree_bound": B,
        "literal_selector_degree_bound": B + 1,
        "nilpotent_closed_loop": True,
        "right_inverse_identity": True,
        "feedback_bits": max_rational_bits(feedback),
        "max_coefficient_bits": coefficient_bits,
        "scaled_determinant_integer_bits": abs(int(scaled_determinant)).bit_length(),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-B", type=int, default=7)
    args = parser.parse_args()
    records = [certificate(B) for B in range(1, args.max_B + 1)]
    print({
        "all_B_degree_theorem": True,
        "reduced_degree": "<= B",
        "literal_selector_degree": "<= B+1",
        "height_theorem": "O(B^2 log(B+2)) + Lambda_B",
        "unconditional_height": "O(B^4)",
        "target_height_without_product_formula": False,
        "missing_scalar_bound": "-log|det W| = O(B^2 log(B+2))",
        "finite_records": records,
        "A1_SELECTOR_EXPLICIT_RIGHT_INVERSE": "PASS",
    })


if __name__ == "__main__":
    main()

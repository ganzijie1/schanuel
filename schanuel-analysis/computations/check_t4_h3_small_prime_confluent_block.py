"""Exact checks for small-prime rank, block, and Taylor--Smith bounds."""

from __future__ import annotations

from fractions import Fraction
from math import factorial
from pathlib import Path

from flint import fmpz_mat


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-H3-SMALL-PRIME-CONFLUENT-BLOCK-AUDIT.md"


def jet_matrix(width: int, order: int, nodes: list[int] | None = None) -> fmpz_mat:
    if nodes is None:
        nodes = list(range(width))
    return fmpz_mat([
        [
            0 if power < derivative else (
                factorial(power) // factorial(power - derivative)
                * node ** (power - derivative)
            )
            for node in nodes for derivative in range(width)
        ]
        for power in range(order)
    ])


def rank_mod_prime(matrix: fmpz_mat, prime: int) -> int:
    rows = matrix.nrows()
    columns = matrix.ncols()
    data = [[int(matrix[row, column]) % prime for column in range(columns)] for row in range(rows)]
    rank = 0
    for column in range(columns):
        pivot = next((row for row in range(rank, rows) if data[row][column]), None)
        if pivot is None:
            continue
        data[rank], data[pivot] = data[pivot], data[rank]
        inverse = pow(data[rank][column], -1, prime)
        data[rank] = [(value * inverse) % prime for value in data[rank]]
        for row in range(rows):
            if row != rank and data[row][column]:
                scale = data[row][column]
                data[row] = [
                    (left - scale * right) % prime
                    for left, right in zip(data[row], data[rank])
                ]
        rank += 1
        if rank == rows:
            break
    return rank


def augmented_matrix(width: int, order: int) -> fmpz_mat:
    old = jet_matrix(width, order)
    result = fmpz_mat(order, width * width + 1)
    for row in range(order):
        for column in range(width * width):
            result[row, column] = old[row, column]
        result[row, width * width] = width**row
    return result


def endpoint_denominator(width: int, order: int) -> int:
    old = jet_matrix(width, order)
    hnf, _ = old.transpose().hnf(transform=True)
    nonzero = [
        row for row in range(width * width)
        if any(hnf[row, column] for column in range(order))
    ]
    basis = fmpz_mat([
        [hnf[row, column] for column in range(order)] for row in nonzero
    ])
    endpoint = fmpz_mat([[width**power] for power in range(order)])
    coordinates = basis.transpose().solve(endpoint)
    denominator = 1
    from math import lcm
    for row in range(order):
        denominator = lcm(denominator, int(coordinates[row, 0].denominator))
    return denominator


def valuation(value: int, prime: int) -> int:
    result = 0
    while value and value % prime == 0:
        result += 1
        value //= prime
    return result


def check_modular_ranks() -> None:
    for prime in (2, 3, 5, 7):
        for width in range(prime + 1, prime + 5):
            for order in (prime, prime * prime, min(width * width, prime * prime + 5)):
                expected = min(order, prime * prime)
                assert rank_mod_prime(jet_matrix(width, order), prime) == expected
                assert rank_mod_prime(augmented_matrix(width, order), prime) == expected


def block_coefficients(width: int, prime: int) -> tuple[list[int], fmpz_mat]:
    count = min(prime - 1, width // prime)
    nodes = [width - multiple * prime for multiple in range(1, count + 1)]
    order = count * width
    square = jet_matrix(width, order, nodes)
    endpoint = fmpz_mat([[width**power] for power in range(order)])
    coefficients = square.solve(endpoint)
    assert all(
        valuation(int(coefficients[row, 0].denominator), prime) == 0
        for row in range(coefficients.nrows())
    )
    assert square * coefficients == endpoint
    return nodes, coefficients


def check_block_certificates() -> None:
    for width, prime in ((6, 2), (8, 3), (12, 3), (20, 5)):
        nodes, coefficients = block_coefficients(width, prime)
        count = min(prime - 1, width // prime)
        assert len(nodes) == count
        assert len(set(nodes)) == count
        order = count * width
        if width <= 12:
            denominator = endpoint_denominator(width, order)
            assert valuation(denominator, prime) == 0


def check_taylor_smith_bound() -> None:
    cases = (
        (4, 14), (5, 21), (6, 32), (7, 40), (8, 52), (9, 65)
    )
    for width, order in cases:
        smith = jet_matrix(width, order).snf()
        diagonal = [abs(int(smith[index, index])) for index in range(order)]
        endpoint_order = endpoint_denominator(width, order)
        for prime in (2, 3, 5, 7):
            if prime >= width:
                continue
            power = prime
            a = 0
            while power <= width:
                a += 1
                power *= prime
            k_value = min(
                a * tail - valuation(factorial(tail), prime)
                for tail in range(width, order)
            )
            exponent = max(valuation(value, prime) for value in diagonal)
            bound = max(0, exponent - k_value)
            actual = valuation(endpoint_order, prime)
            assert actual <= bound


def require_markers() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "MOD_P_OLD_JET_RANK_MIN_N_P2:                         PROVED",
        "MOD_P_ENDPOINT_AUGMENTATION_NO_RANK_JUMP:            PROVED",
        "SAME_RESIDUE_BLOCK_PRIMITIVE_P_LOCAL_CERTIFICATE:    PROVED",
        "P_LOCAL_NONOBSTRUCTION_THROUGH_LS:                   PROVED",
        "TAYLOR_SMITH_ENDPOINT_VALUATION_BOUND:               PROVED",
        "UNIFORM_POSITIVE_C_QUADRATIC_PRIMITIVE_ORDER:        OPEN",
        "INFINITE_QUADRATIC_PRIMITIVE_SUBSEQUENCE:             OPEN",
        "GLOBAL_PRIMITIVE_CERTIFICATE_SUBCRITICAL_HEIGHT:      OPEN",
        "SCHANUEL_PROVED:                                      FALSE",
    ):
        assert marker in text, marker


def main() -> None:
    require_markers()
    check_modular_ranks()
    check_block_certificates()
    check_taylor_smith_bound()
    print("PASS: small-prime ranks, primitive local blocks, and Smith bounds are exact")


if __name__ == "__main__":
    main()

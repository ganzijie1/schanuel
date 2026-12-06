#!/usr/bin/env python3
"""Local DVR/Bockstein audit for Note 1831.

This computes only p-adic Smith valuations and the transformed affine
target.  It never constructs the (usually enormous) global Smith form.
"""

import argparse
from math import comb, factorial


def convolution(left: list[int], right: list[int], modulus: int) -> list[int]:
    length = len(left)
    return [
        sum(
            comb(n, k) * left[k] * right[n - k]
            for k in range(n + 1)
        )
        % modulus
        for n in range(length)
    ]


def endpoint_system(
    d: int, length: int, prime: int, precision: int
) -> tuple[list[list[int]], list[int], int]:
    modulus = prime**precision
    one = [1] + [0] * (length - 1)
    u = [0] + [pow(2, n, modulus) for n in range(1, length)]
    v = [0] + [factorial(n - 1) % modulus for n in range(1, length)]

    u_powers = [one]
    v_powers = [one]
    for _ in range(d):
        u_powers.append(convolution(u_powers[-1], u, modulus))
        v_powers.append(convolution(v_powers[-1], v, modulus))

    columns = [
        convolution(u_powers[a], v_powers[j], modulus)
        for a in range(d + 1)
        for j in range(d + 1)
    ]
    rows = [[column[n] for column in columns] for n in range(length)]

    # q=(1-U)^(-1), using binomial convolution.
    q = [1]
    for n in range(1, length):
        q.append(
            sum(comb(n, k) * u[k] * q[n - k] for k in range(1, n + 1))
            % modulus
        )
    return rows, q, modulus


def valuation(value: int, prime: int, precision: int) -> int:
    if value == 0:
        return precision
    answer = 0
    while value % prime == 0:
        answer += 1
        value //= prime
    return answer


def local_diagonalize(
    rows: list[list[int]],
    target: list[int],
    prime: int,
    precision: int,
    modulus: int,
) -> tuple[list[int], list[int]]:
    """Diagonalize over Z/p^precision and carry the target along.

    Complete minimum-valuation pivoting uses only unit row/column
    operations over the DVR.  The returned lists are the diagonal
    valuations and the valuations of the corresponding target coordinates.
    """
    matrix = [row[:] for row in rows]
    rhs = target[:]
    row_count = len(matrix)
    column_count = len(matrix[0])
    diagonal = []

    for r in range(row_count):
        pivot_v, pivot_i, pivot_j = min(
            (
                valuation(matrix[i][j], prime, precision),
                i,
                j,
            )
            for i in range(r, row_count)
            for j in range(r, column_count)
        )
        assert pivot_v < precision, "increase the p-adic precision"

        matrix[r], matrix[pivot_i] = matrix[pivot_i], matrix[r]
        rhs[r], rhs[pivot_i] = rhs[pivot_i], rhs[r]
        if pivot_j != r:
            for row in matrix:
                row[r], row[pivot_j] = row[pivot_j], row[r]

        pivot_power = prime**pivot_v
        pivot_unit = matrix[r][r] // pivot_power
        inverse = pow(pivot_unit, -1, modulus)
        matrix[r] = [(entry * inverse) % modulus for entry in matrix[r]]
        rhs[r] = rhs[r] * inverse % modulus
        assert matrix[r][r] == pivot_power

        # Clear the pivot column by DVR-integral row operations.
        for i in range(row_count):
            if i == r:
                continue
            assert matrix[i][r] % pivot_power == 0
            quotient = matrix[i][r] // pivot_power
            matrix[i] = [
                (matrix[i][j] - quotient * matrix[r][j]) % modulus
                for j in range(column_count)
            ]
            rhs[i] = (rhs[i] - quotient * rhs[r]) % modulus

        # Clear the pivot row by DVR-integral column operations.  These do
        # not act on the affine target.
        for j in range(column_count):
            if j == r:
                continue
            assert matrix[r][j] % pivot_power == 0
            quotient = matrix[r][j] // pivot_power
            for i in range(row_count):
                matrix[i][j] = (
                    matrix[i][j] - quotient * matrix[i][r]
                ) % modulus

        diagonal.append(pivot_v)

    for i in range(row_count):
        for j in range(column_count):
            if i != j:
                assert matrix[i][j] == 0

    target_values = [valuation(entry, prime, precision) for entry in rhs]
    return diagonal, target_values


def local_report(
    d: int, length: int, prime: int, precision: int
) -> dict[str, int | None]:
    rows, target, modulus = endpoint_system(d, length, prime, precision)
    exponents, target_values = local_diagonalize(
        rows, target, prime, precision, modulus
    )
    defects = [
        exponents[i] - min(exponents[i], target_values[i])
        for i in range(length)
    ]
    failure_layers = [
        target_values[i] + 1
        for i in range(length)
        if target_values[i] < exponents[i]
    ]
    return {
        "top_exponent": max(exponents),
        "target_order_exponent": max(defects),
        "first_failure_layer": min(failure_layers) if failure_layers else None,
    }


def factorial_valuation(n: int, prime: int) -> int:
    answer = 0
    power = prime
    while power <= n:
        answer += n // power
        power *= prime
    return answer


def audit() -> None:
    # (d,T,p,precision,top e_p,v_p(c),first failed lift)
    cases = [
        (4, 21, 3, 8, 2, 1, 2),
        (5, 28, 3, 8, 3, 1, 3),
        (6, 37, 3, 8, 3, 1, 3),
        (7, 46, 3, 8, 3, 1, 3),
        (8, 66, 5, 6, 2, 1, 2),
        (9, 92, 7, 6, 2, 1, 2),
    ]
    for d, length, prime, precision, top, order, layer in cases:
        before = local_report(d, length - 1, prime, precision)
        assert before["target_order_exponent"] == 0
        report = local_report(d, length, prime, precision)
        assert report == {
            "top_exponent": top,
            "target_order_exponent": order,
            "first_failure_layer": layer,
        }
        # At each first obstruction the top Smith exponent exceeds the
        # factorial depth by exactly one.
        assert top == factorial_valuation(d + 1, prime) + 1


def audit_extended() -> None:
    # A later 3-primary obstruction for d=9 is much deeper.  The target
    # survives thirteen lifts and fails on the fourteenth.
    before = local_report(9, 96, 3, 20)
    assert before["target_order_exponent"] == 0
    report = local_report(9, 97, 3, 20)
    assert report == {
        "top_exponent": 15,
        "target_order_exponent": 2,
        "first_failure_layer": 14,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--extended", action="store_true")
    args = parser.parse_args()
    audit()
    if args.extended:
        audit_extended()
    print(
        "PASS: local DVR elimination reproduces the first certified "
        "Bockstein failures and their factorial depths"
    )


if __name__ == "__main__":
    main()

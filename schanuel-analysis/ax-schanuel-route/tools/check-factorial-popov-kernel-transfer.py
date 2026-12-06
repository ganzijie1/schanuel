#!/usr/bin/env python3
"""Exact audits for Note 1832.

The script distinguishes three lattices:

* the raw endpoint kernel, for columns j_T(U^i V^j);
* the normalized kernel, after division by i!j!;
* the generally nonsaturated raw-kernel sublattice obtained by pulling a
  normalized saturated basis back through the factorial diagonal.

No LLL or floating-point calculation is used.
"""

from __future__ import annotations

import math
from math import comb

from flint import fmpz_mat


def egf_convolution(a: list[int], b: list[int], length: int) -> list[int]:
    return [
        sum(comb(n, k) * a[k] * b[n - k] for k in range(n + 1))
        for n in range(length)
    ]


def egf_power(a: list[int], exponent: int, length: int) -> list[int]:
    answer = [1] + [0] * (length - 1)
    for _ in range(exponent):
        answer = egf_convolution(answer, a, length)
    return answer


def endpoint_matrix(side: int, truncation: int) -> fmpz_mat:
    u = [0] + [2**n for n in range(1, truncation)]
    v = [0] + [math.factorial(n - 1) for n in range(1, truncation)]
    upowers = [egf_power(u, i, truncation) for i in range(side)]
    vpowers = [egf_power(v, j, truncation) for j in range(side)]
    columns = [
        egf_convolution(upowers[i], vpowers[j], truncation)
        for i in range(side)
        for j in range(side)
    ]
    return fmpz_mat(
        truncation,
        side * side,
        [columns[c][r] for r in range(truncation) for c in range(side * side)],
    )


def factorial_weights(side: int) -> list[int]:
    return [
        math.factorial(i) * math.factorial(j)
        for i in range(side)
        for j in range(side)
    ]


def normalized_matrix(raw: fmpz_mat, side: int) -> fmpz_mat:
    weights = factorial_weights(side)
    rows, columns = raw.nrows(), raw.ncols()
    assert columns == side * side
    assert all(int(raw[i, j]) % weights[j] == 0 for i in range(rows) for j in range(columns))
    return fmpz_mat(
        rows,
        columns,
        [int(raw[i, j]) // weights[j] for i in range(rows) for j in range(columns)],
    )


def saturated_kernel(matrix: fmpz_mat) -> fmpz_mat:
    """Rows of a saturated Z-kernel, obtained from H=U A^T."""
    rows, columns = matrix.nrows(), matrix.ncols()
    hermite, transform = matrix.transpose().hnf(transform=True)
    assert hermite.rank() == rows
    kernel = fmpz_mat(
        columns - rows,
        columns,
        [transform[i, j] for i in range(rows, columns) for j in range(columns)],
    )
    assert (matrix * kernel.transpose()).is_zero()
    return kernel


def pullback(normalized_kernel: fmpz_mat, side: int) -> tuple[fmpz_mat, int]:
    """Pull back after multiplying by lcm(i!j!)=((D-1)!)^2."""
    weights = factorial_weights(side)
    common = math.factorial(side - 1) ** 2
    assert all(common % weight == 0 for weight in weights)
    rows, columns = normalized_kernel.nrows(), normalized_kernel.ncols()
    return (
        fmpz_mat(
            rows,
            columns,
            [
                common * int(normalized_kernel[i, j]) // weights[j]
                for i in range(rows)
                for j in range(columns)
            ],
        ),
        common,
    )


def lattice_index(subbasis: fmpz_mat, fullbasis: fmpz_mat) -> int:
    """Index from the ratio of Gram determinants for equal-rank lattices."""
    numerator = int((subbasis * subbasis.transpose()).det())
    denominator = int((fullbasis * fullbasis.transpose()).det())
    assert numerator % denominator == 0
    square = numerator // denominator
    answer = math.isqrt(square)
    assert answer * answer == square
    return answer


def primitive_rank_one_height(kernel: fmpz_mat) -> int:
    assert kernel.nrows() == 1
    values = [int(kernel[0, j]) for j in range(kernel.ncols())]
    divisor = math.gcd(*values)
    values = [value // divisor for value in values]
    return max(abs(value) for value in values)


def main() -> None:
    # The diagonal pullback always gives q independent raw-kernel vectors,
    # with coefficient inflation at most ((D-1)!)^2.
    expected_indices = {(3, 4): 32, (3, 6): 4, (4, 8): 104_976}
    for (side, truncation), wanted_index in expected_indices.items():
        raw = endpoint_matrix(side, truncation)
        normalized = normalized_matrix(raw, side)
        raw_kernel = saturated_kernel(raw)
        normalized_kernel = saturated_kernel(normalized)
        transferred, common = pullback(normalized_kernel, side)
        assert transferred.rank() == side * side - truncation
        assert (raw * transferred.transpose()).is_zero()
        assert max(abs(int(x)) for x in transferred.entries()) <= common * max(
            abs(int(x)) for x in normalized_kernel.entries()
        )
        # The warning from Note 1710 is real: this family is not saturated.
        assert lattice_index(transferred, raw_kernel) == wanted_index

    # Rank-one cases give exact last successive minima, with no reduction
    # heuristic.  The D=4 normalized kernel already exceeds the analytic
    # threshold 2 log(1+sqrt(2)) by a wide margin.
    expected = {
        (3, 8): (774_828, 531_672),
        (4, 15): (
            78_736_357_725_993_496_293_070_977_871_200,
            11_442_926_560_253_586_655_955_508_398_432,
        ),
    }
    threshold = 2 * math.log(1 + math.sqrt(2))
    for (side, truncation), (raw_height, normalized_height) in expected.items():
        raw = endpoint_matrix(side, truncation)
        normalized = normalized_matrix(raw, side)
        assert primitive_rank_one_height(saturated_kernel(raw)) == raw_height
        assert primitive_rank_one_height(saturated_kernel(normalized)) == normalized_height
    assert math.log(expected[(4, 15)][1]) / 15 > threshold

    print(
        "PASS: factorial pullback, nonsaturation indices, and exact rank-one "
        "raw/normalized kernel heights"
    )


if __name__ == "__main__":
    main()

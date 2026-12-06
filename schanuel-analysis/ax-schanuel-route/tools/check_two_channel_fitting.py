"""Exact regressions for Note 765's two-channel Fitting distinction."""

from itertools import combinations
from math import gcd

import sympy as sp


def minor_gcd(matrix: sp.Matrix, size: int) -> int:
    values = []
    for rows in combinations(range(matrix.rows), size):
        for cols in combinations(range(matrix.cols), size):
            value = abs(int(matrix.extract(rows, cols).det()))
            if value:
                values.append(value)
    answer = 0
    for value in values:
        answer = gcd(answer, value)
    return answer


def main() -> None:
    s_a = sp.diag(4, 6)
    s_b = sp.diag(10, 9)
    separated = sp.diag(4, 6, 10, 9)
    stacked = s_a.col_join(s_b)

    assert separated.det() == s_a.det() * s_b.det() == 2160
    assert stacked.rank() == 2 < stacked.rows
    assert minor_gcd(stacked, 2) == gcd(abs(int(s_a.det())), abs(int(s_b.det()))) == 6

    rank_one = sp.Matrix([[12], [18]])
    assert minor_gcd(rank_one, 1) == 6

    # A mixed row can reduce the torsion below the gcd of the two pure
    # determinants, as predicted by the partial-minor statement.
    mixed = sp.Matrix([[12], [18], [5]])
    assert minor_gcd(mixed, 1) == 1

    print("Two-channel Fitting regressions: accepted")


if __name__ == "__main__":
    main()

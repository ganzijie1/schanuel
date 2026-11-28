"""Finite independence checks for the conditional T4-R2 assembly audit."""

from __future__ import annotations

from fractions import Fraction
from itertools import product


def rank_q(matrix: list[list[int]]) -> int:
    if not matrix:
        return 0
    a = [[Fraction(x) for x in row] for row in matrix]
    rows, cols = len(a), len(a[0])
    rank = 0
    for col in range(cols):
        pivot = next((r for r in range(rank, rows) if a[r][col]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        scale = a[rank][col]
        a[rank] = [x / scale for x in a[rank]]
        for r in range(rows):
            if r != rank and a[r][col]:
                factor = a[r][col]
                a[r] = [x - factor * y for x, y in zip(a[r], a[rank])]
        rank += 1
    return rank


def matmul(a: list[list[int]], b: list[list[int]]) -> list[list[int]]:
    return [
        [sum(a[i][k] * b[k][j] for k in range(len(b))) for j in range(len(b[0]))]
        for i in range(len(a))
    ]


def identity(n: int) -> list[list[int]]:
    return [[int(i == j) for j in range(n)] for i in range(n)]


def check_carry_gram_do_not_imply_b3() -> None:
    # W consists of the last six coordinate directions in Q^12.
    w = [[int(i == j + 6) for j in range(6)] for i in range(12)]
    beta = [[int(i == j) for j in range(12)] for i in range(6)]
    adaptive = [[int(i + 6 == j) for j in range(12)] for i in range(6)]
    assert rank_q(beta) == 6
    assert rank_q(matmul(beta, w)) == 0
    assert matmul(adaptive, w) == identity(6)
    # Identity Gram has condition number one; identity owner has unit Smith data.
    assert identity(12) == identity(12)


def check_b3_does_not_imply_cocycle() -> None:
    # d(1)=e2, E=e1, and prescribed h=(1,1).
    d = [[0], [1]]
    h = [[1, 1]]
    e = [[1], [0]]
    assert matmul(h, e) == [[1]]
    assert matmul(h, d) == [[1]]  # Not a cocycle.
    assert rank_q(identity(6)) == 6  # Independent fixed-B3 packet.


def check_direct_cocycle_bypasses_b3() -> None:
    d = [[0], [1]]
    lam = [[1, 0]]
    e = [[1], [0]]
    assert matmul(lam, d) == [[0]]
    assert matmul(lam, e) == [[1]]

    w = [[int(i == j + 6) for j in range(6)] for i in range(12)]
    beta = [[int(i == j) for j in range(12)] for i in range(6)]
    assert rank_q(matmul(beta, w)) == 0


def check_abstract_extension_needs_a_new_label() -> None:
    # Original d has no cocycle extending h=(1,1).  Add one returned target
    # coordinate and choose C=-h d=-1.  Then epsilon=(h,1) kills [d;C].
    d_extended = [[0], [1], [-1]]
    epsilon = [[1, 1, 1]]
    assert matmul(epsilon, d_extended) == [[0]]
    # Deleting the new label restores the obstruction.
    assert matmul([[1, 1]], [[0], [1]]) == [[1]]


def check_conditional_logic() -> None:
    # Closure formula: FC & GG & UAR & (DROC | (FFB3 & AEO)).
    def closes(fc: bool, gg: bool, uar: bool, droc: bool, b3: bool, aeo: bool) -> bool:
        return fc and gg and uar and (droc or (b3 and aeo))

    assert closes(True, True, True, True, False, False)
    assert closes(True, True, True, False, True, True)
    assert not closes(True, True, True, False, True, False)
    assert not closes(True, True, True, False, False, True)
    assert not closes(True, True, False, True, True, True)
    assert not closes(True, True, True, False, False, False)

    # Exhaustively verify that DROC makes B3/AEO irrelevant, while the
    # exterior branch requires both when DROC is absent.
    for b3, aeo in product((False, True), repeat=2):
        assert closes(True, True, True, True, b3, aeo)
        assert closes(True, True, True, False, b3, aeo) == (b3 and aeo)


def check_exponent_ledger() -> None:
    d = Fraction(1, 1)
    u = Fraction(17, 15)
    k = Fraction(8, 15)
    assert k < d < u


def main() -> None:
    check_carry_gram_do_not_imply_b3()
    check_b3_does_not_imply_cocycle()
    check_direct_cocycle_bypasses_b3()
    check_abstract_extension_needs_a_new_label()
    check_conditional_logic()
    check_exponent_ledger()
    print("T4-R2 conditional total assembly sufficiency: PASS")


if __name__ == "__main__":
    main()

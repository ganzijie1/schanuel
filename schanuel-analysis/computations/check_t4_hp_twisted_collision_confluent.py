"""Checks H_p collision multiplicity and the confluent binomial lift."""

from __future__ import annotations

from math import comb, prod
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-HP-TWISTED-COLLISION-CONFLUENT-AUDIT.md"


def require_markers() -> None:
    text = REPORT.read_text(encoding="utf-8")
    markers = (
        "NAIVE_FIRST_HP_LIFT_FULL_RANK:                    FALSE_COLLISION_GROUPS",
        "FIRST_LIFT_COLLISION_RANK:                        ONE",
        "CONFLUENT_BINOMIAL_VANDERMONDE:                   PROVED",
        "DYADIC_WEIGHTED_COLLISION_CHARGE:                 O(q_b^2)_PROVED",
        "EXTERNAL_HP_SYMBOL_TRANSVERSALITY:                OPEN",
        "FULL_HIGHER_P_POWER_BLOCK_EXCESS_O_q2:            OPEN",
        "SCHANUEL_PROVED:                                   FALSE",
    )
    for marker in markers:
        assert marker in text, marker


def operator_matrices(m: int, b_degree: int) -> tuple[sp.Matrix, sp.Matrix, sp.Matrix]:
    size = m * (b_degree + 1)
    partial = sp.zeros(size)
    euler = sp.zeros(size)
    for j in range(b_degree + 1):
        for i in range(m):
            column = j * m + i
            euler[column, column] = j
            if i:
                partial[j * m + i - 1, column] = i
    evaluation = sp.zeros(1, size)
    for j in range(b_degree + 1):
        evaluation[0, j * m] = 1
    return partial, euler, evaluation


def check_exact_confluent_expansion() -> None:
    m, b_degree, p = 3, 4, 5
    partial, euler, evaluation = operator_matrices(m, b_degree)
    d_operator = partial + euler
    numerator = d_operator**p - euler
    assert all(int(entry) % p == 0 for entry in numerator)
    h_operator = numerator.applyfunc(lambda entry: int(entry) // p)

    h_value = 15
    levels = (1, 2, 3)
    first_symbols = []
    for k in levels:
        a = h_value - k * p
        defect = d_operator**h_value - d_operator**a * euler**k
        expansion = sp.zeros(d_operator.rows)
        for r in range(1, k + 1):
            expansion += (
                p**r
                * comb(k, r)
                * d_operator**a
                * euler ** (k - r)
                * h_operator**r
            )
        assert defect == expansion
        first_symbols.append(
            (k * evaluation * d_operator ** (h_value - p) * h_operator) % p
        )

    # All first symbols are scalar multiples of one common vector.
    common = first_symbols[0]
    assert common != sp.zeros(1, common.cols)
    for k, symbol in zip(levels, first_symbols):
        assert symbol == (k * common) % p


def binomial_determinant(levels: tuple[int, ...]) -> int:
    size = len(levels)
    matrix = sp.Matrix(
        [[comb(k, r) for r in range(1, size + 1)] for k in levels]
    )
    expected = (
        prod(levels)
        * prod(levels[j] - levels[i] for i in range(size) for j in range(i + 1, size))
        // prod(sp.factorial(r) for r in range(1, size + 1))
    )
    assert matrix.det() == expected
    return int(matrix.det())


def check_binomial_vandermonde() -> None:
    for levels in ((1,), (1, 2), (1, 2, 3), (2, 4, 5), (1, 3, 4, 6)):
        determinant = binomial_determinant(levels)
        prime = 7 if max(levels) < 7 else 11
        assert determinant % prime != 0


def collision_pair_count(lengths: dict[int, int], prime: int) -> int:
    rows = [
        (k, a, k * prime + a)
        for k, length in lengths.items()
        for a in range(length)
    ]
    by_h: dict[int, int] = {}
    for _, _, h_value in rows:
        by_h[h_value] = by_h.get(h_value, 0) + 1
    multiplicity_count = sum(s * (s - 1) // 2 for s in by_h.values())
    direct_count = sum(
        1
        for i, (k, a, _) in enumerate(rows)
        for l, b, _ in rows[i + 1 :]
        if k != l and a - b == (l - k) * prime
    )
    assert multiplicity_count == direct_count
    return direct_count


def check_finite_dyadic_pair_budget() -> None:
    lengths = {k: 24 // k for k in range(2, 4)}
    total_rows = sum(lengths.values())
    weighted = 0.0
    for prime in (2, 3, 5, 7, 11):
        weighted += collision_pair_count(lengths, prime) * float(sp.log(prime))
    assert weighted < total_rows**2

    # Incremental collision charge against all earlier levels.
    all_lengths = {k: 80 // k for k in range(1, 8)}
    current_levels = set(range(4, 8))
    rows = [
        (k, a)
        for k, length in all_lengths.items()
        for a in range(length)
    ]
    incremental = 0.0
    for prime in (2, 3, 5, 7, 11, 13, 17, 19):
        incremental_pairs = sum(
            1
            for i, (k, a) in enumerate(rows)
            for l, b in rows[i + 1 :]
            if (k in current_levels or l in current_levels)
            and k != l
            and k * prime + a == l * prime + b
        )
        incremental += incremental_pairs * float(sp.log(prime))
    current_rows = sum(all_lengths[k] for k in current_levels)
    assert incremental < current_rows**2

    lengths = {k: 80 // k for k in range(4, 8)}
    total_rows = sum(lengths.values())
    weighted = 0.0
    for prime in (2, 3, 5, 7, 11, 13, 17, 19):
        weighted += collision_pair_count(lengths, prime) * float(sp.log(prime))
    assert weighted < total_rows**2


def main() -> None:
    require_markers()
    check_exact_confluent_expansion()
    check_binomial_vandermonde()
    check_finite_dyadic_pair_budget()
    print("PASS: H_p collision and confluent lift verified")


if __name__ == "__main__":
    main()

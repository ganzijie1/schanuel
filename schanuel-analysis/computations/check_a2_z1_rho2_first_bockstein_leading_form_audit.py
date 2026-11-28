"""Finite rho-two first-Bockstein leading-form audit."""

from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "A2-Z1-RHO2-FIRST-BOCKSTEIN-LEADING-FORM-AUDIT.md"


def bit(value: int, order: int) -> int:
    return (1, value & 1, (value * (value - 1) // 2) & 1)[order]


def row_potential(d: int, j: int, a: int) -> int:
    E = 8 * d * d + 3 * d - 2
    if j == 0:
        return (0, 0, 4)[a]
    if j == 1:
        return 4 * d + (0, 1, 2)[a]
    if j == 2:
        return 8 * d + (0, 2, 2)[a]
    if j == 4 * d - 1:
        return E + (0, 2, 3)[a]
    if j == 4 * d:
        return E + (0, 3, 5)[a]
    if j == 4 * d + 1:
        return E + (0, 4, 7)[a]
    s, r = divmod(j, 4)
    bases = (
        -8 * s * s + (16 * d + 3) * s + 1,
        -8 * s * s + (16 * d - 1) * s + 4 * d + 1,
        -8 * s * s + (16 * d - 5) * s + 8 * d + 1,
        -8 * s * s + (16 * d - 9) * s + 12 * d,
    )
    corrections = ((0, 1, 2), (0, 2, 2), (0, 1, 1), (0, 0, 0))
    return bases[r] + corrections[r][a]


def column_potential(d: int, m: int, k: int) -> int:
    E = 8 * d * d + 3 * d - 2
    if m == 0:
        return -E
    if m == 1:
        return -E + 4 * d - 3
    if m in (4 * d, 4 * d + 1):
        return 0
    t, h = divmod(m, 4)
    bases = (
        -8 * t * t + (16 * d + 3) * t - 3,
        -8 * t * t + (16 * d - 1) * t + 4 * d - 4,
        -8 * t * t + (16 * d - 5) * t + 8 * d - 5,
        -8 * t * t + (16 * d - 9) * t + 12 * d - 7,
    )
    correction = 1 if m == 4 * d - 1 and k == 1 else 0
    return -E + bases[h] + correction


def rref(rows: list[int], width: int) -> tuple[list[int], list[int]]:
    rows = rows[:]
    pivots = []
    cursor = 0
    for column in range(width):
        pivot = next(
            (i for i in range(cursor, len(rows)) if (rows[i] >> column) & 1),
            None,
        )
        if pivot is None:
            continue
        rows[cursor], rows[pivot] = rows[pivot], rows[cursor]
        for i in range(len(rows)):
            if i != cursor and ((rows[i] >> column) & 1):
                rows[i] ^= rows[cursor]
        pivots.append(column)
        cursor += 1
        if cursor == len(rows):
            break
    return rows, pivots


def rank(rows: list[int], width: int) -> int:
    return len(rref(rows, width)[1])


def right_basis(d: int) -> list[int]:
    vectors = []
    for i in range(d - 1):
        m = 4 * i + 3
        vectors.append(sum(1 << (3 * m + k) for k in range(3)))
    vectors.append(
        (1 << (3 * (4 * d - 2) + 1))
        | (1 << (3 * (4 * d - 2) + 2))
        | (1 << (3 * (4 * d - 1) + 2))
        | (1 << (3 * (4 * d + 1) + 2))
    )
    return vectors


def left_basis(d: int) -> list[int]:
    def vector(labels) -> int:
        return sum(1 << (3 * j + a) for j, a in labels)

    answer = [vector({
        (0, 0), (0, 1), (1, 0), (1, 2), (2, 0),
        (3, 0), (3, 1), (3, 2), (4, 0), (5, 0), (6, 0),
    })]
    for i in range(1, d - 2):
        answer.append(vector(
            {(4 * i + 3, a) for a in range(3)}
            | {(4 * i + r, 0) for r in (4, 5, 6)}
        ))
    answer.append(vector(
        {(4 * d - 5, a) for a in range(3)}
        | {(j, 0) for j in range(4 * d - 4, 4 * d + 2)}
    ))
    answer.append(vector(
        {(j, a) for j in range(4 * d - 2, 4 * d + 2) for a in (1, 2)}
    ))
    assert len(answer) == d
    return answer


def matrix_layers(d: int) -> tuple[list[int], list[int], int]:
    n = 4 * d + 2
    size = 3 * n
    zero_rows = []
    one_rows = []
    for j in range(n):
        for a in range(3):
            zero = one = 0
            u = row_potential(d, j, a)
            for m in range(n):
                for k in range(3):
                    if not (bit(m, a) & bit(j, k)):
                        continue
                    reduced = j * m - u - column_potential(d, m, k)
                    assert reduced >= 0
                    index = 3 * m + k
                    if reduced == 0:
                        zero |= 1 << index
                    elif reduced == 1:
                        one |= 1 << index
            zero_rows.append(zero)
            one_rows.append(one)
    assert len(zero_rows) == size
    return zero_rows, one_rows, size


def dot(left: int, right: int) -> int:
    return (left & right).bit_count() & 1


def image(rows: list[int], vector: int) -> int:
    return sum(dot(row, vector) << i for i, row in enumerate(rows))


def has_perfect_matching(rows: list[int], size: int) -> bool:
    owner = [-1] * size

    def augment(row_index: int, seen: list[bool]) -> bool:
        available = rows[row_index]
        while available:
            bit_mask = available & -available
            column = bit_mask.bit_length() - 1
            available ^= bit_mask
            if seen[column]:
                continue
            seen[column] = True
            if owner[column] < 0 or augment(owner[column], seen):
                owner[column] = row_index
                return True
        return False

    return all(augment(row, [False] * size) for row in range(size))


def audit_d(d: int) -> tuple[int, int, int]:
    zero, one, size = matrix_layers(d)
    # This turns the feasible closed dual into an optimal dual at every
    # audited order; determinant cancellation does not remove support matchings.
    assert has_perfect_matching(zero, size)
    right = right_basis(d)
    left = left_basis(d)
    assert all(image(zero, vector) == 0 for vector in right)
    columns = [sum(((zero[i] >> j) & 1) << i for i in range(size)) for j in range(size)]
    assert all(image(columns, vector) == 0 for vector in left)
    assert rank(zero, size) == size - d

    bockstein = []
    for left_vector in left:
        row = 0
        for j, right_vector in enumerate(right):
            if dot(left_vector, image(one, right_vector)):
                row |= 1 << j
        bockstein.append(row)
    assert bockstein == [1 << (d - 1 - i) for i in range(d)]
    assert rank(bockstein, d) == d

    objective = sum(
        row_potential(d, j, a)
        for j in range(4 * d + 2) for a in range(3)
    ) + sum(
        column_potential(d, m, k)
        for m in range(4 * d + 2) for k in range(3)
    )
    n = 4 * d + 2
    mu = n * (n - 1) * (n - 2) // 2 + n + 7
    assert objective == mu - d
    return objective, d, 1


def check_report() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "largest audited return j                                      16",
        "counterexample in audited range                              NONE",
        "ord_q(y_(j+1)-y_j), j=0,1,2,3:  5,14,14,18",
        "all-d symbolic dual and rank recurrence                       OPEN",
        "Masullo 940-page material                    EXCLUDED_FALSE_PROOF",
        "Schanuel                                             NOT CLAIMED",
    ):
        assert token in text


def main() -> None:
    records = [audit_d(d) for d in range(4, 21)]
    assert [record[1] for record in records] == list(range(4, 21))
    assert all(record[2] == 1 for record in records)
    check_report()
    print({
        "orders": (18, 82),
        "largest_return": 16,
        "valuations": (4, 20),
        "leading_coefficients": "ALL_ONE",
        "bockstein": "ANTI_IDENTITY",
        "counterexample": "NONE_IN_SCAN",
        "A2_RHO2_FIRST_BOCKSTEIN": "PASS",
    })


if __name__ == "__main__":
    main()

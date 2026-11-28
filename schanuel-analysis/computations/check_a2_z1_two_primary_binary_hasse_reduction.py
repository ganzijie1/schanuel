"""Low-memory checks for the binary double-Hasse reduction.

Bounded ranks and determinant orders are finite evidence only.  The exact
row/column normalization and the n=5 kernel are symbolic identities.
"""

from __future__ import annotations

from pathlib import Path

import sympy as sp
from sympy.polys.matrices import DomainMatrix


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "A2-Z1-TWO-PRIMARY-BINARY-HASSE-REDUCTION.md"
q = sp.symbols("q")


def b(value: int, order: int) -> int:
    return (1, value, value * (value - 1) // 2)[order]


def hasse_rows(n: int):
    return [
        [
            q ** (j * m) * b(m, a) * b(j, k)
            for m in range(n)
            for k in range(3)
        ]
        for j in range(n)
        for a in range(3)
    ]


def original_rows(n: int):
    return [
        [
            q ** (j * m) * m**a * j**k
            for m in range(n)
            for k in range(3)
        ]
        for j in range(n)
        for a in range(3)
    ]


def determinant_polynomial(rows, modulus=None) -> sp.Poly:
    size = len(rows)
    if modulus == 2:
        ring = sp.GF(2).poly_ring(q)
        domain_rows = [
            [ring.from_sympy(entry) for entry in row] for row in rows
        ]
        determinant = DomainMatrix(
            domain_rows, (size, size), ring
        ).det()
        return sp.Poly(ring.to_sympy(determinant), q, modulus=2)
    matrix = DomainMatrix.from_list_sympy(size, size, rows)
    return sp.Poly(matrix.det().as_expr(), q)


def q_order(poly: sp.Poly) -> int:
    assert not poly.is_zero
    return min(monomial[0] for monomial, _ in poly.terms())


def v2(value: int) -> int:
    value = abs(value)
    answer = 0
    while value and value % 2 == 0:
        answer += 1
        value //= 2
    return answer


def check_exact_normalization() -> None:
    # Entrywise form of the integral operations proving D_n=2^(2n)H_n.
    for j in range(8):
        for m in range(8):
            assert m * m - m == 2 * b(m, 2)
            assert j * j - j == 2 * b(j, 2)

    # A determinant-level regression catches ordering/sign mistakes.
    for n in (2, 3, 4):
        original = determinant_polynomial(original_rows(n))
        hasse = determinant_polynomial(hasse_rows(n))
        assert original == hasse.mul_ground(2 ** (2 * n))


def check_binary_orders() -> None:
    expected = {3: 9, 4: 22, 6: 72, 7: 119, 8: 183, 9: 268}
    for n in range(3, 10):
        binary = determinant_polynomial(hasse_rows(n), modulus=2)
        if n == 5:
            assert binary.is_zero
        else:
            assert q_order(binary) == expected[n]
            if n >= 7:
                assert q_order(binary) == n * (n - 1) * (n - 2) // 2 + n + 7


def check_n5_kernel_and_second_page() -> None:
    rows = hasse_rows(5)
    # Sparse kernel (2.2), with columns indexed by (m,k).
    vector = [sp.Poly(0, q, modulus=2) for _ in range(15)]
    vector[1] = sp.Poly(q**8, q, modulus=2)
    vector[2] = sp.Poly(q**8 * (q**4 + 1), q, modulus=2)
    vector[13] = sp.Poly(q**4, q, modulus=2)
    vector[14] = sp.Poly(q**4 + 1, q, modulus=2)
    for row in rows:
        total = sp.Poly(0, q, modulus=2)
        for entry, coordinate in zip(row, vector):
            total += sp.Poly(entry, q, modulus=2) * coordinate
        assert total.is_zero

    field = sp.GF(2).frac_field(q)
    field_rows = [
        [field.from_sympy(entry) for entry in row] for row in rows
    ]
    assert DomainMatrix(field_rows, (15, 15), field).rank() == 14

    integral = determinant_polynomial(rows)
    content = abs(int(integral.content()))
    order = q_order(integral)
    lowest = int(dict(integral.terms())[(order,)])
    assert order == 43
    assert v2(content) == 3
    assert v2(lowest) == 3
    assert (lowest // content) % 2 == 1


def check_n7_tropical_cancellation() -> None:
    # Primal matching: entry r is the column assigned to row r.
    permutation = [
        12, 15, 18, 13, 16, 19, 14, 17, 20, 10, 11, 9,
        0, 3, 6, 1, 4, 7, 2, 5, 8,
    ]
    row_potential = [
        0, 0, 0, 1, 3, 3, 5, 6, 6, 9, 9, 9,
        9, 10, 11, 9, 11, 13, 9, 12, 15,
    ]
    column_potential = [
        -9, -9, -9, -6, -6, -6, -3, -3, -3, 0, 0, 0,
        0, 3, 3, 0, 2, 4, 0, 3, 6,
    ]
    assert sorted(permutation) == list(range(21))

    primal_cost = 0
    for row, column in enumerate(permutation):
        j, a = divmod(row, 3)
        m, k = divmod(column, 3)
        assert (b(m, a) * b(j, k)) % 2 == 1
        primal_cost += j * m
    assert primal_cost == 117

    for row in range(21):
        j, a = divmod(row, 3)
        for column in range(21):
            m, k = divmod(column, 3)
            if (b(m, a) * b(j, k)) % 2:
                assert row_potential[row] + column_potential[column] <= j * m
    assert sum(row_potential) + sum(column_potential) == 117

    # Strong duality makes 117 the exact assignment minimum, while the
    # exact determinant starts at 119: all minimum terms cancel modulo two.
    binary = determinant_polynomial(hasse_rows(7), modulus=2)
    assert q_order(binary) == 119


# Fixed irreducible polynomial
# x^31+x^27+x^24+x^22+x^16+x^15+x^11+x^9+x^8+x^7+x^4+x^3+x^2+x+1.
GF31_MODULUS = (
    (1 << 31)
    | (1 << 27)
    | (1 << 24)
    | (1 << 22)
    | (1 << 16)
    | (1 << 15)
    | (1 << 11)
    | (1 << 9)
    | (1 << 8)
    | (1 << 7)
    | (1 << 4)
    | (1 << 3)
    | (1 << 2)
    | (1 << 1)
    | 1
)
GF31_MASK = (1 << 31) - 1


def gf31_mul(left: int, right: int) -> int:
    answer = 0
    while right:
        if right & 1:
            answer ^= left
        right >>= 1
        left <<= 1
        if left >> 31:
            left ^= GF31_MODULUS
    return answer & GF31_MASK


def gf31_pow(value: int, exponent: int) -> int:
    answer = 1
    while exponent:
        if exponent & 1:
            answer = gf31_mul(answer, value)
        value = gf31_mul(value, value)
        exponent >>= 1
    return answer


def finite_field_rank(n: int) -> int:
    powers = [1]
    for _ in range((n - 1) ** 2):
        powers.append(gf31_mul(powers[-1], 2))
    matrix = []
    for j in range(n):
        jbits = (1, j & 1, (j * (j - 1) // 2) & 1)
        for a in range(3):
            row = []
            for m in range(n):
                mbits = (1, m & 1, (m * (m - 1) // 2) & 1)
                for k in range(3):
                    row.append(powers[j * m] if mbits[a] & jbits[k] else 0)
            matrix.append(row)

    rank = 0
    size = 3 * n
    for column in range(size):
        pivot = next(
            (row for row in range(rank, size) if matrix[row][column]), None
        )
        if pivot is None:
            continue
        matrix[rank], matrix[pivot] = matrix[pivot], matrix[rank]
        inverse = gf31_pow(matrix[rank][column], (1 << 31) - 2)
        matrix[rank] = [gf31_mul(inverse, entry) for entry in matrix[rank]]
        # Echelon form is enough for rank; eliminating only below halves work.
        for row in range(rank + 1, size):
            multiplier = matrix[row][column]
            if multiplier:
                matrix[row] = [
                    left ^ gf31_mul(multiplier, right)
                    for left, right in zip(matrix[row], matrix[rank])
                ]
        rank += 1
        if rank == size:
            break
    return rank


def check_bounded_generic_ranks() -> None:
    # Finite evidence only.  Exact F_2(q) rank at n=5 was checked above.
    for n in range(3, 21):
        rank = finite_field_rank(n)
        assert rank == 3 * n - (1 if n == 5 else 0)


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "D_n(q)=2^(2n) H_n(q)",
        "BinaryDoubleHasseStrictness(n)",
        "n=5 explicit one-dimensional binary kernel       PROVED",
        "BinaryDoubleHasseStrictness for every n          OPEN",
        "TwoPrimaryPrimitiveContent for every n>=3        OPEN",
        "Schanuel                                          NOT CLAIMED",
    ):
        assert token in text


def main() -> None:
    check_exact_normalization()
    check_binary_orders()
    check_n5_kernel_and_second_page()
    check_n7_tropical_cancellation()
    check_bounded_generic_ranks()
    check_report_contract()
    print(
        "A2 binary-Hasse reduction passed: 2^(2n) extraction and n=5 "
        "second page are exact; all-order initial-form strictness remains open."
    )


if __name__ == "__main__":
    main()

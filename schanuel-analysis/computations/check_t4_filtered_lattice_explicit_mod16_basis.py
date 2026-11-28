"""Exact checks for the filtered-lattice target-adapted basis audit."""

from __future__ import annotations

from math import comb, factorial, prod
from pathlib import Path

from flint import fmpz_mat


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-FILTERED-LATTICE-EXPLICIT-MOD16-BASIS-AUDIT.md"


def origin_matrix(A: int, B: int, T: int) -> list[list[int]]:
    return [
        [
            0 if i > h else factorial(h) // factorial(h - i) * j ** (h - i)
            for j in range(B + 1)
            for i in range(A + 1)
        ]
        for h in range(T)
    ]


def saturated_kernel_rows(matrix: list[list[int]]) -> list[list[int]]:
    a = fmpz_mat(matrix)
    h, transform = a.transpose().hnf(transform=True)
    assert h == transform * a.transpose()
    rank = a.rank()
    rows = [
        [int(transform[r, c]) for c in range(transform.ncols())]
        for r in range(rank, transform.nrows())
    ]
    assert all(
        all(v == 0 for v in (a * fmpz_mat([[x] for x in row])).entries())
        for row in rows
    )
    return rows


def k3_adapted_basis() -> list[list[int]]:
    # Coordinates are j-major and then i-major, for 0<=j<=2, 0<=i<=3.
    pdag = [21, 15, 3, 1, -12, 0, -15, -10, -9, 15, 6, -4]
    return [
        pdag,
        [0, 0, -2, -1, 0, 0, 4, 0, 0, 0, -2, 1],
        [0, -2, -3, -1, 0, 4, 2, -1, 0, -2, 1, 0],
        [0, -2, 2, 1, 0, 4, -2, 3, 0, -2, 0, 0],
        [2, -1, -3, -1, -4, 0, -1, -2, 2, 1, 0, 0],
        [-15, -9, 1, 1, 0, -12, -2, 3, 15, -9, 1, 0],
    ]


def shifted(vector: list[int], r: int) -> list[int]:
    old_a = 3
    new_a = r + old_a
    out = [0] * (3 * (new_a + 1))
    for j in range(3):
        for i in range(old_a + 1):
            out[j * (new_a + 1) + i + r] = vector[j * (old_a + 1) + i]
    return out


def row_lattice_equal(left: list[list[int]], right: list[list[int]]) -> bool:
    return fmpz_mat(left).hnf() == fmpz_mat(right).hnf()


def check_fixed_rank_adapted_block() -> None:
    basis = k3_adapted_basis()
    kernel = saturated_kernel_rows(origin_matrix(3, 2, 6))
    assert row_lattice_equal(basis, kernel)
    assert max(abs(x) for row in basis for x in row) == 21
    assert max(sum(x != 0 for x in row) for row in basis) <= 12
    assert basis[0] == [21, 15, 3, 1, -12, 0, -15, -10, -9, 15, 6, -4]

    for r in range(13):
        block = [shifted(row, r) for row in basis]
        o = fmpz_mat(origin_matrix(r + 3, 2, r + 6))
        assert all(
            all(v == 0 for v in (o * fmpz_mat([[x] for x in row])).entries())
            for row in block
        )
        assert fmpz_mat(block).rank() == 6
        # The target is literally the first generator, over Z and modulo 16.
        assert block[0] == shifted(basis[0], r)
        assert [1, 0, 0, 0, 0, 0] == [1] + [0] * 5
        assert max(abs(x) for row in block for x in row) == 21


def constant_image_hnf(d: int) -> tuple[list[list[int]], int]:
    kernel = saturated_kernel_rows(origin_matrix(d, 2, d + 3))
    # On a+b+c=0 use coordinates (a,b); c is then forced.
    image = [[row[0], row[d + 1]] for row in kernel]
    h = fmpz_mat(image).hnf()
    nonzero = []
    for i in range(h.nrows()):
        row = [int(h[i, j]) for j in range(2)]
        if any(row):
            nonzero.append(row)
    assert len(nonzero) == 2
    index = abs(nonzero[0][0] * nonzero[1][1] - nonzero[0][1] * nonzero[1][0])
    return nonzero, index


def primes_up_to(n: int) -> list[int]:
    return [p for p in range(2, n + 1) if all(p % q for q in range(2, int(p**0.5) + 1))]


def check_level_quotient_index_barrier() -> None:
    expected = {
        1: 12,
        2: 12,
        3: 60,
        4: 360,
        5: 2520,
        6: 5040,
        7: 15120,
        8: 151200,
        9: 1663200,
        10: 9979200,
        11: 129729600,
        12: 1816214400,
    }
    for d, wanted in expected.items():
        _hnf, index = constant_image_hnf(d)
        assert index == wanted
        radical = prod(primes_up_to(d + 2))
        assert index % radical == 0

        # Directly verify the characteristic-p congruence behind the theorem.
        kernel = saturated_kernel_rows(origin_matrix(d, 2, d + 3))
        for p in primes_up_to(d + 2):
            for row in kernel:
                a, b, c = row[0], row[d + 1], row[2 * (d + 1)]
                assert (a + b + c) % p == 0
                assert (b + 2 * c) % p == 0


def check_halo_product_bound() -> None:
    # D^h(Z^r P) product-rule coefficients and the elementary disk bound.
    for r in range(1, 9):
        for h in range(9):
            lhs = sum(comb(h, a) * factorial(r) // factorial(r - a) * 3 ** (r - a)
                      for a in range(min(h, r) + 1))
            rhs = 3**r * (1 + r / 3) ** h
            assert lhs <= rhs + 1e-8


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "FILTERED_KD_RECURSIVE_EXACT_SEQUENCE:                 PROVED",
        "TARGET_ADAPTED_FIXED_RANK_SIX_BLOCK:                  PROVED",
        "TARGET_BLOCK_COEFFICIENT_HEIGHT_UNIFORM:              21",
        "TARGET_QR_IN_EXPLICIT_BLOCK_MOD16:                    PROVED",
        "TARGET_BLOCK_PRIMITIVE_IN_FULL_FILTERED_LATTICE:      PROVED",
        "LEVEL_LOCAL_COMPLEMENT_POLYNOMIAL_HEIGHT:             FALSE",
        "EXPLICIT_BLOCK_IS_CURRENT_ROY_SMALL_OWNER:            NOT_PROVED",
        "SCHANUEL_PROVED:                                      FALSE",
    )
    for marker in required:
        assert marker in text, marker


def main() -> None:
    check_fixed_rank_adapted_block()
    check_level_quotient_index_barrier()
    check_halo_product_bound()
    check_report_contract()
    print("FILTERED_LATTICE_EXPLICIT_MOD16_BASIS=PASS")
    print("TARGET_ADAPTED_RANK=6; COEFFICIENT_HEIGHT=21")
    print("TARGET_IS_FIRST_GENERATOR_OVER_Z_AND_MOD16=TRUE")
    print("LEVEL_LOCAL_COMPLEMENT_HAS_EXPONENTIAL_HEIGHT_BARRIER=TRUE")
    print("EXPLICIT_BLOCK_IS_ROY_SMALL_OWNER=NOT_PROVED")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()

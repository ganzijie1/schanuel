"""Exact checks for the intrinsic origin-jet Schur--Smith ratio audit."""

from __future__ import annotations

from fractions import Fraction
from math import comb, factorial, prod
from pathlib import Path

from flint import fmpz_mat


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-ORIGIN-JET-INTRINSIC-SCHUR-SMITH-RATIO-AUDIT.md"


def origin_matrix(A: int, B: int, rows: int) -> fmpz_mat:
    return fmpz_mat(
        [
            [
                0
                if i > k
                else factorial(k) // factorial(k - i) * j ** (k - i)
                for j in range(B + 1)
                for i in range(A + 1)
            ]
            for k in range(rows)
        ]
    )


def delta(matrix: fmpz_mat) -> int:
    if matrix.nrows() == 0:
        return 1
    smith = matrix.snf()
    return prod(
        abs(int(smith[i, i]))
        for i in range(min(smith.nrows(), smith.ncols()))
        if smith[i, i]
    )


def gram_det(matrix: fmpz_mat) -> int:
    if matrix.nrows() == 0:
        return 1
    return int((matrix * matrix.transpose()).det())


def energy(A: int, B: int, rows: int) -> int:
    if rows == 0:
        return 1
    matrix = origin_matrix(A, B, rows)
    divisor = delta(matrix)
    determinant = gram_det(matrix)
    assert determinant % (divisor * divisor) == 0
    return determinant // (divisor * divisor)


def check_ratio_identity(A: int, B: int, T: int, q: int) -> None:
    JT = origin_matrix(A, B, T)
    JU = origin_matrix(A, B, T + q)
    dT, dU = delta(JT), delta(JU)
    gT, gU = gram_det(JT), gram_det(JU)
    ratio_squared = Fraction((dU // dT) ** 2 * gT, gU)
    assert ratio_squared == Fraction(energy(A, B, T), energy(A, B, T + q))

    product_ratio = Fraction(1)
    for s in range(T, T + q):
        ds, dn = delta(origin_matrix(A, B, s)), delta(origin_matrix(A, B, s + 1))
        hs, hn = gram_det(origin_matrix(A, B, s)), gram_det(origin_matrix(A, B, s + 1))
        graded_content = dn // ds
        kappa = Fraction(hn, hs)
        product_ratio *= Fraction(graded_content**2, 1) / kappa
    assert product_ratio == ratio_squared


def first_energy_drop(A: int, B: int) -> int | None:
    n = (A + 1) * (B + 1)
    previous = energy(A, B, 0)
    for s in range(n):
        current = energy(A, B, s + 1)
        if current < previous:
            return s
        previous = current
    return None


def check_low_rate_and_late_failure() -> None:
    expected = {
        (2, 3): 8,
        (3, 4): 14,
        (4, 4): 17,
    }
    for (A, B), first_drop in expected.items():
        n = (A + 1) * (B + 1)
        assert first_energy_drop(A, B) == first_drop
        values = [energy(A, B, s) for s in range(n + 1)]
        assert all(values[s + 1] >= values[s] for s in range(n // 2))
        assert values[0] == values[n] == 1


def residue_top_weight_ratio(B: int, m: int, j: int) -> Fraction:
    # Absolute ratio of (3.2) at node j to its value at the edge node 0.
    edge_product = factorial(B)
    node_product = factorial(j) * factorial(B - j)
    return Fraction(edge_product, node_product) ** m


def check_residue_barrier() -> None:
    for B, m in ((4, 3), (7, 2), (8, 5)):
        center = B // 2
        ratio = residue_top_weight_ratio(B, m, center)
        assert ratio.denominator == 1
        assert ratio.numerator == comb(B, center) ** m
        # Every integral normalization has a nonzero integral edge entry,
        # hence its Euclidean norm is at least this coordinate ratio.
        assert ratio >= 2 ** (m * (B - 1)) / (B + 1) ** m


def check_active_exponents() -> None:
    # Store powers over 20 to avoid any floating-point exponent comparison.
    a, b, q, t = 24, 12, 12, 27
    n = a + b
    assert n == 36  # 9/5
    assert 2 * t - n == 18  # 9/10 for T^2/n
    assert t - n == -9  # -9/20 for T/n
    assert t - b == 15  # 3/4 for balanced multiplicity m=T/B
    assert a - (t - b) == 9  # 9/20 unused derivative redundancy


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "INTRINSIC_RATIO_EQUALS_PRIMITIVE_PLUECKER_ENERGY_DROP: PROVED",
        "SCHUR_SMITH_DIRECTION_IN_FORMULA_0_2:                 VERIFIED",
        "ACTIVE_T_SQUARED_OVER_N_EXPONENT:                      9/10",
        "SQUARE_RESIDUE_KERNEL_CLOSES_ACTIVE_RATIO:             FALSE",
        "LOW_RATE_HERMITE_PLUECKER_MONOTONICITY:                 OPEN",
        "ACTIVE_INTRINSIC_SCHUR_SMITH_BOUND:                     OPEN",
        "IMPLIES_SHORT_MARKED_PLATEAU_SEEDS:                     FALSE",
        "SCHANUEL_PROVED:                                        FALSE",
    ):
        assert marker in text, marker


if __name__ == "__main__":
    for packet in ((2, 3, 3, 3), (3, 4, 6, 4), (4, 4, 8, 4)):
        check_ratio_identity(*packet)
    check_low_rate_and_late_failure()
    check_residue_barrier()
    check_active_exponents()
    check_report_contract()
    print("T4_ORIGIN_JET_INTRINSIC_SCHUR_SMITH_RATIO=PASS")
    print("LOW_RATE_HERMITE_PLUECKER_MONOTONICITY=OPEN")
    print("ACTIVE_INTRINSIC_SCHUR_SMITH_BOUND=OPEN")
    print("SCHANUEL_PROVED=FALSE")

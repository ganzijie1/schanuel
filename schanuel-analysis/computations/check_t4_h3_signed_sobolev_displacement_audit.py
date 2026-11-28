"""Exact audit of the signed Sobolev kernel and reflection blocks.

The default checks use exact integer/rational arithmetic.  They verify the
centered generating-kernel factorization through its coefficient identities,
the resulting low-rank displacement equations, and explicit obstructions to
total positivity and to a generic q-to-w transfer.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import combinations
from math import comb, factorial
from pathlib import Path

from flint import fmpq_mat, fmpz_mat


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-H3-SIGNED-SOBOLEV-DISPLACEMENT-AUDIT.md"


def rational(value: Fraction | int):
    value = Fraction(value)
    return fmpq_mat([[value.numerator]])[0, 0] / value.denominator


def jet_matrix(s: int, order: int | None = None) -> fmpz_mat:
    order = s * s // 2 if order is None else order
    return fmpz_mat(
        [
            [
                0
                if h < r
                else factorial(h) // factorial(h - r) * j ** (h - r)
                for j in range(s)
                for r in range(s)
            ]
            for h in range(order)
        ]
    )


def centered_integer_basis(s: int, order: int) -> fmpz_mat:
    """Columns are q_k(x)=(2x-(s-1))^k in the monomial basis."""
    return fmpz_mat(
        [
            [
                comb(k, h) * 2**h * (-(s - 1)) ** (k - h) if h <= k else 0
                for k in range(order)
            ]
            for h in range(order)
        ]
    )


def centered_normalized_gram(s: int, order: int) -> fmpq_mat:
    """Gram in p_h=(x-(s-1)/2)^h/h!."""
    center = Fraction(s - 1, 2)
    return fmpq_mat(
        [
            [
                rational(
                    sum(
                        (Fraction(j) - center) ** (h + k - 2 * r)
                        / (factorial(h - r) * factorial(k - r))
                        for j in range(s)
                        for r in range(min(h, k, s - 1) + 1)
                    )
                )
                for k in range(order)
            ]
            for h in range(order)
        ]
    )


def centered_moment_hankel(s: int, order: int) -> fmpq_mat:
    center = Fraction(s - 1, 2)
    return fmpq_mat(
        [
            [
                rational(
                    sum((Fraction(j) - center) ** (h + k) for j in range(s))
                    / (factorial(h) * factorial(k))
                )
                for k in range(order)
            ]
            for h in range(order)
        ]
    )


def shift(matrix: fmpq_mat, amount: int) -> fmpq_mat:
    size = matrix.nrows()
    zero = rational(0)
    return fmpq_mat(
        [
            [matrix[h - amount, k - amount] if h >= amount and k >= amount else zero
             for k in range(size)]
            for h in range(size)
        ]
    )


def check_generating_kernel_and_displacement() -> None:
    # [z^h w^k] C_s(z+w) R_s(zw), where
    # C_s(u)=sum_j exp((j-(s-1)/2)u), R_s(v)=sum_{r<s}v^r.
    for s in range(2, 7):
        order = s * s // 2
        gram = centered_normalized_gram(s, order)
        hankel = centered_moment_hankel(s, order)

        assert all(gram[h, k] == 0 for h in range(order) for k in range(order)
                   if (h + k) % 2)

        displacement = gram - shift(gram, 1)
        boundary = hankel - shift(hankel, s)
        assert displacement == boundary
        assert displacement.rank() <= 2 * s

        # Multiplication by (1-(zw)^2) preserves degree parity.  Restricting
        # this equation gives one displacement identity in each parity block.
        displacement_two = gram - shift(gram, 2)
        boundary_two = (
            hankel + shift(hankel, 1) - shift(hankel, s) - shift(hankel, s + 1)
        )
        assert displacement_two == boundary_two
        assert displacement_two.rank() <= 4 * s


def parity_block(s: int, parity: int) -> fmpz_mat:
    matrix = jet_matrix(s)
    order = matrix.nrows()
    basis = centered_integer_basis(s, order)
    gram = basis.transpose() * (matrix * matrix.transpose()) * basis
    indices = list(range(parity, order, 2))
    return fmpz_mat([[gram[i, j] for j in indices] for i in indices])


def minor(matrix: fmpz_mat, rows: tuple[int, ...], columns: tuple[int, ...]) -> int:
    return int(fmpz_mat([[matrix[i, j] for j in columns] for i in rows]).det())


def all_minor_sign_counts(matrix: fmpz_mat) -> tuple[int, int, int]:
    positive = zero = negative = 0
    size = matrix.nrows()
    for width in range(1, size + 1):
        for rows in combinations(range(size), width):
            for columns in combinations(range(size), width):
                value = minor(matrix, rows, columns)
                if value > 0:
                    positive += 1
                elif value < 0:
                    negative += 1
                else:
                    zero += 1
    return positive, zero, negative


def check_total_positivity_obstruction() -> None:
    for s in (3, 4):
        for parity in (0, 1):
            positive, zero, negative = all_minor_sign_counts(parity_block(s, parity))
            assert positive > 0 and zero == 0 and negative == 0

    even = parity_block(5, 0)
    odd = parity_block(5, 1)
    even_counterexample = minor(even, (0, 2, 3, 4), (2, 3, 4, 5))
    odd_counterexample = minor(odd, (0, 1, 2, 3), (1, 2, 3, 5))
    assert even_counterexample == -96289587641786898441265279074828288
    assert odd_counterexample == -80023206657949357184391315456000

    # Total positivity would force the inverse checkerboard sign pattern.
    # It already fails in the s=5 even block.
    inverse = even.inv()
    violations = sum(
        1
        for i in range(even.nrows())
        for j in range(even.ncols())
        if ((-1) ** (i + j)) * inverse[i, j] < 0
    )
    assert violations == 8


def reflection_target_vectors(s: int, parity: int) -> tuple[list[int], list[int]]:
    order = s * s // 2
    derivative_order = s - 1
    degrees = list(range(parity, order, 2))
    derivative = [
        0
        if degree < derivative_order
        else 2
        * 2**derivative_order
        * factorial(degree)
        // factorial(degree - derivative_order)
        * (s - 1) ** (degree - derivative_order)
        for degree in degrees
    ]
    evaluation = [2 * (s + 1) ** degree for degree in degrees]
    return derivative, evaluation


def check_oscillatory_cancellation() -> None:
    # Both target vectors are entrywise nonnegative in the centered parity
    # basis, yet their inverse-Gram expansion has large opposite-sign pieces.
    for parity in (0, 1):
        block = parity_block(5, parity)
        inverse = block.inv()
        derivative, evaluation = reflection_target_vectors(5, parity)
        positive = rational(0)
        negative = rational(0)
        for i in range(block.nrows()):
            for j in range(block.ncols()):
                term = derivative[i] * inverse[i, j] * evaluation[j]
                if term > 0:
                    positive += term
                elif term < 0:
                    negative += term
        total = positive + negative
        assert positive > 0 and negative < 0 and total > 0
        assert positive / total > 1000


def check_rank_one_bridge_and_nogo() -> None:
    # Actual systems satisfy q=1/(1+lambda), w=q*t after deleting the corner.
    for s in range(2, 6):
        matrix = jet_matrix(s)
        order = matrix.nrows()
        corner_index = s * s - 1
        corner = fmpz_mat([[matrix[h, corner_index]] for h in range(order)])
        remaining = fmpz_mat(
            [[matrix[h, c] for c in range(s * s) if c != corner_index]
             for h in range(order)]
        )
        hgram = remaining * remaining.transpose()
        hinverse = hgram.inv()
        endpoint = fmpz_mat([[s**h] for h in range(order)])
        lam = (corner.transpose() * hinverse * fmpq_mat(corner))[0, 0]
        mixed = (corner.transpose() * hinverse * fmpq_mat(endpoint))[0, 0]
        gram_inverse = (matrix * matrix.transpose()).inv()
        q = 1 - (corner.transpose() * gram_inverse * fmpq_mat(corner))[0, 0]
        weight = (corner.transpose() * gram_inverse * fmpq_mat(endpoint))[0, 0]
        assert q == 1 / (1 + lam)
        assert weight == q * mixed

    # Positive definite H and entrywise positive a,b still do not give a
    # lower transfer.  Here rho=4/5 makes a^T H^-1 b exactly zero, while
    # scaling a makes q arbitrarily small.
    rho = rational(Fraction(4, 5))
    hgram = fmpq_mat([[1, rho], [rho, 1]])
    assert hgram.det() > 0
    for scale in (1, 10, 100):
        a = fmpq_mat([[scale], [rational(Fraction(scale, 2))]])
        b = fmpq_mat([[rational(Fraction(1, 2))], [1]])
        inverse = hgram.inv()
        mixed = (a.transpose() * inverse * b)[0, 0]
        lam = (a.transpose() * inverse * a)[0, 0]
        assert mixed == 0
        assert 1 / (1 + lam) > 0
    assert 1 / (1 + lam) < rational(Fraction(1, 1000))


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "CENTERED_GENERATING_KERNEL_FACTORIZATION:             PROVED",
        "PARITY_PRESERVING_DISPLACEMENT_RANK_AT_MOST_4S:       PROVED",
        "PARITY_BLOCK_TOTAL_POSITIVITY_ALL_S:                  FALSE",
        "Q_TO_W_FROM_POSITIVE_DEFINITENESS_ALONE:             FALSE",
        "SIGNED_CD_EXPONENTIAL_LOWER_BOUND:                    OPEN",
        "SCHANUEL_PROVED:                                     FALSE",
    ):
        assert marker in text, marker


def main() -> None:
    check_generating_kernel_and_displacement()
    check_total_positivity_obstruction()
    check_oscillatory_cancellation()
    check_rank_one_bridge_and_nogo()
    check_report_contract()
    print("PASS: signed Sobolev displacement and reflection obstruction audit")
    print("TP_COUNTEREXAMPLE_FIRST_S=5")
    print("SIGNED_CD_EXPONENTIAL_LOWER_BOUND=OPEN")
    print("SCHANUEL_PROVED=False")


if __name__ == "__main__":
    main()

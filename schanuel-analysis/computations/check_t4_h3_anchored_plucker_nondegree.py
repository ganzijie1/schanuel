"""Checks an anchored Pluecker nondegree invariant."""

from __future__ import annotations

from itertools import combinations
from math import comb, factorial, gcd, inf, log
from pathlib import Path

from flint import fmpz_mat


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-H3-ANCHORED-PLUCKER-NONDEGREE-INVARIANT.md"


def jet_matrix(m: int, d: int, order: int) -> fmpz_mat:
    return fmpz_mat(
        [
            [
                0
                if h < r
                else factorial(h) // factorial(h - r) * j ** (h - r)
                for j in range(m)
                for r in range(d)
            ]
            for h in range(order)
        ]
    )


def kernel_basis(matrix: fmpz_mat) -> fmpz_mat:
    rank = matrix.rank()
    hnf, transform = matrix.transpose().hnf(transform=True)
    assert hnf == transform * matrix.transpose()
    zero = [
        i
        for i in range(matrix.ncols())
        if not any(hnf[i, j] for j in range(matrix.nrows()))
    ]
    assert len(zero) == matrix.ncols() - rank
    return fmpz_mat(
        [[transform[i, j] for j in range(matrix.ncols())] for i in zero]
    )


def saturate_rows(matrix: fmpz_mat) -> fmpz_mat:
    orthogonal = kernel_basis(matrix)
    saturated = kernel_basis(orthogonal)
    assert saturated.rank() == matrix.rank()
    return saturated


def plucker_data(matrix: fmpz_mat) -> tuple[int, int]:
    rank, width = matrix.nrows(), matrix.ncols()
    content = 0
    support = 0
    for columns in combinations(range(width), rank):
        minor = int(
            fmpz_mat(
                [[matrix[i, j] for j in columns] for i in range(rank)]
            ).det()
        )
        if minor:
            support += 1
            content = gcd(content, abs(minor))
    assert content > 0
    return content, support


def invariant(matrix: fmpz_mat, renewal: fmpz_mat) -> float:
    rank, width = matrix.nrows(), matrix.ncols()
    assert renewal.nrows() == rank and renewal.ncols() == width
    if (renewal * matrix.transpose()).det() == 0:
        return inf
    content, support = plucker_data(matrix)
    return width * log(content) + width / rank * log(comb(width, rank) / support)


def check_anomalies() -> None:
    width, rank = 12, 3
    monomial = fmpz_mat(
        [[1 if column == row else 0 for column in range(width)] for row in range(rank)]
    )
    renewal = fmpz_mat(
        [[1 if column == row else 0 for column in range(width)] for row in range(rank)]
    )
    value = invariant(monomial, renewal)
    assert abs(value - width / rank * log(comb(width, rank))) < 1e-12

    shifted = fmpz_mat(
        [[1 if column == row + 1 else 0 for column in range(width)] for row in range(rank)]
    )
    assert invariant(shifted, renewal) == inf


def check_primitive_without_unit_minor() -> None:
    matrix = fmpz_mat([[3, -2, 0], [1, 1, -1]])
    minors = []
    for columns in combinations(range(matrix.ncols()), matrix.nrows()):
        minors.append(
            int(
                fmpz_mat(
                    [[matrix[i, j] for j in columns] for i in range(matrix.nrows())]
                ).det()
            )
        )
    assert minors == [5, -3, 2]
    assert gcd(gcd(abs(minors[0]), abs(minors[1])), abs(minors[2])) == 1
    assert all(abs(minor) != 1 for minor in minors)
    assert fmpz_mat([[2, 3, 5]]) * matrix.transpose() == fmpz_mat(1, 2)
    saturated = saturate_rows(matrix)
    assert saturated.rank() == matrix.rank()
    assert plucker_data(saturated)[0] == 1


def check_small_contact_example() -> None:
    t = 2
    m = d = t * t
    contact = t**3
    rank = t
    full = jet_matrix(m, d, contact + rank)
    constraints = fmpz_mat(
        [[full[i, j] for j in range(full.ncols())] for i in range(contact)]
    )
    renewal = fmpz_mat(
        [[full[contact + i, j] for j in range(full.ncols())] for i in range(rank)]
    )
    lattice = kernel_basis(constraints)
    assert lattice.nrows() == full.ncols() - contact

    candidate = None
    for power in range(1, 8):
        mixing = fmpz_mat(
            [
                [(column + 1) ** (row * power) for column in range(lattice.nrows())]
                for row in range(rank)
            ]
        )
        trial = saturate_rows(mixing * lattice)
        if (renewal * trial.transpose()).det() == 0:
            continue
        content, support = plucker_data(trial)
        if content == 1 and support >= comb(lattice.nrows(), rank):
            candidate = trial
            break
    assert candidate is not None
    assert constraints * candidate.transpose() == fmpz_mat(contact, rank)
    content, support = plucker_data(candidate)
    assert content == 1
    assert support >= comb(lattice.nrows(), rank)
    assert invariant(candidate, renewal) < full.ncols()


def asymptotic_upper(t: int) -> float:
    width = t**4
    contact = t**3
    kernel_rank = width - contact
    family_rank = t
    return width * log(width / (kernel_rank - family_rank + 1))


def check_scale() -> None:
    print(
        "t Q R L invariant_upper invariant_upper/Q monomial_lower/Q "
        "basis_overhead short_basis_logH/N"
    )
    prior = 1.0
    prior_height_ratio = inf
    for t in (4, 8, 16, 32, 64, 128, 256):
        width = t**4
        contact = t**3
        kernel_rank = width - contact
        family_rank = t
        upper = asymptotic_upper(t)
        monomial_lower = width * log(width / family_rank)
        log_entry_bound = (contact - 1) * log(contact)
        short_vector_log_height = (
            contact * (log_entry_bound + 0.5 * log(width))
            + 0.5 * kernel_rank * log(kernel_rank)
        ) / (kernel_rank - family_rank + 1)
        basis_overhead = log(max(1.0, family_rank / 2))
        short_basis_ratio = (short_vector_log_height + basis_overhead) / contact
        ratio = upper / width
        assert ratio < prior
        prior = ratio
        assert short_basis_ratio < prior_height_ratio
        prior_height_ratio = short_basis_ratio
        assert basis_overhead <= log(family_rank)
        assert basis_overhead / (t * t * log(t)) < 0.1
        assert monomial_lower / width >= 3 * log(t)
        print(
            t,
            width,
            kernel_rank,
            family_rank,
            f"{upper:.9g}",
            f"{ratio:.9g}",
            f"{monomial_lower/width:.9g}",
            f"{basis_overhead:.9g}",
            f"{short_basis_ratio:.9g}",
        )
    assert prior < 0.01
    assert prior_height_ratio < 0.07


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "ANCHORED_NONDEGREE_INVARIANT:                     DEFINED",
        "FITTING_CONTENT_TERM:                             GL_L_Z_INVARIANT",
        "LOW_CONTACT_RATIONAL_SUBSPACE_I_o_Q:             PROVED_EXISTENTIAL",
        "SHORT_SATURATED_FRAME_FITTING_CONTENT_ONE:        PROVED",
        "SHIFTED_COMMON_FACTOR_FAMILY:                    INFINITE_ANOMALY",
        "COORDINATE_MONOMIAL_FAMILY:                      SUPEREXTENSIVE_ANOMALY",
        "SIMULTANEOUS_SHORT_HEIGHT_AND_SMALL_FULL_I:      OPEN",
        "SCHANUEL_PROVED:                                  FALSE",
    ):
        assert marker in text, marker


def main() -> None:
    check_anomalies()
    check_primitive_without_unit_minor()
    check_small_contact_example()
    check_scale()
    check_report_contract()
    print("T4_H3_ANCHORED_PLUCKER_NONDEGREE_CHECK=PASS")
    print("SCHANUEL_PROVED=False")


if __name__ == "__main__":
    main()

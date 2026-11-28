"""Exact verification of LLL-found endpoint dual phase obstructions.

The scan works one value of s at a time.  LLL only proposes dual vectors;
membership, phase, and the resulting endpoint lower bound are exact integer
computations.
"""

from __future__ import annotations

from math import factorial, gcd, log
from pathlib import Path

from flint import fmpq_mat, fmpz_mat


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-H3-ENDPOINT-SHORT-DUAL-PHASE-SCAN.md"

# Rounded deterministic summaries.  They are not used as proofs: all
# underlying identities are checked exactly before these comparisons.
EXPECTED = {
    4: (-0.309963, 0.087127),
    5: (-0.286509, 0.108646),
    6: (-0.345052, 0.173736),
    7: (-0.375402, 0.086838),
    8: (-0.403157, 0.084622),
    9: (-0.362207, 0.090445),
    10: (-0.405989, 0.108323),
}


def jet_matrix(s: int) -> fmpz_mat:
    order = s * s // 2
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


def lcm(left: int, right: int) -> int:
    return left // gcd(left, right) * right


def kernel_and_endpoint_solution(
    s: int,
) -> tuple[fmpz_mat, fmpz_mat, fmpz_mat]:
    """Return A, an LLL-reduced saturated kernel basis, and A*c=b."""
    matrix = jet_matrix(s)
    order = matrix.nrows()
    size = matrix.ncols()
    endpoint = fmpz_mat([[s**h for h in range(order)]])
    hnf, transform = matrix.transpose().hnf(transform=True)
    assert hnf == transform * matrix.transpose()

    nonzero = [
        row
        for row in range(size)
        if any(hnf[row, column] for column in range(order))
    ]
    zero = [row for row in range(size) if row not in nonzero]
    assert len(nonzero) == matrix.rank() == order

    image_basis = fmpz_mat(
        [[hnf[row, column] for column in range(order)] for row in nonzero]
    )
    coordinates = image_basis.transpose().solve(endpoint.transpose())
    assert all(coordinates[row, 0].denominator == 1 for row in range(order))
    image_transform = fmpz_mat(
        [[transform[row, column] for column in range(size)] for row in nonzero]
    )
    particular = coordinates.transpose() * image_transform
    assert matrix * particular.transpose() == endpoint.transpose()

    kernel = fmpz_mat(
        [[transform[row, column] for column in range(size)] for row in zero]
    )
    kernel, unimodular = kernel.lll(transform=True)
    assert abs(int(unimodular.det())) == 1
    assert matrix * kernel.transpose() == fmpz_mat(order, len(zero))
    return matrix, kernel, particular


def scaled_dual_lll(kernel: fmpz_mat) -> tuple[int, fmpz_mat]:
    """Return D and LLL rows whose division by D lies in K^*."""
    gram = kernel * kernel.transpose()
    dual = gram.inv() * fmpq_mat(kernel)
    denominator = 1
    for entry in dual.entries():
        denominator = lcm(denominator, int(entry.denominator))
    scaled = fmpz_mat(
        [
            [
                int(dual[row, column] * denominator)
                for column in range(dual.ncols())
            ]
            for row in range(dual.nrows())
        ]
    )
    reduced, unimodular = scaled.lll(transform=True)
    assert abs(int(unimodular.det())) == 1

    # Exact dual membership: <reduced_i / D, kernel_j> is integral.
    pairings = reduced * kernel.transpose()
    assert all(int(value) % denominator == 0 for value in pairings.entries())
    return denominator, reduced


def candidate_records(
    s: int, denominator: int, reduced: fmpz_mat, particular: fmpz_mat
) -> list[tuple[int, int, int]]:
    """Return the eight shortest LLL basis rows as (norm_num, phase_num, row)."""
    records: list[tuple[int, int, int]] = []
    for row in range(reduced.nrows()):
        vector = [int(reduced[row, column]) for column in range(reduced.ncols())]
        norm_numerator = sum(value * value for value in vector)
        residue = (
            sum(
                vector[column] * int(particular[0, column])
                for column in range(reduced.ncols())
            )
            % denominator
        )
        phase_numerator = min(residue, denominator - residue)
        assert norm_numerator > 0
        records.append((norm_numerator, phase_numerator, row))
    records.sort()
    return records[:8]


def check_scan() -> None:
    for s in range(4, 11):
        _matrix, kernel, particular = kernel_and_endpoint_solution(s)
        denominator, reduced = scaled_dual_lll(kernel)
        records = candidate_records(s, denominator, reduced, particular)
        assert all(phase_numerator > 0 for _, phase_numerator, _ in records)

        shortest_norm, shortest_phase, _ = records[0]
        shortest_exponent = (
            0.5 * log(shortest_norm) - log(denominator)
        ) / (s * s)

        # dist(<xi,c>,Z)/||xi|| = phase_num/sqrt(norm_num): D cancels.
        obstruction_records = [
            (
                (log(phase_numerator) - 0.5 * log(norm_numerator))
                / (s * s),
                norm_numerator,
                phase_numerator,
                row,
            )
            for norm_numerator, phase_numerator, row in records
        ]
        best_exponent, best_norm, best_phase, best_row = max(obstruction_records)

        expected_shortest, expected_best = EXPECTED[s]
        assert round(shortest_exponent, 6) == expected_shortest
        assert round(best_exponent, 6) == expected_best

        # The exact squared Euclidean lower bound is best_phase^2/best_norm.
        # Sup height loses only sqrt(s^2)=s.
        height_exponent = best_exponent - log(s) / (s * s)
        print(
            f"s={s} rank={kernel.nrows()} Ddigits={len(str(denominator))} "
            f"shortest_log_norm/s2={shortest_exponent:.6f} "
            f"shortest_phase={shortest_phase}/{denominator} "
            f"best_row={best_row} best_log_ratio/s2={best_exponent:.6f} "
            f"best_log_height_lb/s2={height_exponent:.6f} "
            f"exact_ratio_sq={best_phase * best_phase}/{best_norm}"
        )


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    markers = (
        "DUAL_CANDIDATE_MEMBERSHIP_S4_TO_S10:                 EXACT_VERIFIED",
        "EIGHT_SHORTEST_LLL_BASIS_PHASE_ZERO_COUNT:           ZERO",
        "LLL_CANDIDATES_EQUAL_GLOBAL_SHORTEST_S6_TO_S10:       NOT_CLAIMED",
        "FINITE_S_ENDPOINT_HEIGHT_LOWER_BOUNDS:                PROVED",
        "ASYMPTOTIC_QUADRATIC_ENDPOINT_LOWER_BOUND:            NOT_PROVED",
        "ANCHORED_TYPE_I_HP_LITTLE_O_S2:                       OPEN",
        "SCHANUEL_PROVED:                                      FALSE",
    )
    for marker in markers:
        assert marker in text, marker


def main() -> None:
    check_scan()
    check_report_contract()
    print("PASS: exact endpoint short-dual phase scan")
    print("LLL proposes candidates; membership, phases, and bounds are exact")
    print("SCHANUEL_PROVED=False")


if __name__ == "__main__":
    main()

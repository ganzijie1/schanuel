"""Exact small-s checks for an explicit endpoint coordinate-dual family.

This deliberately does not run LLL.  It verifies the projection, Schur
determinant, endpoint phase, and height-ratio formulas for s=4,...,7 while
holding only one Gram matrix in memory.
"""

from __future__ import annotations

from math import factorial, log
from pathlib import Path

from flint import fmpq_mat, fmpz_mat


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-H3-ENDPOINT-POLARIZED-COORDINATE-DUAL-FAMILY.md"

# Rounded values are regression checks only.  Every identity producing them
# is first checked with exact Flint integers/rationals.
EXPECTED = {
    4: ((0.062967, -0.023676), (0.086096, -0.000547)),
    5: ((0.066962, 0.002584), (0.064904, 0.000527)),
    6: ((0.102017, 0.052246), (0.103157, 0.053385)),
    7: ((0.089444, 0.049731), (0.098725, 0.059013)),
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


def column(matrix: fmpz_mat, index: int) -> fmpz_mat:
    return fmpz_mat([[matrix[row, index]] for row in range(matrix.nrows())])


def row_vector(size: int, entries: dict[int, int]) -> fmpz_mat:
    return fmpz_mat([[entries.get(index, 0) for index in range(size)]])


def bordered_matrix(
    gram: fmpz_mat, vector: fmpz_mat, corner: int
) -> fmpz_mat:
    order = gram.nrows()
    return fmpz_mat(
        [
            [
                gram[row, col]
                if row < order and col < order
                else vector[row, 0]
                if row < order
                else vector[col, 0]
                if col < order
                else corner
                for col in range(order + 1)
            ]
            for row in range(order + 1)
        ]
    )


def exact_family_record(
    s: int, matrix: fmpz_mat, inverse: fmpq_mat, gram_det: int,
    endpoint: fmpz_mat, z: fmpz_mat, support_norm: int,
) -> tuple[float, float]:
    """Check xi=Pz and return normalized ratio and height exponents."""
    u = matrix * z.transpose()
    correction = matrix.transpose() * inverse * fmpq_mat(u)
    xi = fmpq_mat(z.transpose()) - correction
    assert matrix * xi == fmpq_mat(matrix.nrows(), 1)

    # For every integral k in ker A, <xi,k>=<z,k> is integral.  The endpoint
    # phase for Ac=-b is u^T G^-1 b modulo Z.
    q = support_norm - (u.transpose() * inverse * fmpq_mat(u))[0, 0]
    phase = (u.transpose() * inverse * fmpq_mat(endpoint))[0, 0]
    assert q > 0

    schur_det = int(bordered_matrix(matrix * matrix.transpose(), u, support_norm).det())
    assert q * gram_det == schur_det
    phase_numerator = phase * gram_det
    assert phase_numerator.denominator == 1
    phase_numerator = int(phase_numerator)

    # Cramer/adjugate phase and Schur norm use the same det(G).
    residue = phase_numerator % gram_det
    phase_distance_numerator = min(residue, gram_det - residue)
    assert phase_distance_numerator > 0
    ratio_exponent = (
        log(phase_distance_numerator)
        - 0.5 * (log(gram_det) + log(schur_det))
    ) / (s * s)
    height_exponent = ratio_exponent - log(s) / (s * s)
    return ratio_exponent, height_exponent


def check_explicit_families() -> None:
    for s in range(4, 8):
        matrix = jet_matrix(s)
        gram = matrix * matrix.transpose()
        assert gram.rank() == gram.nrows()
        inverse = gram.inv()
        gram_det = int(gram.det())
        endpoint = fmpz_mat([[s**h] for h in range(matrix.nrows())])

        left = (s - 1)  # coordinate (j=0,r=s-1)
        right = (s - 1) * s + (s - 1)
        a_left = column(matrix, left)
        a_right = column(matrix, right)

        # The two relevant columns have a closed confluent-Vandermonde form.
        for h in range(matrix.nrows()):
            falling = 0 if h < s - 1 else factorial(h) // factorial(h - s + 1)
            expected_left = factorial(s - 1) if h == s - 1 else 0
            expected_right = (
                0 if h < s - 1 else falling * (s - 1) ** (h - s + 1)
            )
            assert int(a_left[h, 0]) == expected_left
            assert int(a_right[h, 0]) == expected_right

        unit_z = row_vector(s * s, {right: 1})
        parity_z = row_vector(s * s, {right: 1, left: (-1) ** s})
        assert matrix * unit_z.transpose() == a_right
        assert matrix * parity_z.transpose() == a_right + ((-1) ** s) * a_left

        unit = exact_family_record(
            s, matrix, inverse, gram_det, endpoint, unit_z, 1
        )
        parity = exact_family_record(
            s, matrix, inverse, gram_det, endpoint, parity_z, 2
        )
        expected_unit, expected_parity = EXPECTED[s]
        assert tuple(round(value, 6) for value in unit) == expected_unit
        assert tuple(round(value, 6) for value in parity) == expected_parity
        print(
            f"s={s} unit_ratio={unit[0]:.6f} unit_height={unit[1]:.6f} "
            f"parity_ratio={parity[0]:.6f} parity_height={parity[1]:.6f}"
        )


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    markers = (
        "EXPLICIT_UNIT_COORDINATE_FAMILY:                     EXACT",
        "PARITY_POLARIZED_ENDPOINT_FAMILY:                   EXACT",
        "SCHUR_CRAMER_RATIO_FORMULA:                         EXACT",
        "SMALL_S_STRUCTURE_CHECK_S4_TO_S7:                   PASS",
        "ASYMPTOTIC_MODULAR_NONCANCELLATION:                 OPEN",
        "ASYMPTOTIC_QUADRATIC_HEIGHT_BOUND:                  NOT_PROVED",
        "SCHANUEL_PROVED:                                    FALSE",
    )
    for marker in markers:
        assert marker in text, marker


def main() -> None:
    check_explicit_families()
    check_report_contract()
    print("PASS: explicit endpoint coordinate-dual families")
    print("No LLL was run; all structural identities are exact")
    print("SCHANUEL_PROVED=False")


if __name__ == "__main__":
    main()

"""Deterministic HNF/LLL scan of half-quadratic anchored certificates."""

from __future__ import annotations

from math import factorial, log
from pathlib import Path

from flint import fmpz_mat


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-H3-HALFQUADRATIC-ANCHORED-LLL-SCAN.md"

EXPECTED = {
    2: (100, 1, 2),
    3: (100, 1, 5),
    4: (100, 4, 12),
    5: (100, 13, 22),
    6: (100, 638, 34),
    7: (1_000, 2_845, 49),
    8: (10_000, 172_930, 62),
    9: (100_000, 5_936_162, 79),
    10: (100_000_000, 520_084_918, 100),
    11: (100_000_000_000, 74_184_366_507, 121),
    12: (100_000_000_000_000, 24_445_566_967_483, 142),
}


def jet_matrix(s: int, order: int) -> fmpz_mat:
    return fmpz_mat([
        [
            0 if h < r else factorial(h) // factorial(h - r) * j ** (h - r)
            for j in range(s) for r in range(s)
        ]
        for h in range(order)
    ])


def embedded_certificate(s: int, weight: int) -> list[int]:
    order = s * s // 2
    size = s * s
    matrix = jet_matrix(s, order)
    endpoint = fmpz_mat([[s**h for h in range(order)]])
    hnf, transform = matrix.transpose().hnf(transform=True)
    nonzero = [
        row for row in range(size)
        if any(hnf[row, column] for column in range(order))
    ]
    zero = [row for row in range(size) if row not in nonzero]
    basis = fmpz_mat([
        [hnf[row, column] for column in range(order)] for row in nonzero
    ])
    coordinates = basis.transpose().solve(endpoint.transpose())
    assert all(coordinates[row, 0].denominator == 1 for row in range(order))
    basis_transform = fmpz_mat([
        [transform[row, column] for column in range(size)] for row in nonzero
    ])
    particular = coordinates.transpose() * basis_transform
    rows = [
        [int(transform[row, column]) for column in range(size)] + [0]
        for row in zero
    ]
    rows.append(
        [int(particular[0, column]) for column in range(size)] + [weight]
    )
    reduced = fmpz_mat(rows).lll()
    candidates: list[list[int]] = []
    for row in range(reduced.nrows()):
        anchor = int(reduced[row, size])
        if abs(anchor) != weight:
            continue
        sign = weight // anchor
        candidate = [sign * int(reduced[row, column]) for column in range(size)]
        vector = fmpz_mat([[value] for value in candidate])
        assert matrix * vector == endpoint.transpose()
        candidates.append(candidate)
    assert candidates
    return min(candidates, key=lambda vector: max(abs(value) for value in vector))


def check_scan() -> None:
    for s, (weight, expected_height, expected_support) in EXPECTED.items():
        certificate = embedded_certificate(s, weight)
        height = max(abs(value) for value in certificate)
        support = sum(value != 0 for value in certificate)
        assert height == expected_height, (s, height)
        assert support == expected_support, (s, support)
        ratio = 0.0 if height == 1 else log(height) / (s * s)
        print(s, s * s // 2, height, f"{ratio:.8f}", support)


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "HALFQUADRATIC_GRADE_ONE_CERTIFICATES_S2_TO_S12:      VERIFIED",
        "ALL_CERTIFICATES_LITERAL_INTEGRAL:                   VERIFIED",
        "LLL_OUTPUT_EQUALS_TRUE_MINIMUM:                      NOT_CLAIMED",
        "OBSERVED_LOG_HEIGHT_O_S2:                            NOT_PROVED",
        "PARAMETERIZED_GLOBAL_STAIRCASE_FORMULA:              OPEN",
        "SCHANUEL_PROVED:                                     FALSE",
    ):
        assert marker in text, marker


def main() -> None:
    check_scan()
    check_report_contract()
    print("T4_H3_HALFQUADRATIC_ANCHORED_LLL_SCAN=PASS")
    print("SCHANUEL_PROVED=False")


if __name__ == "__main__":
    main()

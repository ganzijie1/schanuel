"""Literal-jet HNF/LLL certificates for the fourth overrun layer."""

from __future__ import annotations

from math import factorial
from pathlib import Path

from flint import fmpz_mat


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-H3-GLOBAL-HERMITE-PADE-STAIRCASE-AUDIT.md"


def require_markers() -> None:
    text = REPORT.read_text(encoding="utf-8")
    markers = (
        "H3_LITERAL_SMITH_EQUALITY_Q4_TO_Q8:                 VERIFIED",
        "H3_SHORT_INTEGER_ENDPOINT_CERTIFICATES:             VERIFIED",
        "H3_6_6_15_EXPLICIT_CERTIFICATE:                     PROVED",
        "H3_FIXED_WIDTH_MAXIMAL_FAN:                         IMPOSSIBLE",
        "H3_SINGLE_FACTOR_LOCAL_PADE_REPAIR:                 NOT_FOUND",
        "H3_PARAMETERIZED_GLOBAL_STAIRCASE_FORMULA:          OPEN",
        "GENERAL_THREEFOLD_REDUNDANCY_ODDNESS_THEOREM:       OPEN",
        "SCHANUEL_PROVED:                                    FALSE",
    )
    for marker in markers:
        assert marker in text, marker


def jet_matrix(q: int, width: int, order: int) -> fmpz_mat:
    return fmpz_mat([
        [
            0 if h < r else factorial(h) // factorial(h - r) * node ** (h - r)
            for node in range(width) for r in range(q)
        ]
        for h in range(order)
    ])


def smith_diagonal(q: int, width: int, order: int) -> list[int]:
    smith = jet_matrix(q, width, order).snf()
    return [abs(int(smith[i, i])) for i in range(order)]


def short_endpoint_certificate(q: int, width: int, order: int) -> list[int]:
    old = jet_matrix(q, width, order)
    endpoint = fmpz_mat([[width**h for h in range(order)]])
    hnf, transform = old.transpose().hnf(transform=True)
    count = q * width
    nonzero = [
        row for row in range(count)
        if any(hnf[row, column] for column in range(order))
    ]
    zero = [row for row in range(count) if row not in nonzero]
    assert len(nonzero) == order

    basis = fmpz_mat([
        [hnf[row, column] for column in range(order)] for row in nonzero
    ])
    coordinates = basis.transpose().solve(endpoint.transpose())
    basis_transform = fmpz_mat([
        [transform[row, column] for column in range(count)] for row in nonzero
    ])
    particular = coordinates.transpose() * basis_transform
    assert all(particular[0, column].denominator == 1 for column in range(count))

    affine_rows = [
        [int(transform[row, column]) for column in range(count)] + [0]
        for row in zero
    ]
    affine_rows.append([int(particular[0, column]) for column in range(count)] + [1])
    reduced = fmpz_mat(affine_rows).lll()

    candidates: list[list[int]] = []
    for row in range(reduced.nrows()):
        affine = int(reduced[row, count])
        if abs(affine) == 1:
            candidates.append([
                affine * int(reduced[row, column]) for column in range(count)
            ])
    assert candidates
    return min(candidates, key=lambda vector: sum(value * value for value in vector))


def verify_certificate(q: int, width: int, order: int, coefficients: list[int]) -> None:
    old = jet_matrix(q, width, order)
    vector = fmpz_mat([[value] for value in coefficients])
    endpoint = fmpz_mat([[width**h] for h in range(order)])
    assert old * vector == endpoint


EXPLICIT_6_6 = [
    1, 0, 0, 0, 0, 0,
    -1, 4, 13, 3, 0, 0,
    -1, 2, -17, -3, -6, 1,
    0, -12, 0, 6, 0, 4,
    1, 2, 17, -3, 6, 1,
    1, 4, -13, 3, 0, 0,
]


def check_explicit_certificate() -> None:
    verify_certificate(6, 6, 15, EXPLICIT_6_6)
    assert sum(value != 0 for value in EXPLICIT_6_6) == 24
    assert max(abs(value) for value in EXPLICIT_6_6) == 17

    totals = {
        node + derivative
        for node in range(6) for derivative in range(6)
        if EXPLICIT_6_6[node * 6 + derivative]
    }
    assert totals == set(range(10))


def check_all_cases() -> None:
    expected_sizes = {
        (4, 4): (16, 63), (4, 5): (19, 51), (4, 6): (19, 22),
        (5, 5): (23, 39), (5, 6): (28, 35), (5, 7): (33, 29),
        (6, 6): (24, 17), (6, 7): (31, 30), (6, 8): (42, 28),
        (7, 7): (43, 22), (7, 8): (50, 28), (7, 9): (56, 30),
        (8, 8): (60, 30), (8, 9): (63, 30), (8, 10): (73, 33),
    }
    for (q, width), expected in expected_sizes.items():
        order = width + q + 3
        assert smith_diagonal(q, width, order) == smith_diagonal(q, width + 1, order)
        certificate = short_endpoint_certificate(q, width, order)
        verify_certificate(q, width, order, certificate)
        observed = (
            sum(value != 0 for value in certificate),
            max(abs(value) for value in certificate),
        )
        assert observed == expected


def main() -> None:
    require_markers()
    check_explicit_certificate()
    check_all_cases()
    print("PASS: h=3 literal jets have short global staircase certificates in all audited cases")


if __name__ == "__main__":
    main()

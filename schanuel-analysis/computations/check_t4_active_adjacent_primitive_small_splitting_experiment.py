"""Exact small-scale experiment for adjacent primitive jet splittings.

HNF constructs a basis of the integral image and simultaneous integral
lifts.  LLL plus exact-rational Babai reduction shortens each lift modulo
the deeper jet kernel.  The resulting vectors are rigorously checked
certificates, but are not claimed to be globally shortest in their cosets.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import combinations
from pathlib import Path

import numpy as np
from flint import fmpz_mat

from check_t4_growing_level_top_smith_rankone import (
    origin_matrix,
    read_on_kernel,
    saturated_kernel_rows,
    smith_factors,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-ACTIVE-ADJACENT-PRIMITIVE-SMALL-SPLITTING-EXPERIMENT.md"


def row_times_matrix(row: list[int], matrix: list[list[int]]) -> list[int]:
    return [
        sum(row[i] * matrix[i][j] for i in range(len(row)))
        for j in range(len(matrix[0]))
    ]


def dot(left: list[Fraction], right: list[Fraction]) -> Fraction:
    return sum((x * y for x, y in zip(left, right)), Fraction(0))


def nearest_integer(value: Fraction) -> int:
    """Round to the nearest integer, with deterministic half-away ties."""
    sign = -1 if value < 0 else 1
    value = abs(value)
    quotient, remainder = divmod(value.numerator, value.denominator)
    return sign * (quotient + (2 * remainder >= value.denominator))


def gram_schmidt(rows: list[list[int]]) -> list[list[Fraction]]:
    stars: list[list[Fraction]] = []
    for row in rows:
        star = [Fraction(x) for x in row]
        for old in stars:
            coefficient = dot([Fraction(x) for x in row], old) / dot(old, old)
            star = [x - coefficient * y for x, y in zip(star, old)]
        assert any(star)
        stars.append(star)
    return stars


def babai_reduce(vector: list[int], basis: list[list[int]]) -> list[int]:
    """Return vector minus a nearest-plane point of the row lattice."""
    if not basis:
        return vector[:]
    stars = gram_schmidt(basis)
    residual = [Fraction(x) for x in vector]
    for row, star in reversed(list(zip(basis, stars))):
        coefficient = nearest_integer(dot(residual, star) / dot(star, star))
        residual = [x - coefficient * y for x, y in zip(residual, row)]
    assert all(x.denominator == 1 for x in residual)
    return [int(x) for x in residual]


def hnf_image_lifts(
    kernel: list[list[int]], induced: list[list[int]], q: int
) -> tuple[list[list[int]], list[list[int]]]:
    """Return row-HNF image basis and matching ambient integral lifts."""
    source_to_target = fmpz_mat(induced).transpose()
    hnf, transform = source_to_target.hnf(transform=True)
    assert hnf == transform * source_to_target
    image_rows = [
        [int(hnf[i, j]) for j in range(q)]
        for i in range(q)
    ]
    assert fmpz_mat(image_rows).rank() == q
    source_rows = [
        [int(transform[i, j]) for j in range(transform.ncols())]
        for i in range(q)
    ]
    lifts = [row_times_matrix(row, kernel) for row in source_rows]
    return image_rows, lifts


def determinant_2_or_3(rows: list[list[int]]) -> int:
    if len(rows) == 2:
        return rows[0][0] * rows[1][1] - rows[0][1] * rows[1][0]
    assert len(rows) == 3
    a, b, c = rows
    return (
        a[0] * (b[1] * c[2] - b[2] * c[1])
        - a[1] * (b[0] * c[2] - b[2] * c[0])
        + a[2] * (b[0] * c[1] - b[1] * c[0])
    )


def graph_lll_lifts(
    deeper: list[list[int]], raw_lifts: list[list[int]], q: int
) -> tuple[list[list[int]], list[list[int]], int]:
    """Search weighted graph-LLL bases and retain the best unit minor.

    The last q coordinates mark the quotient basis.  A selected unit minor
    therefore proves that the returned rows still form a basis of the whole
    primitive quotient, rather than merely q independent rational classes.
    """
    ambient = len(raw_lifts[0])
    base = deeper + raw_lifts
    quotient = [[0] * q for _ in deeper] + [
        [int(i == j) for j in range(q)] for i in range(q)
    ]
    best: tuple[int, list[list[int]], list[list[int]], int] | None = None
    for marker in (1, 2, 4, 8, 16, 32, 64, 128, 256, 1024):
        augmented = [
            row + [marker * x for x in coordinate]
            for row, coordinate in zip(base, quotient)
        ]
        reduced, transform = fmpz_mat(augmented).lll(transform=True)
        candidates = [
            [int(reduced[i, j]) for j in range(ambient)]
            for i in range(reduced.nrows())
        ]
        coordinates = [
            [
                sum(int(transform[i, k]) * quotient[k][j] for k in range(len(base)))
                for j in range(q)
            ]
            for i in range(transform.nrows())
        ]
        for indices in combinations(range(len(base)), q):
            coordinate_rows = [coordinates[i] for i in indices]
            if abs(determinant_2_or_3(coordinate_rows)) != 1:
                continue
            vectors = [candidates[i] for i in indices]
            height = max(abs(x) for row in vectors for x in row)
            candidate = (height, vectors, coordinate_rows, marker)
            if best is None or candidate[0] < best[0]:
                best = candidate
    assert best is not None
    return best[1], best[2], best[3]


def real_quotient_singular_values(
    A: int, B: int, T: int, q: int, image_rows: list[list[int]]
) -> list[float]:
    old = np.asarray(origin_matrix(A, B, T), dtype=float)
    nxt = np.asarray(origin_matrix(A, B, T + q)[T:], dtype=float)
    _, _, vh = np.linalg.svd(old, full_matrices=True)
    real_kernel = vh[T:, :].T
    image_basis = np.asarray(image_rows, dtype=float)
    normalized = np.linalg.solve(image_basis.T, nxt @ real_kernel)
    return list(np.linalg.svd(normalized, compute_uv=False))


def experiment(A: int, B: int, T: int, q: int) -> dict[str, object]:
    old = origin_matrix(A, B, T)
    enlarged = origin_matrix(A, B, T + q)
    kernel = saturated_kernel_rows(old)
    deeper = saturated_kernel_rows(enlarged)
    induced = read_on_kernel(enlarged[T:], kernel)
    factors = smith_factors(induced)
    assert len(factors) == q
    image_rows, raw_lifts = hnf_image_lifts(kernel, induced, q)
    assert fmpz_mat(deeper + raw_lifts).hnf() == fmpz_mat(kernel).hnf()

    # Reduce the exact image lifts modulo the exact deeper kernel.
    reduced_deeper = fmpz_mat(deeper).lll() if deeper else fmpz_mat(0, len(old[0]))
    reduced_rows = [
        [int(reduced_deeper[i, j]) for j in range(reduced_deeper.ncols())]
        for i in range(reduced_deeper.nrows())
    ]
    lifts = [babai_reduce(vector, reduced_rows) for vector in raw_lifts]

    graph_lifts, graph_coordinates, graph_marker = graph_lll_lifts(
        deeper, raw_lifts, q
    )

    old_mat = fmpz_mat(old)
    next_mat = fmpz_mat(enlarged[T:])
    for image, lift in zip(image_rows, lifts):
        column = fmpz_mat([[x] for x in lift])
        assert all(x == 0 for x in (old_mat * column).entries())
        assert [int(x) for x in (next_mat * column).entries()] == image
    for coordinate, lift in zip(graph_coordinates, graph_lifts):
        column = fmpz_mat([[x] for x in lift])
        expected_image = row_times_matrix(coordinate, image_rows)
        assert all(x == 0 for x in (old_mat * column).entries())
        assert [int(x) for x in (next_mat * column).entries()] == expected_image
    assert abs(determinant_2_or_3(graph_coordinates)) == 1

    singular = real_quotient_singular_values(A, B, T, q, image_rows)
    return {
        "A": A,
        "B": B,
        "T": T,
        "q": q,
        "rank_kernel": len(kernel),
        "smith": factors,
        "image_rows": image_rows,
        "raw_height": max(abs(x) for row in raw_lifts for x in row),
        "height": max(abs(x) for row in lifts for x in row),
        "graph_height": max(abs(x) for row in graph_lifts for x in row),
        "graph_marker": graph_marker,
        "l2max": max(sum(x * x for x in row) ** 0.5 for row in lifts),
        "sigma_max": singular[0],
        "sigma_min": singular[-1],
    }


def scan() -> list[dict[str, object]]:
    cases = []
    for B, T, q, largest_A in ((2, 6, 2, 8), (3, 8, 3, 11)):
        smallest_A = (T + q + B) // (B + 1) - 1
        for A in range(smallest_A, largest_A + 1):
            cases.append(experiment(A, B, T, q))
    return cases


def check_certificates(rows: list[dict[str, object]]) -> None:
    expected = [
        # A, Smith factors, Babai height, weighted-graph LLL height.
        # B=2, T=6, q=2, A=2,...,8
        (2, [4, 16], 19, 16),
        (3, [2, 2], 27, 23),
        (4, [2, 2], 20, 17),
        (5, [2, 2], 20, 17),
        (6, [2, 2], 20, 17),
        (7, [2, 2], 20, 17),
        (8, [2, 2], 20, 17),
        # B=3, T=8, q=3, A=2,...,11
        (2, [16, 144, 432], 495, 81),
        (3, [16, 48, 48], 120, 33),
        (4, [8, 24, 48], 75, 25),
        (5, [8, 24, 24], 42, 20),
        (6, [8, 24, 24], 42, 15),
        (7, [8, 24, 24], 42, 15),
        (8, [8, 24, 24], 42, 15),
        (9, [8, 24, 24], 42, 15),
        (10, [8, 24, 24], 42, 15),
        (11, [8, 24, 24], 42, 15),
    ]
    observed = [
        (row["A"], row["smith"], row["height"], row["graph_height"])
        for row in rows
    ]
    assert observed == expected

    # The new Z^A W^j columns are exactly zero on all k<T+q once A>=T+q.
    # Thus A=T+q-1 and A=T+q have canonically identical adjacent quotients.
    by_key = {(row["A"], row["B"], row["T"], row["q"]): row for row in rows}
    for B, T, q in ((2, 6, 2), (3, 8, 3)):
        first = by_key[(T + q - 1, B, T, q)]
        second = by_key[(T + q, B, T, q)]
        for key in ("smith", "height", "graph_height"):
            assert first[key] == second[key]
        for row in origin_matrix(T + q, B, T + q):
            for j in range(B + 1):
                assert row[j * (T + q + 1) + T + q] == 0

    # Redundancy helps substantially in the larger family, but it neither
    # forces unit lifts nor makes the HNF basis itself short.
    second_family = rows[7:]
    assert second_family[0]["graph_height"] == 81
    assert second_family[4]["graph_height"] == 15
    assert second_family[-1]["graph_height"] == 15
    assert second_family[-1]["raw_height"] > 10**8

    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "SMALL_SCALE_REDUNDANCY_IMPROVES_LIFT_HEIGHT:         TRUE",
        "EXACT_VISIBILITY_CUTOFF:                             A>=T+q-1",
        "EXTRA_A_AFTER_VISIBILITY_CUTOFF_IMPROVES_OPTIMUM:    FALSE",
        "UNIT_HEIGHT_FORCED_BY_REDUNDANCY:                    FALSE",
        "LLL_BABAI_CANDIDATES_GLOBALLY_MINIMAL:               NOT_CLAIMED",
        "ACTIVE_ADJACENT_PRIMITIVE_SMALL_SPLITTING:           OPEN",
        "SCHANUEL_PROVED:                                     FALSE",
    ):
        assert marker in text, marker


def print_scan(rows: list[dict[str, object]]) -> None:
    for row in rows:
        print(
            "A={A:2d} B={B} T={T:2d} q={q} K={rank_kernel:2d} "
            "Smith={smith!s:18s} raw={raw_height:8d} Babai={height:6d} "
            "graph={graph_height:6d}@{graph_marker:4d} l2={l2max:10.3f} "
            "sigma=[{sigma_min:.3e},{sigma_max:.3e}]".format(
                **row
            )
        )


if __name__ == "__main__":
    rows = scan()
    check_certificates(rows)
    print_scan(rows)
    print("T4_ACTIVE_ADJACENT_PRIMITIVE_SMALL_SPLITTING_EXPERIMENT=PASS")
    print("ACTIVE_ADJACENT_PRIMITIVE_SMALL_SPLITTING=OPEN")
    print("SCHANUEL_PROVED=FALSE")

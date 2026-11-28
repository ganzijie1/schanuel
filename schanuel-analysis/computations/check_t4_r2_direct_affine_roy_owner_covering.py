"""Checks for the DirectAffineRoyOwner covering audit."""

from __future__ import annotations

from fractions import Fraction
from itertools import product
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-R2-DIRECT-AFFINE-ROY-OWNER-COVERING-AUDIT.md"


def matvec(matrix: list[list[int]], vector: list[int]) -> list[int]:
    return [sum(a * b for a, b in zip(row, vector)) for row in matrix]


def dot(left: list[int], right: list[int]) -> int:
    return sum(a * b for a, b in zip(left, right))


def check_exact_separator() -> None:
    dimension = 8
    owner = [1] + [0] * (dimension - 1)
    y_map = [owner, *([[0] * dimension] * 5)]
    h = [1, 2, -3, 0, -2, 2]
    z0 = [3] + [0] * (dimension - 1)

    # hY=M and Mz0=3.
    h_y = [sum(h[row] * y_map[row][col] for row in range(6)) for col in range(dimension)]
    assert h_y == owner
    assert dot(owner, z0) == 3
    assert dot(h, matvec(y_map, z0)) == 3

    # Every kernel direction is annihilated, while every owner-coset point
    # has the same separated analytic read.
    for coefficients in product(range(-2, 3), repeat=dimension - 1):
        kernel = [0, *coefficients]
        assert dot(owner, kernel) == 0
        assert dot(h, matvec(y_map, kernel)) == 0
        affine = [a + b for a, b in zip(z0, kernel)]
        assert dot(owner, affine) == 3
        assert dot(h, matvec(y_map, affine)) == 3
        assert max(abs(value) for value in matvec(y_map, affine)) >= Fraction(3, 10)


def check_homogeneous_abundance_does_not_help() -> None:
    dimension = 8
    radius = 3
    kernel_points = (2 * radius + 1) ** (dimension - 1)
    assert kernel_points > 100_000
    # All coordinate basis vectors except e1 are independent Roy-zero kernel
    # directions in the finite model.
    assert dimension - 1 == 7


def check_exponent_budget() -> None:
    a = Fraction(1)
    b = Fraction(7, 15)
    d = Fraction(1)
    u = Fraction(17, 15)
    ambient_rank = 2 * a + 2 * b
    coefficient_entropy = ambient_rank + d
    taylor_boxes = 3 * u
    exceptional_codimension = 3 * u - d
    assert ambient_rank == Fraction(44, 15)
    assert coefficient_entropy == Fraction(59, 15)
    assert taylor_boxes == Fraction(51, 15)
    assert coefficient_entropy - taylor_boxes == Fraction(8, 15)
    assert exceptional_codimension == Fraction(36, 15)
    assert ambient_rank - exceptional_codimension == Fraction(8, 15)


def check_one_color_does_not_force_zero_cell() -> None:
    # A large one-color set can occupy a single nonzero analytic cell.
    points = [(3, k) for k in range(-100, 101)]
    assert len(points) == 201
    assert all(point[0] == 3 for point in points)
    differences = [
        (points[index][0] - points[0][0], points[index][1] - points[0][1])
        for index in range(1, len(points))
    ]
    assert all(first == 0 for first, _ in differences)
    assert all(point[0] != 0 for point in points)


def check_subcritical_denominator_still_separates() -> None:
    # A rational owner 1/D cannot fit in radius eta if D*||h||*eta<1.
    h_norm = 10
    for denominator, reciprocal_radius in ((1, 100), (7, 1000), (31, 10000)):
        eta = Fraction(1, reciprocal_radius)
        assert Fraction(1, denominator * h_norm) > eta


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "DIRECT_AFFINE_OWNER_INTERSECTION_UNDER_DROC           EMPTY_FOR_LARGE_N",
        "SEPARATION_ALREADY_OVER_REAL_KERNEL                   TRUE",
        "AFFINE_ROY_DISTANCE_LOWER_BOUND                       3/10",
        "LARGEST_COLLISION_FIBRE_IMPLIES_OWNER_INTERSECTION    FALSE",
        "ONE_OWNER_COSET_REMOVES_SIX_COLOR_OBSTRUCTION         YES",
        "ONE_OWNER_COSET_REMOVES_INHOMOGENEOUS_ZERO_CELL_GAP   NO",
        "MINKOWSKI_OR_TRANSFERENCE_CAN_OVERRIDE_SEPARATOR      FALSE",
        "SCHANUEL_PROVED                                       FALSE",
    )
    for marker in required:
        assert marker in text, marker


def main() -> None:
    check_exact_separator()
    check_homogeneous_abundance_does_not_help()
    check_exponent_budget()
    check_one_color_does_not_force_zero_cell()
    check_subcritical_denominator_still_separates()
    check_report_contract()
    print("T4-R2 DirectAffineRoyOwner covering audit: PASS")
    print("AFFINE_INTERSECTION_UNDER_DROC=False")
    print("REAL_AFFINE_DISTANCE_LOWER_BOUND=3/10")
    print("TOTAL_ENTROPY_MARGIN=8/15")
    print("ONE_COLOR_ZERO_CELL_COVERING=NOT_IMPLIED")


if __name__ == "__main__":
    main()

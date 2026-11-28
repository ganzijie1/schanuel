"""Exact global-height scans for arbitrary first-prolongation matrices."""

from __future__ import annotations

from random import Random

import sympy as sp

from tropical_plucker_scan import primitive_plucker_profile, prolongation_matrix_from_rows


T = sp.symbols("T")


def projective_entry_height(matrix: sp.Matrix) -> int:
    entries = [sp.Poly(entry, T) for entry in matrix if entry != 0]
    common = entries[0]
    for entry in entries[1:]:
        common = sp.gcd(common, entry)
        if common.degree() == 0:
            break
    return max(entry.degree() for entry in entries) - common.degree()


def defect(matrix: sp.Matrix) -> tuple[int, int]:
    full = prolongation_matrix_from_rows(matrix)
    profile_b = primitive_plucker_profile(full[1:, :], T)
    profile_a = primitive_plucker_profile(full, T)
    return profile_b["primitive_degree"] - profile_a["primitive_degree"], projective_entry_height(matrix)


def random_polynomial_scans() -> None:
    rng = Random(20261125)
    best = (-10**9, None, None)
    for _ in range(60):
        rows = []
        for _i in range(3):
            row = []
            for _j in range(3):
                coefficients = [rng.randrange(-3, 4) for _ in range(3)]
                if not any(coefficients):
                    coefficients[0] = 1
                row.append(sum(value * T**degree for degree, value in enumerate(coefficients)))
            rows.append(row)
        matrix = sp.Matrix(rows)
        current, height = defect(matrix)
        excess = current - height
        if excess > best[0]:
            best = (excess, current, matrix)
        if excess > 0:
            print(f"counterexample defect={current} height={height}\n{matrix}")
            raise AssertionError("global one-Lipschitz bound failed")
    print(f"random polynomial arcs: largest excess={best[0]} defect={best[1]}")


def cancellation_family() -> None:
    for order in (1, 2, 5):
        matrix = sp.Matrix([[1, 1], [1, 1 + T**order]])
        current, height = defect(matrix)
        print(f"cancellation n={order}: global defect={current} height={height}")
        assert current == height == order


if __name__ == "__main__":
    cancellation_family()
    random_polynomial_scans()

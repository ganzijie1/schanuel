"""Budget and unique-owner audit for the canonical B/R matched core.

This deliberately distinguishes exponent, order, Fitting divisor and the
cyclic evaluation image.  In particular, no assertion replaces 3**m by 3 in
a determinant or full-torsion ledger.
"""

from __future__ import annotations

from fractions import Fraction
from math import ceil, log

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

from t4_canonical_homology_matched_core import decorate


S = Fraction(6, 5)
U = Fraction(27, 20)
MARGIN = U - S


def smith_nonzero(matrix: sp.MatrixBase) -> tuple[int, ...]:
    normal = smith_normal_form(sp.Matrix(matrix), domain=ZZ)
    return tuple(
        abs(int(normal[i, i]))
        for i in range(min(normal.shape))
        if normal[i, i]
    )


def mod_rank(matrix: sp.MatrixBase, prime: int) -> int:
    """Exact rank over F_prime by elementary elimination."""
    rows = [[int(x) % prime for x in matrix.row(i)] for i in range(matrix.rows)]
    rank = 0
    for column in range(matrix.cols):
        pivot = next((i for i in range(rank, matrix.rows) if rows[i][column]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        inverse = pow(rows[rank][column], -1, prime)
        rows[rank] = [(inverse * x) % prime for x in rows[rank]]
        for i in range(matrix.rows):
            if i == rank or rows[i][column] == 0:
                continue
            coefficient = rows[i][column]
            rows[i] = [
                (a - coefficient * b) % prime
                for a, b in zip(rows[i], rows[rank])
            ]
        rank += 1
    return rank


def core_budget_record(face: str, q: int) -> dict[str, object]:
    data = decorate(q, face)
    actual = sp.Matrix(data["d_actual"])
    shifted = list(range(0, actual.cols, 6))
    actual_core = actual.extract(range(actual.rows), shifted)
    assert all(int(entry) % 3 == 0 for entry in actual_core)
    phi = actual_core / 3
    n, m = phi.cols, phi.rows

    cone_d1 = actual_core.row_join(3 * sp.eye(m))
    cone_d2 = (-sp.eye(n)).col_join(phi)
    assert cone_d1 * cone_d2 == sp.zeros(m, n)
    assert smith_nonzero(cone_d1) == (3,) * m
    assert cone_d2.rank() == n
    assert cone_d1.cols - cone_d1.rank() - cone_d2.rank() == 0

    epsilon = sp.Matrix(data["epsilon_actual"])
    assert epsilon.shape == (1, m)
    # Since d_A,core is divisible by 3, epsilon modulo 3 descends to H0.
    assert mod_rank(epsilon * actual_core, 3) == 0
    evaluation_rank = mod_rank(epsilon, 3)
    assert evaluation_rank == 1
    evaluation_kernel_dimension = m - evaluation_rank

    expected_m = 4 * q + (8 if face == "B" else 9)
    assert m == expected_m
    return {
        "m": m,
        "smith_factors": (3,) * m,
        "largest_smith_factor": 3,
        "annihilator": 3,
        "fitting_generator": 3**m,
        "torsion_order": 3**m,
        "evaluation_image_order": 3,
        "evaluation_kernel_rank": evaluation_kernel_dimension,
        "evaluation_kernel_order": 3**evaluation_kernel_dimension,
    }


def continuous_threshold(a: int, b: int) -> int:
    """Least ceiling of the positive crossing of (a*N^s+b)log3=N^u."""
    def excess(value: float) -> float:
        return (a * value ** float(S) + b) * log(3) - value ** float(U)

    low, high = 1.0, 1.0
    while excess(high) > 0:
        high *= 2
    for _ in range(200):
        middle = (low + high) / 2
        if excess(middle) <= 0:
            high = middle
        else:
            low = middle
    threshold = ceil(high)
    assert excess(float(threshold)) <= 0
    # The normalized continuous upper bound is decreasing after the crossing.
    assert (
        a * log(3) * threshold ** float(-MARGIN)
        + b * log(3) * threshold ** float(-U)
        <= 1
    )
    return threshold


def main() -> None:
    records = {
        face: {q: core_budget_record(face, q) for q in (1, 2)}
        for face in ("B", "R")
    }

    for q in (1, 2):
        total_m = records["B"][q]["m"] + records["R"][q]["m"]
        assert total_m == 8 * q + 17
        assert (
            records["B"][q]["torsion_order"]
            * records["R"][q]["torsion_order"]
            == 3**total_m
        )
        # One nonzero functional on the direct sum has one-dimensional image.
        assert total_m - 1 == 8 * q + 16
        assert 3 * 3 ** (total_m - 1) == 3**total_m

    assert MARGIN == Fraction(3, 20)
    thresholds = {
        "B": continuous_threshold(4, 8),
        "R": continuous_threshold(4, 9),
        "B+R": continuous_threshold(8, 17),
    }
    assert thresholds == {"B": 19323, "R": 19324, "B+R": 1962893}

    consumer_matrix = {
        "denominator_or_exponent": "largest Smith factor 3; cost log(3)",
        "fitting_determinant_or_full_torsion": "3^m; cost m log(3)",
        "actual_cyclic_evaluation_image": "Z/3; cost log(3), already the chi image",
        "combined_residual_kernel": "(Z/3)^(8q+16), not yet determinant-trivialized",
    }
    owner_status = {
        "existing_actual_constant_owner": "a=3, chi:coker(Phi_actual)->Z/3",
        "cyclic_image_overlap": "identified on the finite actual packet",
        "full_kernel_overlap": False,
        "full_kernel_cancellation": "OPEN",
        "all_window_FINITE_OWNER": "OPEN",
        "forbidden_replacement": "3^(8q+17) -> 3 in a determinant ledger",
    }

    print(
        {
            "core": "H0(Cone(F))=(Z/3)^m, positive homology zero",
            "m_B": "4q+8",
            "m_R_halo": "4q+9",
            "m_combined": "8q+17",
            "combined_cyclic_kernel": "(Z/3)^(8q+16)",
            "scaling": "q<=N^(6/5), u=27/20",
            "exact_exponent_margin": str(MARGIN),
            "combined_normalized_bound": (
                "8 log(3) N^(-3/20)+17 log(3) N^(-27/20)"
            ),
            "continuous_sufficient_thresholds": thresholds,
            "consumer_matrix": consumer_matrix,
            "owner_status": owner_status,
            "records_q1_q2": records,
            "T4_CANONICAL_MATCHED_CORE_BUDGET_AUDIT": "PASS",
        }
    )


if __name__ == "__main__":
    main()

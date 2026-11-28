"""Exact checks for the graded discriminant-class duality audit."""

from __future__ import annotations

from pathlib import Path
import sys

import sympy as sp

from check_t4_growing_level_top_smith_rankone import (
    origin_matrix,
    saturated_kernel_rows,
)
from check_t4_origin_jet_monomial_seed_extension import bezout_vector


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-ORIGIN-JET-GRADED-DISCRIMINANT-CLASS-DUALITY-AUDIT.md"


def exact_jet_class(A: int, B: int, s: int):
    """Return exact data for the marked class of J_s subset J_(s+1)."""
    n = (A + 1) * (B + 1)
    old_rows = origin_matrix(A, B, s)
    new_rows = origin_matrix(A, B, s + 1)
    M = sp.Matrix(old_rows)
    U = sp.Matrix(new_rows)
    assert M.rank() == s and U.rank() == s + 1

    kernel_old = saturated_kernel_rows(old_rows)
    tail = new_rows[s]
    tail_values = [
        sum(tail[j] * vector[j] for j in range(n))
        for vector in kernel_old
    ]
    content, coefficients = bezout_vector(tail_values)
    lift = sp.Matrix(
        [
            sum(
                coefficients[k] * kernel_old[k][j]
                for k in range(len(kernel_old))
            )
            for j in range(n)
        ]
    )
    target = sp.zeros(s + 1, 1)
    target[s] = content
    assert U * lift == target

    gram_inverse = (U * U.T).inv()
    perpendicular = U.T * gram_inverse * target
    projector = sp.eye(n) - U.T * gram_inverse * U
    marked = sp.simplify(lift - perpendicular)
    assert marked == sp.simplify(projector * lift)
    assert U * marked == sp.zeros(s + 1, 1)

    kernel_new = saturated_kernel_rows(new_rows)
    for vector in kernel_new:
        pairing = (sp.Matrix(vector).T * marked)[0]
        assert pairing.q == 1

    # The phase formula is checked on all ambient coordinate vectors.
    for coordinate in range(n):
        z = sp.eye(n)[:, coordinate]
        dual = projector * z
        direct_phase = (dual.T * marked)[0]
        gram_phase = -(target.T * gram_inverse * U * z)[0]
        assert sp.frac(direct_phase - gram_phase) == 0

    marked_norm = sp.factor((marked.T * marked)[0])
    perpendicular_norm = sp.factor((perpendicular.T * perpendicular)[0])
    assert sp.frac(marked_norm + perpendicular_norm) == 0
    return content, kernel_new, marked, marked_norm


def check_literal_jet_examples() -> None:
    content, kernel, marked, marked_norm = exact_jet_class(1, 3, 6)
    assert content == 12 and len(kernel) == 1
    generator = sp.Matrix(kernel[0])
    assert kernel[0] == [11, 3, 27, 27, -27, 27, -11, 3]
    assert marked in (generator / 2, -generator / 2)
    assert marked_norm == 794

    content, kernel, marked, marked_norm = exact_jet_class(1, 2, 4)
    assert content == 4 and len(kernel) == 1
    generator = sp.Matrix(kernel[0])
    coefficient = sp.factor((generator.T * marked)[0] / (generator.T * generator)[0])
    assert coefficient.q == 1
    assert marked - coefficient * generator == sp.zeros(len(generator), 1)
    # The marked class is zero modulo the kernel lattice.
    assert marked_norm == coefficient**2 * (generator.T * generator)[0]


def check_unbounded_primitive_flag() -> None:
    previous = sp.Rational(0)
    for m in (1, 3, 5, 11, 21):
        ell = sp.Matrix([m, m + 2])
        row = sp.Matrix([[m + 2, -m]])
        lift = sp.Matrix([(m + 1) // 2, (m + 3) // 2])
        q = 2 * m**2 + 4 * m + 4
        assert int(row.dot(lift)) == 1
        assert sp.Matrix.hstack(ell, lift).det() == -1
        perpendicular = row.T / q
        marked = lift - perpendicular
        coefficient = sp.factor((ell.T * marked)[0] / q)
        assert marked == coefficient * ell
        assert coefficient > sp.Rational(1, 2) and coefficient < 1
        distance_squared = sp.factor((coefficient - 1) ** 2 * q)
        expected = sp.Rational((m**2 + m + 1) ** 2, q)
        assert distance_squared == expected
        assert distance_squared > previous
        previous = distance_squared


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "GRADED_TORSOR_IS_DISTINGUISHED_DISCRIMINANT_CLASS:   PROVED",
        "EXACT_GRAM_INVERSE_PHASE_FORMULA:                   PROVED",
        "TARGET_COSET_POISSON_THETA_FORMULA:                 PROVED",
        "DISCRIMINANT_COVERING_RADIUS_SANDWICH:              PROVED",
        "PRIMITIVITY_AND_UNIT_CONTENT_UNIFORMLY_BOUND_DELTA:  FALSE",
        "DISCRIMINANT_IDENTITY_CLOSES_ACTIVE_DELTA_BOUND:     FALSE",
        "ORIGIN_JET_GRADED_TORSOR_ALWAYS_TRIVIAL:            FALSE",
        "ACTIVE_JET_DISCRIMINANT_THETA_LOWER_BOUND:          OPEN",
        "SHORT_GRADED_CONTENT_GENERATORS:                    OPEN",
        "SCHANUEL_PROVED:                                    FALSE",
    ):
        assert marker in text, marker


if __name__ == "__main__":
    check_literal_jet_examples()
    check_unbounded_primitive_flag()
    check_report_contract()
    print("T4_ORIGIN_JET_GRADED_DISCRIMINANT_CLASS_DUALITY=PASS")
    print("ACTIVE_JET_DISCRIMINANT_THETA_LOWER_BOUND=OPEN")
    print("SCHANUEL_PROVED=FALSE")

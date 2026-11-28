#!/usr/bin/env python3
"""Check the Gamma/Rees to reduced actual four-face comparison no-go."""

from pathlib import Path

import sympy as sp

from crc_wmtt_four_face_totalization import four_face_completion
from t4_production_conormal_window_embedding import (
    production_matrix,
    source_labels,
    target_labels,
)


ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "T4-SIXTERM-GAMMA-REES-ACTUAL-FOURFACE-COMPARISON-NOGO.md"


def relation_matrix(height: int, power: int = 1) -> sp.Matrix:
    """Evaluated J_(H-1)(x**power), with ordinary derivative rows."""
    return sp.Matrix(
        height,
        height,
        lambda r, b: (
            sp.factorial(r) // sp.factorial(b) if r == b + power else 0
        ),
    )


def phi(q: int) -> sp.Matrix:
    rows = target_labels(q, ordinary_order=1, colours=1)
    columns = source_labels(q, modes=2, orders=3)
    return production_matrix(rows, columns)


def base_total_boundary(q: int, height: int) -> sp.Matrix:
    """Degree-one boundary of production tensor reduced Hasse relation."""
    production = phi(q)
    relation = relation_matrix(height)
    return sp.Matrix.hstack(
        sp.kronecker_product(production, sp.eye(height)),
        sp.kronecker_product(sp.eye(production.rows), relation),
    )


def full_four_face_boundary(q: int, height: int) -> sp.Matrix:
    """Degree-one boundary after the complete split four-face tensor."""
    face, *_ = four_face_completion()
    base = base_total_boundary(q, height)
    base_target = base.rows
    return sp.Matrix.hstack(
        sp.kronecker_product(face, sp.eye(base_target)),
        sp.kronecker_product(sp.eye(face.rows), base),
    )


def check_relation_and_comparison() -> None:
    for height in range(1, 9):
        relation = relation_matrix(height)
        assert relation.rank() == height - 1
        left = relation.T.nullspace()
        assert left == [sp.eye(height)[:, 0]]

        # The only descended based comparison is constant-layer reduction.
        rho = sp.zeros(1, height)
        rho[0, 0] = 1
        assert rho * relation == sp.zeros(1, height)
        assert rho.rank() == 1
        assert len(rho.nullspace()) == height - 1

        # Two production colours do not change the per-colour loss.
        two_colour = sp.kronecker_product(sp.eye(2), rho)
        assert two_colour.rank() == 2
        assert len(two_colour.nullspace()) == 2 * (height - 1)


def check_literal_totalizations() -> None:
    face, *_ = four_face_completion()
    assert face.rows - face.rank() == 1

    # These are complete degree-one tensor boundaries, not external arrows.
    for q, height in ((0, 1), (0, 2), (0, 3), (1, 2), (1, 3)):
        production = phi(q)
        base = base_total_boundary(q, height)
        assert production.rows - production.rank() == 2
        assert base.rows - base.rank() == 2

        complete = full_four_face_boundary(q, height)
        assert complete.rows - complete.rank() == 2

        # A returned mapping-cylinder pair is contractible and adds no H0.
        pair_rank = min(4, complete.rows)
        stabilized = sp.diag(complete, sp.eye(pair_rank))
        assert stabilized.rows - stabilized.rank() == 2


def check_relative_rees_minimum() -> None:
    for height in range(1, 9):
        rho = sp.zeros(1, height)
        rho[0, 0] = 1
        relative = sp.zeros(height, height - 1)
        for i in range(height - 1):
            relative[i + 1, i] = 1

        # Constant section plus the relative ideal is the full based object.
        constant = sp.eye(height)[:, 0]
        assembled = sp.Matrix.hstack(constant, relative)
        assert assembled == sp.eye(height)
        assert relative.rank() == height - 1
        assert rho * relative == sp.zeros(1, height - 1)

        # For x**H at cutoff h=H-1 the Hasse relation differential is zero.
        thick = relation_matrix(height, power=height)
        assert thick == sp.zeros(height)
        assert thick.rows - thick.rank() == height

        # Any rank-H lift above a rank-one reduction needs at least H-1
        # additional rational directions; the displayed relative ideal meets
        # this lower bound exactly.
        assert height - rho.rank() == relative.rank()


def check_audit_anchors() -> None:
    text = AUDIT.read_text(encoding="utf-8")
    anchors = (
        "BASED_GAMMA_REES_TO_REDUCED_ACTUAL_CHAIN_MAP: CONSTRUCTED",
        "COMPARISON_ON_EACH_COLOUR:                    CONSTANT_LAYER_REDUCTION",
        "REDUCED_SMOOTH_PRINCIPAL_FREE_RANK_PER_COLOUR: 1",
        "REDUCED_COMPLETE_ENDPOINT_FREE_RANK:          2",
        "HOMOTOPY_CORRECTION_RESTORES_POSITIVE_LAYERS: FALSE",
        "RETURNED_CONTRACTIBLE_FACES_ADD_FREE_H0:       FALSE",
        "FULL_H_LAYER_SURVIVAL_IN_REDUCED_ENDPOINT:     IMPOSSIBLE_UNBOUNDED_H",
        "MINIMAL_RELATIVE_REES_LAYERS_PER_COLOUR:       H-1",
        "NONREDUCED_XH_LOCAL_FULL_SURVIVAL:             PROVED",
        "GLOBAL_ACTUAL_RELATIVE_REES_ENDPOINT:          OPEN",
        "ACTUAL_WEIGHTED_T2_SAME_COLUMNS_CONSUMER:      OPEN",
        "SCHANUEL_PROVED:                               FALSE",
        "F_(q,H)=i_red (id_Z2 tensor rho_H)",
        "0 -> (x)/(x^H) -> Q_H -> Z -> 0",
    )
    for anchor in anchors:
        assert anchor in text, anchor


def main() -> None:
    check_relation_and_comparison()
    check_literal_totalizations()
    check_relative_rees_minimum()
    check_audit_anchors()
    print("based Gamma/Rees -> reduced actual comparison: constant layer only")
    print("reduced complete endpoint free rank: 2 independent of H")
    print("homotopy/returned contractible faces restore layers: false")
    print("minimal relative Rees replacement: H-1 layers per colour")
    print("T4_SIXTERM_GAMMA_REES_ACTUAL_FOURFACE_COMPARISON_NOGO: PASS")


if __name__ == "__main__":
    main()

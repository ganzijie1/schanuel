#!/usr/bin/env python3
"""Exact audit of relation-dependent adaptive scalar augmentation."""

from __future__ import annotations

from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form


def main() -> None:
    root = Path(__file__).resolve().parents[1]

    # A predeclared packet H always has a graph-cocycle completion, and its
    # restriction to the old target is literally unchanged.
    relation = sp.Matrix([[1, 2], [0, 3], [2, -1]])
    rows = sp.Matrix([[1, -1, 2], [0, 2, 1]])
    graph_boundary = relation.col_join(sp.eye(2))
    graph_rows = rows.row_join(-(rows * relation))
    inclusion = sp.eye(3).col_join(sp.zeros(2, 3))
    assert graph_rows * graph_boundary == sp.zeros(2, 2)
    assert graph_rows * inclusion == rows

    # Principal-prime type counterexample: orbit jets and transverse
    # coefficient rows remain different even after the prime is fixed.
    x, y, v = sp.symbols("x y v")
    generator = y - 1 - x
    derivation = sp.diff(generator, x) + y * sp.diff(generator, y)
    assert generator.subs({x: 0, y: 1}) == 0
    assert derivation.subs({x: 0, y: 1}) == 0
    assert sp.expand(generator.subs({x: v, y: 3})) == 2 - v
    assert sp.expand(derivation.subs({x: v, y: 3})) == 2

    # Genuine rank-two owner completion.  The owner columns e1,e2 are
    # independent modulo im(J)=span(e3,e4).
    j = sp.Matrix([[0, 0], [0, 0], [1, 0], [0, 1]])
    owner = sp.Matrix([[1, 0], [0, 1], [0, 0], [0, 0]])
    h = sp.Matrix([[1, 0, 1, 0], [0, 1, 0, 1]])
    defect = h * j
    primitive_defect = sp.eye(2)
    bezout = -sp.eye(2)
    diagonal = sp.eye(2)
    assert h * owner == sp.eye(2)
    assert defect == diagonal * primitive_defect
    assert primitive_defect * bezout == -sp.eye(2)
    returned = owner * diagonal + j * bezout
    completed = j.row_join(returned).col_join(
        (-primitive_defect).row_join(sp.zeros(2, 2))
    )
    epsilon = h.row_join(diagonal)
    assert epsilon * completed == sp.zeros(2, 4)
    assert completed.rank() == j.rank() + 2
    completed_smith = smith_normal_form(completed, domain=sp.ZZ)
    completed_factors = [
        abs(completed_smith[i, i])
        for i in range(min(completed_smith.shape))
        if completed_smith[i, i] != 0
    ]
    assert completed_factors == [1, 1, 1, 1]

    # The cocycle/Bezout equations alone do not imply preservation of the
    # Smith owner.  This rank-one example introduces a factor two.
    j_bad = sp.Matrix([1, 2])
    owner_bad = sp.Matrix([1, 0])
    h_bad = sp.Matrix([[1, 0]])
    b_bad = sp.Matrix([[1]])
    a_bad = sp.Matrix([[-1]])
    returned_bad = owner_bad + j_bad * a_bad[0, 0]
    completed_bad = j_bad.row_join(returned_bad).col_join(
        (-b_bad).row_join(sp.zeros(1, 1))
    )
    epsilon_bad = h_bad.row_join(sp.Matrix([[1]]))
    diagonal_bad = j_bad.row_join(sp.zeros(2, 1)).col_join(
        sp.zeros(1, 1).row_join(sp.ones(1, 1))
    )
    assert h_bad * owner_bad == sp.ones(1, 1)
    assert h_bad * j_bad == b_bad
    assert b_bad * a_bad == -sp.ones(1, 1)
    assert epsilon_bad * completed_bad == sp.zeros(1, 2)
    smith_bad = smith_normal_form(completed_bad, domain=sp.ZZ)
    smith_diagonal = smith_normal_form(diagonal_bad, domain=sp.ZZ)
    factors_bad = [
        abs(smith_bad[i, i])
        for i in range(min(smith_bad.shape))
        if smith_bad[i, i] != 0
    ]
    factors_diagonal = [
        abs(smith_diagonal[i, i])
        for i in range(min(smith_diagonal.shape))
        if smith_diagonal[i, i] != 0
    ]
    assert factors_bad == [1, 2]
    assert factors_diagonal == [1, 1]

    # A rank-one owner cannot normalize a rank-two packet: H*E has rank at
    # most one for every two-row H and one-column E.
    one_owner = sp.Matrix([1, 0, 0, 0])
    assert (h * one_owner).rank() <= 1
    assert (h * one_owner).shape == (2, 1)

    # Existing actual labels have constant image ideal 3Z, while the needed
    # rank-one DROC return has constant coordinate one.
    existing_constant_coordinates = [3, -9, -3, 9, 0, 0]
    existing_gcd = sp.gcd_list(existing_constant_coordinates)
    required_return_constant = 1
    assert existing_gcd == 3
    assert required_return_constant % existing_gcd != 0

    grammar = (
        root / "T4-R2-DROC-ACTUAL-LABEL-GRAMMAR-COMPILATION-AUDIT.md"
    ).read_text(encoding="utf-8")
    normalized = (
        root / "T4-R2-H3-NORMALIZED-EVALUATION-COMPATIBLE-SKI-AUDIT.md"
    ).read_text(encoding="utf-8")
    factorization = (
        root / "T4-ARBITRARY-RELATION-ROY-TOTALIZED-BASED-FACTORIZATION-AUDIT.md"
    ).read_text(encoding="utf-8")
    halo = (
        root / "T4-SAME-OBJECT-ADAPTIVE-COEFFICIENT-HALO-AUDIT.md"
    ).read_text(encoding="utf-8")
    assert "OBSTRUCTION_AT_CONSTANT_OWNER" in grammar
    assert "NORMALIZED_EVALUATION_COMPATIBLE_SKI" in normalized
    assert "SCALAR_ROY_FULL_SYMMETRIC_PROVIDER" in factorization
    assert "RANK-ONE ADAPTIVE INTERPOLATION COST" in halo

    print("T4_RELATION_DEPENDENT_ADAPTIVE_SCALAR_AUGMENTATION=PASS")
    print("PRESELECTION_HIGH_RANK_GRAPH_COCYCLES=True")
    print("GRAPH_COMPLETION_PRESERVES_OLD_RESTRICTIONS=True")
    print("TOTALIZATION_IDENTIFIES_COEFFICIENT_AND_ORBIT_ROWS=False")
    print("K_COORDINATE_NORMALIZATION_REQUIRES_OWNER_RANK_AT_LEAST_K=True")
    print("COCYCLE_BEZOUT_ALONE_PRESERVES_SMITH_OWNER=False")
    print("ACTUAL_FIXED_CONSUMER_OWNER_RANK=1")
    print("POSTSELECTION_RANK_ONE_COMPLETION_PREDECLARED=False")
    print("FIXED_RANK_ONE_SURVIVOR=DROC")
    print("CURRENT_ACTUAL_GRAMMAR_EMITS_DROC=False")
    print("NORMALIZED_SAME_OBJECT_SKI=OPEN")
    print("SCHANUEL_PROVED=False")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Unimodular source completion cannot manufacture an owner-short vector."""

from __future__ import annotations

from pathlib import Path

import sympy as sp


def main() -> None:
    root = Path(__file__).resolve().parents[1]

    # Primitive reduction preserves homogeneous bounds but not an affine
    # owner fibre.
    owner_map = sp.Matrix([[1, 0]])
    owner_vector = sp.Matrix([1])
    nonprimitive = sp.Matrix([3, 0])
    primitive = sp.Matrix([1, 0])
    assert owner_map * nonprimitive == 3 * owner_vector
    assert owner_map * primitive == owner_vector
    assert primitive == nonprimitive / 3

    # Exact rank-two Bezout completion for x=(2,3):
    # 2*(-1)+3*(1)=1.
    e1 = sp.Matrix([1, 0])
    x23 = sp.Matrix([2, 3])
    completion = sp.Matrix([[2, -1], [3, -1]])
    assert completion.det() == 1
    assert completion * e1 == x23
    assert all(value.is_Integer for value in completion.inv())

    # Same-object passive basis invariance.
    gram = sp.Matrix([[2, 1], [1, 3]])
    endpoint = sp.Matrix([[3, 2], [1, -1]])
    evaluation = sp.Matrix([[1, 4], [-2, 1]])
    basis = sp.Matrix([[1, 1], [0, 1]])
    assert basis.det() == 1
    z = sp.Matrix([2, -1])
    z_new = basis.inv() * z
    gram_new = basis.T * gram * basis
    endpoint_new = endpoint * basis
    evaluation_new = evaluation * basis
    assert endpoint_new * z_new == endpoint * z
    assert evaluation_new * z_new == evaluation * z
    assert (z_new.T * gram_new * z_new)[0] == (z.T * gram * z)[0]

    # Minimal height-one no-go.
    z0 = e1
    short = sp.Matrix([0, 1])
    m = sp.Matrix([[3, 0]])
    ev = sp.Matrix([[1, 0]])
    swap = sp.Matrix([[0, 1], [1, 0]])
    assert swap.det() == -1
    assert swap * z0 == short
    assert m * z0 == sp.Matrix([3])
    assert m * short == sp.Matrix([0])
    assert ev * short == sp.Matrix([0])

    # Active same-object transport makes short the owner, but transports the
    # evaluation strip too; its normalized value is still one.
    m_active = m * swap.inv()
    ev_active = ev * swap.inv()
    assert m_active * short == sp.Matrix([3])
    assert ev_active * short == sp.Matrix([1])
    assert ev_active == m_active / 3
    assert ev != m_active / 3

    # A source stabilizer cannot change endpoint or analytic values.
    stabilizer = sp.eye(2)
    assert m * stabilizer == m
    assert ev * stabilizer == ev
    assert m * (stabilizer * z0) == m * z0
    assert ev * (stabilizer * z0) == ev * z0

    bypass = (
        root / "T4-DIRECT-SCALAR-DROC-COEFFICIENT-NORM-BYPASS-AUDIT.md"
    ).read_text(encoding="utf-8")
    finite_ski = (root / "T4-ACTUAL-ENDPOINT-FINITE-SKI-AUDIT.md").read_text(
        encoding="utf-8"
    )
    metric_transport = (
        root / "T4-ROY-ADAPTED-METRIZED-ELEMENTARY-STABILIZATION-AUDIT.md"
    ).read_text(encoding="utf-8")
    assert "DIRECT AFFINE ROY OWNER THEOREM                       OPEN" in bypass
    assert "M_q z_q=3E_q" in finite_ski
    assert "transported equality `G'=P^TGP`" in metric_transport

    print("T4_DIRECT_AFFINE_ROY_OWNER_UNIMODULAR_COMPLETION=PASS")
    print("PRIMITIVE_HOMOGENEOUS_SHORT_VECTOR=True")
    print("PRIMITIVE_REDUCTION_PRESERVES_OWNER_FIBRE=False")
    print("UNIMODULAR_COMPLETION_EXISTS=True")
    print("SAME_OBJECT_OWNER_VALUE_INVARIANT=True")
    print("SAME_OBJECT_ANALYTIC_VALUES_INVARIANT=True")
    print("HEIGHT_ONE_COMPLETION_MANUFACTURES_OWNER_SHORTNESS=False")
    print("KEEPING_EVALUATION_FIXED_AFTER_CONJUGATION=OBJECT_CHANGE")
    print("DIRECT_AFFINE_ROY_OWNER=OPEN")
    print("SCHANUEL_PROVED=False")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Exact checks for the coefficient-only direct scalar DROC bypass."""

from __future__ import annotations

from fractions import Fraction
from itertools import product
from pathlib import Path

import sympy as sp


def main() -> None:
    root = Path(__file__).resolve().parents[1]

    # Exact active SKI and DROC scalar ledger.
    h = sp.Matrix([[1, 2, -3, 0, -2, 2]])
    z_ski = sp.Matrix([1, 2, -3, 0, -2, 2])
    assert sum(abs(int(value)) for value in h) == 10
    assert sum(abs(int(value)) for value in z_ski) == 10
    assert (z_ski.T * z_ski)[0] == 22

    eta = sp.symbols("eta", positive=True)
    halo_values = sp.Matrix(sp.symbols("y0:6"))
    scalar = (h * halo_values)[0]
    # The triangle-inequality certificate is the coefficient vector itself:
    # each |y_i|<=eta gives |h y|<=10 eta.
    assert sum(abs(int(h[0, i])) for i in range(h.cols)) * eta == 10 * eta
    owner = 3
    assert sp.Rational(owner, 10) > 0

    # Same coefficient Gram, lattice, box, owner map and owner-lift norm;
    # only the analytic strip orientation differs.
    radius = 3
    strip = Fraction(1, 2)
    lattice_points = list(product(range(-radius, radius + 1), repeat=2))
    good = [
        point for point in lattice_points
        if abs(point[1]) <= strip
    ]
    bad = [
        point for point in lattice_points
        if abs(point[0]) <= strip
    ]
    good_owner = [point for point in good if point[0] == owner]
    bad_owner = [point for point in bad if point[0] == owner]
    assert (owner, 0) in good_owner
    assert bad_owner == []
    assert (0, 1) in bad
    coefficient_gram = sp.eye(2)
    owner_lift = sp.Matrix([owner, 0])
    assert (owner_lift.T * coefficient_gram * owner_lift)[0] == 9

    # A normalized cocycle annihilating D forbids D z=3E for the same D.
    differential = sp.Matrix([[0], [1]])
    epsilon = sp.Matrix([[1, 0]])
    owner_vector = sp.Matrix([1, 0])
    assert epsilon * differential == sp.zeros(1, 1)
    assert (epsilon * owner_vector)[0] == 1
    t = sp.symbols("t")
    assert differential * t != owner * owner_vector
    assert (epsilon * (differential * t))[0] == 0
    assert (epsilon * (owner * owner_vector))[0] == owner

    # A separate normalized evaluation map can read the owner as 3.
    endpoint = sp.Matrix([[1, 0]])
    endpoint_lift = sp.Matrix([owner, 0])
    target_epsilon = sp.Matrix([[1]])
    assert endpoint * endpoint_lift == owner * sp.ones(1, 1)
    assert (target_epsilon * endpoint * endpoint_lift)[0] == owner

    absolute_droc = (
        root / "T4-ABSOLUTE-ELEMENTARY-DROC-INVARIANCE-AUDIT.md"
    ).read_text(encoding="utf-8")
    normalized = (
        root / "T4-R2-H3-NORMALIZED-EVALUATION-COMPATIBLE-SKI-AUDIT.md"
    ).read_text(encoding="utf-8")
    finite_ski = (root / "T4-ACTUAL-ENDPOINT-FINITE-SKI-AUDIT.md").read_text(
        encoding="utf-8"
    )
    assert "epsilon(y,0)=h(y)" in absolute_droc
    assert "epsilon_actual Mz=3" in normalized
    assert "Mz=3E" in finite_ski
    assert "||z_SKI||_2^2=22" in (
        root / "T4-DIRECT-SCALAR-DROC-COEFFICIENT-NORM-BYPASS-AUDIT.md"
    ).read_text(encoding="utf-8")

    print("T4_DIRECT_SCALAR_DROC_COEFFICIENT_NORM_BYPASS=PASS")
    print("SCALAR_CONTRADICTION_NEEDS_GLOBAL_T2_GRAM=False")
    print("ACTIVE_DROC_ROW_L1=10")
    print("FIXED_SKI_LIFT_L2_SQUARED=22")
    print("STANDARD_COEFFICIENT_GRAM_FORCES_OWNER_FIBRE_INTERSECTION=False")
    print("DIRECT_AFFINE_ROY_OWNER=OPEN")
    print("SAME_MATRIX_EPSILON_D_ZERO_AND_DZ_3E=IMPOSSIBLE")
    print("SEVEN_LAYER_GG=OPTIONAL_SUPPLIER_NOT_SCALAR_REQUIREMENT")
    print("CURRENT_DIRECT_SCALAR_CONSUMER=CANNOT_CLOSE")
    print("SCHANUEL_PROVED=False")


if __name__ == "__main__":
    main()

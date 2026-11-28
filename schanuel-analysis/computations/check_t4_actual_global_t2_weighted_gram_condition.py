#!/usr/bin/env python3
"""Exact audit of the missing global T2 weighted-Gram condition bound."""

from __future__ import annotations

from itertools import combinations
from pathlib import Path

import sympy as sp


VECTOR_WEIGHTS = (0, 1, 2, 3, -1, 0, 1, 2, 3, 2)


def scalar_residual_assembly(window_count: int, transfer: int) -> sp.Matrix:
    """Unit lower-triangular adjacent-window assembly in scalar fibres."""
    return sp.Matrix(
        window_count,
        window_count,
        lambda row, col: transfer ** (row - col) if col <= row else 0,
    )


def main() -> None:
    root = Path(__file__).resolve().parents[1]

    # Local seven-layer weight scale: pairwise exterior weights and Gram
    # exponents have spread 14.
    exterior_weights = tuple(
        VECTOR_WEIGHTS[i] + VECTOR_WEIGHTS[j]
        for i, j in combinations(range(10), 2)
    )
    gram_exponents = tuple(-2 * weight for weight in exterior_weights)
    assert len(gram_exponents) == 45
    assert min(gram_exponents) == -12
    assert max(gram_exponents) == 2
    assert max(gram_exponents) - min(gram_exponents) == 14

    # Perfectly conditioned fibre metric does not control the assembly map.
    q = sp.symbols("q", positive=True)
    assembly_q = sp.diag(1, 1 / q)
    local_gram = sp.eye(2)
    global_q = sp.simplify(assembly_q.T * local_gram * assembly_q)
    assert global_q == sp.diag(1, q**-2)
    assert sp.simplify(global_q[0, 0] / global_q[1, 1]) == q**2

    # The invisible complement can carry the same uncontrolled loss.
    visible = sp.Matrix([[1, 0]])
    complement = sp.Matrix([[0, 1 / q]])
    stacked = visible.col_join(complement)
    complement_gram = visible.T * visible + complement.T * complement
    assert stacked.det() == 1 / q
    assert complement_gram == sp.diag(1, q**-2)

    # The abstract residual recurrence can be exponentially ill-conditioned
    # with identity local Grams and fixed transfer 2.
    windows = 7
    adjacent = scalar_residual_assembly(windows, 2)
    adjacent_gram = adjacent.T * adjacent
    assert adjacent.det() == 1
    assert adjacent_gram.det() == 1
    e0 = sp.eye(windows)[:, 0]
    first_column_energy = (e0.T * adjacent_gram * e0)[0]
    assert first_column_energy == (4**windows - 1) // 3

    # General joint frame identity G=B^T B for a nontrivial exact example.
    fibre_gram = sp.diag(2, 3)
    assembly = sp.Matrix([[1, 2, 0], [0, 1, 0]])
    complement_factor = sp.Matrix([[0, 0, 5]])
    global_gram = assembly.T * fibre_gram * assembly + complement_factor.T * complement_factor
    square_root = sp.diag(sp.sqrt(2), sp.sqrt(3))
    frame = (square_root * assembly).col_join(complement_factor)
    assert sp.simplify(frame.T * frame - global_gram) == sp.zeros(3)
    assert global_gram.det() > 0

    # Exact source pullback: energies agree after the based source map.
    source_map = sp.Matrix([[1, 1], [0, 1], [1, -1]])
    pulled = source_map.T * global_gram * source_map
    test_vector = sp.Matrix([2, -3])
    assert (test_vector.T * pulled * test_vector)[0] == (
        (source_map * test_vector).T * global_gram * (source_map * test_vector)
    )[0]

    # A fixed rank-one shear has unbounded distortion in a weak metric
    # direction: tau^2=q^2 and the exact generalized polynomial follows.
    weighted = sp.diag(1, q**-2)
    e0_2 = sp.Matrix([1, 0])
    v = sp.Matrix([0, 1])
    shear = sp.eye(2) + e0_2 * v.T
    shear_pullback = shear.T * weighted * shear
    tau_squared = sp.simplify(
        (e0_2.T * weighted * e0_2)[0] * (v.T * weighted.inv() * v)[0]
    )
    assert tau_squared == q**2
    t = sp.symbols("t")
    generalized = sp.factor((shear_pullback - t * weighted).det() / weighted.det())
    assert sp.expand(generalized - (t**2 - (q**2 + 2) * t + 1)) == 0

    # Existing sources explicitly declare that the actual global object and
    # the linear source-to-seven-layer assembly are absent.
    typed = (root / "T4-ACTUAL-TO-WEIGHTED-GRAM-TYPED-INTERFACE.md").read_text(
        encoding="utf-8"
    )
    growing = (root / "T2-T4-GROWING-WEIGHTED-SKI-ASSEMBLY-AUDIT.md").read_text(
        encoding="utf-8"
    )
    local = (root / "T2-SEVEN-LAYER-INTEGRAL-LATTICE-BUNDLE-AUDIT.md").read_text(
        encoding="utf-8"
    )
    assert "stabilized weighted source Gram and assembly:      open" in typed
    assert "not a linear observation" in growing
    assert "not yet the determinant tower's `G_T2,N`" in local

    print("T4_ACTUAL_GLOBAL_T2_WEIGHTED_GRAM_CONDITION=PASS")
    print("GLOBAL_G_T2_TYPED=False")
    print("LOCAL_GRAM_CONDITION_EXPONENT=14")
    print("LOCAL_KAPPA_IMPLIES_GLOBAL_KAPPA=False")
    print(f"SCALAR_CHAIN_WINDOWS={windows}")
    print(f"SCALAR_CHAIN_RAYLEIGH_LOWER_BOUND={first_column_energy}")
    print("KERNEL_COMPLEMENT_SCALE_CONTROL=MISSING")
    print("RANK_ONE_SHEAR_ADDS_NEW_GATE=False_CONDITIONAL_ON_GLOBAL_G")
    print("ACTUAL_WEIGHTED_CONSUMER=CANNOT_CLOSE")
    print("SCHANUEL_PROVED=False")


if __name__ == "__main__":
    main()

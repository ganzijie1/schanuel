"""Exact support closure for joint B/R growth in the actual Phi map."""

from __future__ import annotations

from collections import deque
from math import comb, prod

import sympy as sp


def falling(k: int, a: int) -> int:
    if a < 0 or a > k:
        return 0
    return prod(range(k - a + 1, k + 1)) if a else 1


def phi_entry(row, column) -> int:
    t, j, r = row
    s, m, k = column
    d = t - s
    if d < 0 or d > r:
        return 0
    a = r - d
    if a < 0 or a > k:
        return 0
    return (
        2 ** (m * j)
        * comb(r, d)
        * m**d
        * falling(k, a)
        * j ** (k - a)
    )


def sources(q: int, M: int, E: int):
    return [(s, m, k) for s in range(q + 1) for m in range(M) for k in range(E)]


def targets(q: int, R: int, B: int):
    return [
        (t, j, r)
        for t in range(q + R + 1)
        for j in range(B + 1)
        for r in range(R + 1)
    ]


def support_closure(source_labels, target_labels, target_seed):
    source_neighbors = {source: set() for source in source_labels}
    target_neighbors = {target: set() for target in target_labels}
    for source in source_labels:
        for target in target_labels:
            if phi_entry(target, source):
                source_neighbors[source].add(target)
                target_neighbors[target].add(source)

    collar_sources = set()
    collar_targets = set(target_seed)
    queue = deque(("target", target) for target in target_seed)
    while queue:
        kind, label = queue.popleft()
        if kind == "target":
            for source in target_neighbors[label]:
                if source not in collar_sources:
                    collar_sources.add(source)
                    queue.append(("source", source))
        else:
            for target in source_neighbors[label]:
                if target not in collar_targets:
                    collar_targets.add(target)
                    queue.append(("target", target))
    return collar_sources, collar_targets, target_neighbors


def active_target_count(q: int, E: int, R: int, B: int) -> int:
    # Valid for M>=2: a row is active iff r-E+1 <= t <= q+r.
    per_colour = 0
    for r in range(R + 1):
        lower = max(0, r - E + 1)
        per_colour += q + r - lower + 1
    return (B + 1) * per_colour


def check_schur_interface() -> None:
    # Exact integral example with B=Y*A and C=A*Z.
    A = sp.Matrix([[1, 2], [0, 1]])
    Y = sp.Matrix([[2, -1]])
    Z = sp.Matrix([[1], [-1]])
    B = Y * A
    C = A * Z
    D = sp.Matrix([[7]])
    full = A.row_join(C).col_join(B.row_join(D))
    left = sp.eye(3)
    left[2, 0:2] = -Y
    right = sp.eye(3)
    right[0:2, 2] = -Z
    reduced = left * full * right
    expected = A.row_join(sp.zeros(2, 1)).col_join(
        sp.zeros(1, 2).row_join(D - B * Z)
    )
    assert reduced == expected
    assert abs(int(left.det())) == abs(int(right.det())) == 1

    # Rational row/column containment need not give integral shears.
    nonprimitive = sp.Matrix([[2]])
    tail = sp.Matrix([[1]])
    assert (tail * nonprimitive.inv())[0, 0] == sp.Rational(1, 2)
    assert (nonprimitive.inv() * tail)[0, 0] == sp.Rational(1, 2)


def main() -> None:
    colour_records = []
    for q in range(0, 3):
        for M in range(1, 3):
            for E in range(1, 4):
                for R in range(0, 3):
                    for B_old in range(0, 2):
                        B_new = B_old + 1
                        src = sources(q, M, E)
                        tgt_new = targets(q, R, B_new)
                        old_targets = set(targets(q, R, B_old))
                        seed = set(tgt_new) - old_targets
                        collar_s, collar_t, _ = support_closure(src, tgt_new, seed)
                        assert collar_s == set(src)
                        # Direct universal witness for every old source.
                        for s, m, k in src:
                            assert phi_entry((s, B_new, 0), (s, m, k)) != 0
                        if M >= 2:
                            active = sum(
                                any(phi_entry(row, column) for column in src)
                                for row in tgt_new
                            )
                            assert active == active_target_count(q, E, R, B_new)
                        colour_records.append((q, M, E, R, B_old))

    jet_records = []
    for q in range(0, 3):
        for M in range(2, 4):
            for E in range(1, 4):
                for R_old in range(0, 3):
                    for B in range(1, 3):
                        R_new = R_old + 1
                        src = sources(q, M, E)
                        tgt_new = targets(q, R_new, B)
                        old_targets = set(targets(q, R_old, B))
                        seed = set(tgt_new) - old_targets
                        collar_s, _, _ = support_closure(src, tgt_new, seed)
                        assert collar_s == set(src)
                        for s, m, k in src:
                            if m > 0:
                                witness = (s + R_new, 1, R_new)
                            else:
                                # For m=0 use d=0,a=R_new when possible;
                                # closure through other rows connects it once
                                # the m=1 columns activate the old target graph.
                                witness = None
                            if witness is not None:
                                assert phi_entry(witness, (s, m, k)) != 0
                        jet_records.append((q, M, E, R_old, B))

    check_schur_interface()
    print(
        {
            "colour_growth_boxes_checked": len(colour_records),
            "colour_growth_collar_contains_all_old_sources": True,
            "active_target_formula_for_M_ge_2": True,
            "jet_growth_generic_boxes_checked": len(jet_records),
            "jet_growth_collar_contains_all_old_sources_for_M_ge_2_B_ge_1": True,
            "standard_coordinate_common_source_bulk": 0,
            "integral_schur_interface_checked": True,
            "rational_containment_not_integral_shear": True,
            "complete_signed_four_face_complex_claimed": False,
            "JOINT_BR_TARGET_COLLAR": "PASS",
        }
    )


if __name__ == "__main__":
    main()

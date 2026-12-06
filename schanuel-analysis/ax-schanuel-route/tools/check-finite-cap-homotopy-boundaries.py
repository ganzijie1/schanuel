"""Audit finite honest-source boundaries of the cross-weight cap arrows.

The infinite generating-function ratios are correct.  This checker tests
whether their target labels remain in the actual finite honest source fan.
"""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path

import sympy as sp


HERE = Path(__file__).resolve().parent


def load_boundary():
    path = HERE / "check-general-stable-boundary-symbol.py"
    spec = importlib.util.spec_from_file_location("boundary_fan", path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


BOUNDARY = load_boundary()


def fan(page: int) -> tuple[int, int, set[tuple[int, int, int, int]]]:
    D = 2 * page + 1
    B = page * page + 3 * page + 1
    labels = {
        (u, a, r, v)
        for u in range(B)
        for a in range(D + 1)
        for r in range(a + 1)
        for v in range((D - a - r) // 2 + 1)
    }
    return D, B, labels


def targets(label: tuple[int, int, int, int]):
    u, a, r, v = label
    return {
        "S": (u + 1, a + 1, r, v),
        "R": (u, a, r + 1, v),
        "H": (u, a - 1, r, v + 1),
    }


def truncated_t_matrix(B: int) -> sp.Matrix:
    """Multiplication by log(1+T) on Q[T]/(T^B)."""
    matrix = sp.zeros(B)
    for source_degree in range(B):
        for shift in range(1, B - source_degree):
            matrix[source_degree + shift, source_degree] = sp.Rational(
                (-1) ** (shift - 1), shift
            )
    return matrix


def audit(page: int):
    D, B, labels = fan(page)
    nonterminal = [z for z in labels if z[1] + z[2] + 2 * z[3] < D]

    dead = []
    bad_h_claim = []
    for label in sorted(nonterminal):
        arrow_targets = targets(label)
        available = {name: target in labels for name, target in arrow_targets.items()}
        if not any(available.values()):
            dead.append((label, arrow_targets))
        if label[1] >= 1 and arrow_targets["H"] not in labels:
            bad_h_claim.append((label, arrow_targets["H"]))

    expected_dead = {
        (B - 1, a, a, v)
        for a in range(D + 1)
        for v in range((D - 2 * a - 1) // 2 + 1)
        if 2 * a + 2 * v < D
    }
    assert {label for label, _ in dead} == expected_dead
    assert len(dead) == (page + 1) * (page + 2) // 2

    # The smallest dead label is present even in the saturated source chart.
    honest_types = tuple(
        (a, r, v)
        for a in range(D + 1)
        for r in range(a + 1)
        for v in range((D - a - r) // 2 + 1)
    )
    chart = BOUNDARY.saturated_chart(page, honest_types)
    assert (0, 0, 0) in chart
    assert (B - 1, 0, 0, 0) in labels

    # The common t shift is nilpotent at the finite source wall.  Its kernel
    # is the terminal source coordinate, so the formula h_x(xF)=F cannot be
    # independent of the representative F.
    shift = truncated_t_matrix(B)
    terminal = sp.zeros(B, 1)
    terminal[B - 1, 0] = 1
    assert shift.rank() == B - 1
    assert shift * terminal == sp.zeros(B, 1)
    assert terminal != sp.zeros(B, 1)

    # At u=B-1 the S channel is absent.  For the normalized R/H boundary
    # map, R has a preimage exactly on target types r>=1 and H exactly on
    # target types v>=1.  The normalized cokernel is therefore the pure-a
    # axis.  Targets with r,v>=1 carry one R/H syzygy.
    types = {
        (a, r, v)
        for a in range(D + 1)
        for r in range(a + 1)
        for v in range((D - a - r) // 2 + 1)
    }
    r_targets = set()
    h_targets = set()
    for a, r, v in types:
        cap = a + r + 2 * v
        if cap >= D:
            continue
        r_target = (a, r + 1, v)
        h_target = (a - 1, r, v + 1)
        if r < a and r_target in types:
            r_targets.add(r_target)
        if r < a and h_target in types:
            h_targets.add(h_target)
    assert r_targets == {kind for kind in types if kind[1] >= 1}
    assert h_targets == {kind for kind in types if kind[2] >= 1}
    normalized_cokernel = types - (r_targets | h_targets)
    pure_a = {(a, 0, 0) for a in range(D + 1)}
    assert normalized_cokernel == pure_a
    overlap_syzygies = r_targets & h_targets
    assert overlap_syzygies == {
        kind for kind in types if kind[1] >= 1 and kind[2] >= 1
    }

    return {
        "page": page,
        "D": D,
        "B": B,
        "first_dead": dead[0],
        "dead_nonterminal_count": len(dead),
        "first_H_counterexample": bad_h_claim[0],
        "t_shift_rank": shift.rank(),
        "t_shift_kernel_dimension": B - shift.rank(),
        "normalized_boundary_cokernel": sorted(normalized_cokernel),
        "RH_syzygy_count": len(overlap_syzygies),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("pages", nargs="*", type=int, default=list(range(1, 9)))
    args = parser.parse_args()
    for page in args.pages:
        print(audit(page))
    print("finite cap homotopy boundary audit: counterexample certified")

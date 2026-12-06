#!/usr/bin/env python3
"""Exact Q audit of Ferrers survivors against actual Hermite row spaces.

For every vertex (c,H), construct the literal row relation

    P(D)^r [s^H](1+sz)^c T(s,z),

where r=mu(c,H)+1.  At a radial cutoff, compare the span of all such
vertices with the one-survivor-per-H Morse skeleton.  The survivors are
then grouped by their actual annihilator depth.  All rank computations are
over Q; all columns are also evaluated on the original centered Hermite
matrix.
"""

from __future__ import annotations

import importlib.util
from fractions import Fraction
from math import comb, factorial
from pathlib import Path

from flint import fmpq, fmpq_mat


HERE = Path(__file__).resolve().parent


def load(filename: str, name: str):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


LAYER = load("check-all-layerwise-chart-chains.py", "corner_grading_layers")
BASE = LAYER.BASE


def mu(c: int, H: int) -> int:
    return min(H, max(H - c - 1, (H + c) // 2))


def annihilator_depth(c: int, H: int) -> int:
    return mu(c, H) + 1


def vertex_relation(degree: int, c: int, H: int, q: int):
    """Return the actual Q-row dictionary of the normalized vertex."""
    assert 0 <= c < degree
    block = 2 * degree + 1
    depth = annihilator_depth(c, H)
    operator = LAYER.polynomial_power(
        BASE.annihilator_coefficients(block), depth
    )
    relation: dict[tuple[int, int], Fraction] = {}
    for order, coefficient in enumerate(operator):
        if not coefficient:
            continue
        output_order = q + order
        derivative_weight = Fraction(
            coefficient * factorial(output_order), factorial(q)
        )
        for z_shift in range(min(H, output_order) + 1):
            # (1+sz)^(c-L); c<L throughout the one-chart region.
            normalization = (-1) ** z_shift * comb(
                degree - c + z_shift - 1, z_shift
            )
            BASE.add_term(
                relation,
                (output_order - z_shift, H - degree - output_order),
                derivative_weight * normalization,
            )
    return relation


def qmatrix(columns, labels):
    index = {label: row for row, label in enumerate(labels)}
    matrix = fmpq_mat(len(labels), len(columns))
    for column_index, column in enumerate(columns):
        for label, value in column.items():
            matrix[index[label], column_index] = fmpq(
                value.numerator, value.denominator
            )
    return matrix


def moving_vertex(degree: int, H: int) -> int:
    if H <= 3:
        return 0
    uncapped = H - 1 - 2 * ((H - 1) // 3)
    return min(degree - 1, uncapped)


def audit_case(degree: int, cutoff: int):
    block = 2 * degree + 1
    vertices = []
    survivors = []
    metadata = []
    survivor_metadata = []

    # r(c,H) is nondecreasing in H.  Once every c has rB>=cutoff,
    # no vertex has a permitted q shift at this radial cutoff.
    H = 0
    while True:
        active = False
        for c in range(degree):
            depth = annihilator_depth(c, H)
            shifts = cutoff - depth * block
            if shifts <= 0:
                continue
            active = True
            for q in range(shifts):
                column = vertex_relation(degree, c, H, q)
                assert column
                vertices.append(column)
                metadata.append((c, H, depth, q))
                if c == moving_vertex(degree, H):
                    survivors.append(column)
                    survivor_metadata.append((c, H, depth, q))
        if not active:
            # monotonicity gives termination, but require two empty layers
            # to make this independent of a single boundary coincidence.
            if all(
                annihilator_depth(c, H + 1) * block >= cutoff
                for c in range(degree)
            ):
                break
        H += 1
        assert H < 4 * cutoff

    labels = sorted(set().union(*(set(column) for column in vertices)))
    full_matrix = qmatrix(vertices, labels)
    survivor_matrix = qmatrix(survivors, labels)
    full_rank = full_matrix.rank()
    survivor_rank = survivor_matrix.rank()
    assert full_rank == survivor_rank == len(survivors), (
        degree,
        cutoff,
        full_rank,
        survivor_rank,
        len(vertices),
        len(survivors),
    )

    # Reflection is part of the actual two-chart space.  It neither creates
    # a hidden dependence nor changes the survivor theorem in these exact
    # finite truncations.
    doubled_vertices = []
    doubled_survivors = []
    doubled_labels = set(labels)
    for column in vertices:
        reflected = BASE.reflect(column)
        doubled_vertices.extend((column, reflected))
        doubled_labels.update(reflected)
    for column in survivors:
        doubled_survivors.extend((column, BASE.reflect(column)))
    doubled_labels = sorted(doubled_labels)
    doubled_full_rank = qmatrix(doubled_vertices, doubled_labels).rank()
    doubled_survivor_rank = qmatrix(doubled_survivors, doubled_labels).rank()
    assert doubled_full_rank == doubled_survivor_rank == len(doubled_survivors)

    # This is an audit of actual relations, not merely a presentation count.
    _basis, _row_labels, hermite_rows = BASE.exact_labeled_rows(degree, cutoff)
    for info, relation in zip(metadata, vertices):
        residue = BASE.evaluate_relation(relation, hermite_rows, len(_basis))
        assert not any(residue), (degree, cutoff, info, residue)

    # Exact grading of the Morse survivor and its three residue classes.
    grading = []
    for k in range(1, max(1, degree - 2)):
        triples = []
        for H0 in (3 * k + 1, 3 * k + 2, 3 * k + 3):
            c0 = H0 - 1 - 2 * ((H0 - 1) // 3)
            triples.append((H0, c0, annihilator_depth(c0, H0)))
        assert triples == [
            (3 * k + 1, k, 2 * k + 1),
            (3 * k + 2, k + 1, 2 * k + 2),
            (3 * k + 3, k + 2, 2 * k + 3),
        ]
        grading.append(triples)

    # The intrinsic (uncapped) depth fibres are exactly the 4,2 profile
    # before reflection: one propagation chain at even depth, and a
    # propagation chain plus one corner chain at odd depth.
    fibres: dict[int, list[tuple[int, int]]] = {}
    for c, H0, depth, q in survivor_metadata:
        if q != 0 or H0 < 2:
            continue
        uncapped = H0 - 1 - 2 * ((H0 - 1) // 3) if H0 >= 4 else 0
        if uncapped >= degree - 1:
            continue
        fibres.setdefault(depth, []).append((c, H0))
    for depth, points in fibres.items():
        # H<=3 uses the separately declared low-layer matching; the stable
        # formula starts with even depth 4 and odd depth 5.
        if depth < 4:
            continue
        if depth % 2 == 0:
            j = depth // 2
            assert points == [(j, 3 * j - 1)], (depth, points)
        else:
            j = (depth - 1) // 2
            assert points == [(j + 1, 3 * j), (j, 3 * j + 1)], (
                depth,
                points,
            )

    # The stronger vector-space claim "corners plus c=0 span everything"
    # is false already in a tiny exact example: propagation rows are real
    # baseline chains, not disposable vectors.
    baseline_corners = []
    for info, column in zip(metadata, vertices):
        c, H0, _depth, _q = info
        if c == 0 or (c >= 1 and H0 == 3 * c + 1):
            baseline_corners.append(column)
    baseline_corner_rank = qmatrix(baseline_corners, labels).rank()
    if degree == 2 and cutoff == 24:
        assert baseline_corner_rank < full_rank

    return {
        "L": degree,
        "T": cutoff,
        "actual_vertices": len(vertices),
        "survivor_columns": len(survivors),
        "common_Q_rank": full_rank,
        "doubled_Q_rank": doubled_full_rank,
        "baseline_corner_rank": baseline_corner_rank,
        "largest_H": max(H for _c, H, _r, _q in metadata),
        "corner_grading": grading[:2],
    }


if __name__ == "__main__":
    # L=3,T=27 is preterminal and contains the first intrinsic corner.
    # L=2,T=24 deliberately crosses the terminal wall and shows why capped
    # propagation representatives must not be erased by a naive claim.
    cases = ((3, 27), (2, 24))
    for case in cases:
        print(audit_case(*case))
    print(
        "PASS over Q: all tested actual Ferrers row spaces have the exact "
        "Morse-survivor basis; odd depths have propagation+corner, even "
        "depths have propagation only"
    )

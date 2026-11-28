"""Exact all-order Hall reduction of the twelve prefix-chain profiles."""

from __future__ import annotations

import importlib.util
from pathlib import Path

import numpy as np


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "computations" / "check_a2_z1_support_age_defect_extension.py"
REPORT = ROOT / "A2-Z1-SECOND-HALL-PREFIX-REDUCTION.md"

spec = importlib.util.spec_from_file_location("support_age", SOURCE)
support_age = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(support_age)


def column_neighbour_masks():
    masks = []
    for column_residue in range(4):
        for column_label in support_age.K:
            mask = 0
            for row_residue in range(4):
                for row_label in support_age.K:
                    if support_age.expanded.bit(
                        column_residue, row_label
                    ) & support_age.expanded.bit(row_residue, column_label):
                        mask |= 1 << (3 * row_residue + row_label)
            masks.append(mask)
    return tuple(masks)


def irredundant_row_constraints(neighbour_masks):
    """Return type-mask -> sharpest capacity among all row subsets."""
    constraints = {}
    for row_mask in range(1 << 12):
        type_mask = 0
        for column_type, neighbours in enumerate(neighbour_masks):
            if neighbours & ~row_mask == 0:
                type_mask |= 1 << column_type
        if type_mask:
            constraints[type_mask] = min(
                constraints.get(type_mask, 13), row_mask.bit_count()
            )
    return constraints


def hall_profiles(constraints, neighbour_masks):
    """Enumerate all 12-column multiplicity vectors satisfying Hall."""
    items = tuple(constraints.items())
    # Put restrictive support types first so partial capacity violations prune
    # the recursion early.  Only the accepted profiles are retained (~4 MB).
    order = sorted(range(12), key=lambda t: (neighbour_masks[t].bit_count(), t))
    incidences = [
        tuple(index for index, (mask, _) in enumerate(items) if mask >> t & 1)
        for t in order
    ]
    partial = [0] * len(items)
    vector = [0] * 12
    answer = []

    def visit(position: int, remaining: int) -> None:
        if position == 12:
            if remaining == 0:
                answer.append(tuple(vector))
            return
        column_type = order[position]
        upper = remaining
        for constraint_index in incidences[position]:
            upper = min(
                upper,
                items[constraint_index][1] - partial[constraint_index],
            )
        for count in range(upper + 1):
            vector[column_type] = count
            for constraint_index in incidences[position]:
                partial[constraint_index] += count
            visit(position + 1, remaining - count)
            for constraint_index in incidences[position]:
                partial[constraint_index] -= count

    visit(0, 12)
    return np.asarray(answer, dtype=np.int8)


def insertion_type_vector(target):
    counts = np.zeros(12, dtype=np.int8)
    # Any sufficiently large order gives the same nine columns below seven.
    for m, label in support_age.generalized_columns(11, target):
        if m < 7:
            counts[3 * (m % 4) + label] += 1
    assert int(counts.sum()) == 9
    return counts


def corner_count(target_counts, profiles):
    """Exact number surviving prefix compression and bottom-block Hall."""
    weights = np.ones(len(profiles), dtype=np.int64)
    for column_type, available in enumerate(target_counts):
        available = int(available)
        counts = profiles[:, column_type]
        if available == 1:
            # If c=0 the one insertion slot must be selected into E; otherwise
            # it may or may not be selected.
            weights *= np.where(counts >= 1, 2, 1)
        elif available == 2:
            # Number of subsets e with e>=a-c: 1,3,4 for c=0,1,>=2.
            weights *= np.where(counts >= 2, 4, np.where(counts == 1, 3, 1))
        else:
            assert available == 0
    return int(weights.sum())


def check_hall_reduction() -> None:
    neighbours = column_neighbour_masks()
    assert tuple(mask.bit_count() for mask in neighbours) == (
        4,
        2,
        2,
        8,
        4,
        4,
        8,
        4,
        4,
        12,
        6,
        6,
    )
    constraints = irredundant_row_constraints(neighbours)
    assert len(constraints) == 49

    # Three transparent consequences of the exact Hall system.
    k1_types = sum(1 << (3 * residue + 1) for residue in range(4))
    k2_types = sum(1 << (3 * residue + 2) for residue in range(4))
    residue0_types = sum(1 << label for label in range(3))
    assert constraints[k1_types] == 6
    assert constraints[k2_types] == 6
    assert constraints[residue0_types] == 4

    profiles = hall_profiles(constraints, neighbours)
    assert profiles.shape == (356_703, 12)
    assert np.all(profiles.sum(axis=1) == 12)

    family, _, _, _ = support_age.finite_closure()
    assert len(family) == 119
    counts = [(corner_count(insertion_type_vector(target), profiles), target) for target in family]
    minimum = min(counts)
    maximum = max(counts)
    assert minimum[0] == 12_673_240
    assert maximum[0] == 21_474_922
    assert maximum[1] == (
        ((2, 0),),
        ((3, 1), (3, 2), (4, 1), (4, 2)),
    )


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "bottom support Hall system                         PROVED ALL r",
        "irredundant capacity inequalities                            49",
        "Hall-feasible multiplicity profiles                       356,703",
        "maximum corner types per 119 target                    21,474,922",
        "uniform Gamma certificate                                  OPEN",
        "PBH                                                   NOT CLAIMED",
        "Schanuel                                              NOT CLAIMED",
    ):
        assert token in text


def main() -> None:
    check_hall_reduction()
    check_report_contract()
    print(
        "A2 second Hall reduction passed: the fixed twelve-type support "
        "graph has 49 sharp capacities, 356,703 feasible multiplicity "
        "profiles, and at most 21,474,922 prefix corners per audited target."
    )


if __name__ == "__main__":
    main()

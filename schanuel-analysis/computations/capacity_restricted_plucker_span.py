"""Rank of Plucker charts respecting local Pascal compound capacities."""

from __future__ import annotations

from itertools import combinations, product

import numpy as np
from flint import nmod_mat

from a2_fixed_plucker_basis_scan import MinorEvaluator, TARGET_RANK
from adjacent_ideal_modular_a2_scan import MODULUS


def six_blocks(n: int) -> list[list[int]]:
    return [
        [(node * n + jet) * 2 + epsilon for jet in range(n)]
        for node in range(3)
        for epsilon in range(2)
    ]


def restricted_a2_rank(ratio: int = 2) -> dict[str, int]:
    n = 3
    evaluator = MinorEvaluator(ratio)
    blocks = six_blocks(n)
    # floor(n/2)=1 and the exterior degree is 2n=6, so precisely one
    # column must be selected from every block.
    rows = []
    for selected in product(*blocks):
        rows.append(list(map(int, evaluator.minor(tuple(sorted(selected))))))
    rank = nmod_mat(rows, MODULUS).rank()
    groups: dict[tuple[int, ...], list[int]] = {}
    for local_column, ambient_index in enumerate(evaluator.allowed_indices):
        exponents = evaluator.levels[6][int(ambient_index)]
        additive_counts = tuple(
            exponents[level] + exponents[n + level] for level in range(n)
        )
        groups.setdefault(additive_counts, []).append(local_column)
    deficient = []
    for counts, columns in sorted(groups.items()):
        block_rank = nmod_mat(
            [[row[column] for column in columns] for row in rows], MODULUS
        ).rank()
        if block_rank != len(columns):
            deficient.append((counts, block_rank, len(columns)))
    return {
        "ratio": ratio,
        "restricted_minors": len(rows),
        "rank": rank,
        "target_rank": TARGET_RANK,
        "deficient_multidegrees": deficient,
    }


def minimal_capacity_two_completion(ratio: int = 2):
    n = 3
    evaluator = MinorEvaluator(ratio)
    blocks = six_blocks(n)
    pivots: dict[int, np.ndarray] = {}

    def add(row: np.ndarray) -> bool:
        row = row.copy() % MODULUS
        for pivot, basis_row in pivots.items():
            if row[pivot]:
                row = (row - int(row[pivot]) * basis_row) % MODULUS
        nonzero = np.flatnonzero(row)
        if len(nonzero) == 0:
            return False
        pivot = int(nonzero[0])
        row = row * pow(int(row[pivot]), -1, MODULUS) % MODULUS
        pivots[pivot] = row
        return True

    for selected in product(*blocks):
        add(evaluator.minor(tuple(sorted(selected))))
    initial_rank = len(pivots)

    supplements = []
    for doubled in range(6):
        for omitted in range(6):
            if omitted == doubled:
                continue
            remaining = [index for index in range(6) if index not in (doubled, omitted)]
            for pair in combinations(blocks[doubled], 2):
                for singles in product(*(blocks[index] for index in remaining)):
                    selected = tuple(sorted(pair + singles))
                    if add(evaluator.minor(selected)):
                        supplements.append(
                            {
                                "doubled_block": doubled,
                                "omitted_block": omitted,
                                "columns": selected,
                            }
                        )
                        if len(pivots) == TARGET_RANK:
                            return {
                                "ratio": ratio,
                                "initial_rank": initial_rank,
                                "final_rank": len(pivots),
                                "supplements": supplements,
                            }
    return {
        "ratio": ratio,
        "initial_rank": initial_rank,
        "final_rank": len(pivots),
        "supplements": supplements,
    }


def fixed_completion_rank(ratio: int):
    n = 3
    evaluator = MinorEvaluator(ratio)
    blocks = six_blocks(n)
    rows = [
        list(map(int, evaluator.minor(tuple(sorted(selected)))))
        for selected in product(*blocks)
    ]
    supplements = (
        (1, 6, 7, 8, 12, 13),
        (1, 6, 7, 8, 12, 15),
        (1, 6, 7, 8, 13, 14),
    )
    rows.extend(list(map(int, evaluator.minor(columns))) for columns in supplements)
    return {
        "ratio": ratio,
        "rank": nmod_mat(rows, MODULUS).rank(),
        "target_rank": TARGET_RANK,
    }


def first_principal_root_chart(ratio: int = 2):
    evaluator = MinorEvaluator(ratio)
    root = (2, 2, 2, 0, 0, 0)
    ambient_index = evaluator.levels[6].index(root)
    local_index = list(map(int, evaluator.allowed_indices)).index(ambient_index)
    for checked, columns in enumerate(combinations(range(18), 6), start=1):
        coefficient = int(evaluator.minor(columns)[local_index]) % MODULUS
        if coefficient:
            occupancy = []
            for block in six_blocks(3):
                occupancy.append(sum(column in block for column in columns))
            return {
                "ratio": ratio,
                "checked": checked,
                "columns": columns,
                "block_occupancy": tuple(occupancy),
                "coefficient_mod_prime": coefficient,
            }
    raise RuntimeError("principal root coefficient not found")


if __name__ == "__main__":
    for ratio in (-2, -1, 1, 2, 3):
        print(restricted_a2_rank(ratio), flush=True)
    print(minimal_capacity_two_completion(), flush=True)
    for ratio in (-3, -2, -1, 1, 2, 3, 4):
        print(fixed_completion_rank(ratio), flush=True)
    print(first_principal_root_chart(), flush=True)

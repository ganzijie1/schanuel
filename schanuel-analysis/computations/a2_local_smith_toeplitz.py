"""Local A=2 Smith histogram from truncated block-Toeplitz ranks."""

from __future__ import annotations

from itertools import combinations
from time import perf_counter

import numpy as np
from flint import nmod_mat

from adjacent_ideal_modular_a2_scan import MODULUS
from a2_fixed_plucker_basis_scan import R, TARGET_RANK
from a2_local_fitting_valuation import SeriesMinorEvaluator


BATCH_SIZE = 256
TOTAL_MINORS = 18_564


def merge_basis(basis: list[list[int]], rows: list[np.ndarray]) -> list[list[int]]:
    if not rows:
        return basis
    data = basis + [list(map(int, row)) for row in rows]
    reduced, rank = nmod_mat(data, MODULUS).rref()
    return reduced.tolist()[:rank]


def truncated_rank(order: int, center: int = 0) -> dict[str, int | float]:
    evaluator = SeriesMinorEvaluator(center, width=order)
    basis: list[list[int]] = []
    batch: list[np.ndarray] = []
    started = perf_counter()
    for checked, columns in enumerate(
        combinations(range(evaluator.column_count), R), start=1
    ):
        coefficients = evaluator.minor(columns)
        if np.any(coefficients):
            for shift in range(order):
                row = np.zeros((order, TARGET_RANK), dtype=np.int64)
                width = order - shift
                row[shift:, :] = coefficients[:, :width].T
                batch.append(row.reshape(-1))
        if len(batch) >= BATCH_SIZE:
            basis = merge_basis(basis, batch)
            batch = []
        if checked % 2048 == 0:
            print(
                f"order={order} checked={checked}/{TOTAL_MINORS} "
                f"rank={len(basis)} seconds={perf_counter()-started:.1f}",
                flush=True,
            )
    basis = merge_basis(basis, batch)
    target_dimension = order * TARGET_RANK
    return {
        "order": order,
        "rank": len(basis),
        "cokernel_dimension": target_dimension - len(basis),
        "target_dimension": target_dimension,
        "seconds": round(perf_counter() - started, 2),
    }


def run(max_order: int = 4) -> None:
    previous_cokernel = 0
    total_valuation = 0
    for order in range(1, max_order + 1):
        result = truncated_rank(order)
        cokernel = int(result["cokernel_dimension"])
        at_least_order = cokernel - previous_cokernel
        total_valuation += at_least_order
        result["invariants_at_least_order"] = at_least_order
        result["valuation_lower_bound"] = total_valuation
        print(result, flush=True)
        previous_cokernel = cokernel
        if at_least_order == 0:
            print(f"exact_valuation={total_valuation}")
            break


if __name__ == "__main__":
    run()

"""Determines the full A=2 q=0 Smith tail by JIT weak-Popov reduction."""

from __future__ import annotations

from itertools import combinations
from time import perf_counter

import numpy as np

from adjacent_ideal_modular_a2_scan import MODULUS
from a2_fixed_plucker_basis_scan import R, TARGET_RANK
from a2_local_fitting_valuation import SeriesMinorEvaluator
from jit_local_series_reducer import add_row, new_state


PRECISION = 15
TOTAL_MINORS = 18_564


def run() -> dict[str, int | float | dict[int, int]]:
    evaluator = SeriesMinorEvaluator(0, width=PRECISION)
    basis, valuations = new_state(TARGET_RANK, PRECISION)
    # Trigger compilation outside the timed scan.
    add_row(
        np.zeros((TARGET_RANK, PRECISION), dtype=np.int64),
        basis,
        valuations,
        MODULUS,
    )
    started = perf_counter()
    for checked, columns in enumerate(
        combinations(range(evaluator.column_count), R), start=1
    ):
        add_row(evaluator.minor(columns), basis, valuations, MODULUS)
        if checked % 1024 == 0:
            active = valuations[valuations >= 0]
            print(
                f"checked={checked}/{TOTAL_MINORS} rank={len(active)} "
                f"valuation={int(active.sum())} max={int(active.max()) if len(active) else -1} "
                f"seconds={perf_counter()-started:.1f}",
                flush=True,
            )
    active = valuations[valuations >= 0]
    unique, counts = np.unique(active, return_counts=True)
    return {
        "rank": len(active),
        "valuation": int(active.sum()),
        "max_exponent": int(active.max()),
        "histogram": {
            int(value): int(count) for value, count in zip(unique, counts)
        },
        "precision": PRECISION,
        "checked_minors": TOTAL_MINORS,
        "seconds": round(perf_counter() - started, 2),
    }


if __name__ == "__main__":
    print(run())

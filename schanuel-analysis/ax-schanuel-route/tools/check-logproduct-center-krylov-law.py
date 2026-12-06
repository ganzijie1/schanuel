"""Finite-field audit of the center-Krylov rank and pointed laws."""

from __future__ import annotations

import importlib.util
from pathlib import Path


def load_radial_module():
    path = Path(__file__).with_name("check-logproduct-radial-anchor.py")
    spec = importlib.util.spec_from_file_location("logproduct_radial", path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


def central_width(degree: int, order: int) -> int:
    period = 2 * degree + 1
    correction = (3 * (order // period) + 1) // 2
    return max(0, 2 * (degree + order - correction) + 1)


def predicted_single_rank(degree: int, jets: int) -> int:
    columns = (degree + 1) ** 2 * (2 * degree + 1) ** 2
    return min(columns, sum(central_width(degree, q) for q in range(jets)))


def audit_case(module, degree: int, centers: int, jets: int, prime: int):
    basis, rows = module.radial_rows(degree, centers, jets, prime)
    columns = len(basis)
    rank = module.dense_rank(rows, columns, prime)
    augmented = module.dense_rank(
        rows + [module.anchor_row(basis)], columns, prime
    )
    single = predicted_single_rank(degree, jets)
    predicted = min(columns, centers * single)
    predicted_augmented = min(columns, centers * single + 1)
    assert rank == predicted
    assert augmented == predicted_augmented
    return {
        "prime": prime,
        "L": degree,
        "N": centers,
        "T": jets,
        "single_rank": single,
        "rank": rank,
        "anchor_gain": augmented - rank,
    }


def main() -> None:
    module = load_radial_module()
    cases = (
        (1, 1, 5),
        (2, 1, 14),
        (3, 1, 27),
        (1, 2, 4),
        (2, 2, 7),
        (2, 2, 10),
        (3, 2, 12),
        (3, 3, 10),
        (3, 5, 6),
        (3, 8, 4),
    )
    for prime in (1_000_003, 1_000_033):
        for case in cases:
            print(audit_case(module, *case, prime))
    print("PASS: center-Krylov rank and pointed laws hold in every tested case")


if __name__ == "__main__":
    main()

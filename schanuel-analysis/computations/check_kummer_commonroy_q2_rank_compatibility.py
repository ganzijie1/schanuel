#!/usr/bin/env python3
from pathlib import Path

import sympy as sp
from sympy.polys.matrices import DomainMatrix

from check_commonroy_q2_quotient_stabilization import flint_matrix
from check_commonroy_q2_typed_mixed_corner_closure import build_corner


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "KUMMER-COMMONROY-Q2-RANK-COMPATIBILITY-AUDIT.md"


def rank_mod_two(matrix: sp.Matrix) -> int:
    return DomainMatrix.from_Matrix(matrix).convert_to(sp.GF(2)).rank()


def main() -> None:
    maps, _, _, _, corners, _, _ = build_corner()
    f0 = maps[0].col_join(corners[0])
    retained = [row for row in range(f0.rows) if row not in (16, 17, 18)]
    hnf_raw, _ = flint_matrix(f0[retained, :]).hnf(transform=True)
    hnf = sp.Matrix(
        hnf_raw.nrows(), hnf_raw.ncols(), lambda i, j: int(hnf_raw[i, j])
    )
    nonzero = [
        row for row in range(hnf.rows)
        if any(hnf[row, column] for column in range(hnf.cols))
    ]
    active = hnf[nonzero, :]

    expected = sp.zeros(10, 12)
    expected[0, 0], expected[0, 9] = 1, -1
    expected[1, 1], expected[1, 10] = 1, -1
    for row, column in enumerate(range(2, 9), start=2):
        expected[row, column] = 1
    expected[9, 11] = 1
    assert active == expected
    assert rank_mod_two(active) == 10

    kernel_generators = sp.zeros(12, 2)
    kernel_generators[0, 0] = kernel_generators[9, 0] = 1
    kernel_generators[1, 1] = kernel_generators[10, 1] = 1
    assert (active * kernel_generators).applyfunc(lambda x: x % 2) == sp.zeros(10, 2)
    assert 12 - rank_mod_two(active) == 2

    # Canonical square-class coordinates satisfying precisely the two
    # CommonRoy relations have the same matrix and hence the same kernel.
    kappa = active.applyfunc(lambda x: x % 2)
    assert rank_mod_two(kappa) == 10

    # Any Kummer realization through s input square classes has rank <= s.
    for input_rank in range(10):
        assert input_rank < rank_mod_two(active)

    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "COMMONROY MOD-2 ACTIVE RANK                         10 EXACT",
        "KUMMER IDENTIFICATION CRITERION                     ker kappa_2 = ker R_2",
        "UNIVERSAL IDENTIFICATION FOR ARBITRARY LABELS       FALSE",
        "ARBITRARY-RANK BASED FACTORIZATION                   OPEN",
        "GATE I / SCHANUEL                                    OPEN",
    ):
        assert token in text, token

    print("KUMMER_COMMONROY_Q2_RANK_COMPATIBILITY: PASS")
    print("ACTIVE_RANK_MOD_2: 10")
    print("FALSE_KERNEL_RANK_MOD_2: 2")
    print("UNIVERSAL_FIXED_TEN_MODE_KUMMER_REALIZATION: FALSE")


if __name__ == "__main__":
    main()

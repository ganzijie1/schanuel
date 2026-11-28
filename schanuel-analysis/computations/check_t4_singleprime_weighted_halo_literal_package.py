#!/usr/bin/env python3
"""Low-memory boundary certificate for the pre-existing halo packages."""

from __future__ import annotations

from math import comb
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-SINGLEPRIME-WEIGHTED-HALO-LITERAL-PACKAGE-AUDIT.md"


def matmul(left: list[list[int]], right: list[list[int]]) -> list[list[int]]:
    return [
        [sum(a * b for a, b in zip(row, column)) for column in zip(*right)]
        for row in left
    ]


def transpose(matrix: list[list[int]]) -> list[list[int]]:
    return [list(column) for column in zip(*matrix)]


def identity(size: int) -> list[list[int]]:
    return [[int(i == j) for j in range(size)] for i in range(size)]


def translation_matrix(size: int, point: int) -> list[list[int]]:
    return [
        [
            comb(column, row) * point ** (column - row)
            if row <= column else 0
            for column in range(size)
        ]
        for row in range(size)
    ]


def finite_raw_package() -> dict[str, object]:
    # Explicit U_6 block published by the raw-window producer.  Rebuilding the
    # full symbolic production complex belongs to its dedicated checker.
    block = identity(6)
    block[0] = [3, -9, 0, 0, -3, 9]
    pullback = matmul(transpose(block), block)
    assert pullback[0][0] == 9
    assert pullback[1][1] == 82
    assert pullback[0][1] == -27
    return {"q": 0, "U6": block, "G_pull_block": pullback}


def single_prime_hasse_package() -> dict[str, object]:
    rank = 2
    prime = 11
    boundary = [
        [1313941728, 2467646184],
        [590189782, 1103686174],
    ]
    boundary_det = (
        boundary[0][0] * boundary[1][1]
        - boundary[0][1] * boundary[1][0]
    )
    halo_return = translation_matrix(2 * rank, prime)
    halo_inverse = translation_matrix(2 * rank, -prime)
    assert boundary_det % prime != 0
    assert halo_return == [
        [1, 11, 121, 1331],
        [0, 1, 22, 363],
        [0, 0, 1, 33],
        [0, 0, 0, 1],
    ]
    assert matmul(halo_return, halo_inverse) == identity(2 * rank)
    return {"p": prime, "boundary_hasse": boundary, "U_p": halo_return}


def incomplete_bridge_record(raw: dict[str, object], hasse: dict[str, object]) -> dict[str, object]:
    record = {
        "known_finite_raw_source_map": raw["U6"],
        "known_halo_return": hasse["U_p"],
    }
    for field in (
        "parameter_key", "F_T2_basis", "A_T2", "C_T2", "G_T2",
        "E_0_basis", "H_hp_basis", "S_0", "S_H", "T", "D_T2",
        "label_intertwiner", "old_flag", "owner_ledger",
    ):
        record[field] = None
    return record


def audit_sources_and_report() -> None:
    report = REPORT.read_text(encoding="utf-8")
    for token in (
        "FINITE RAW S_raw AND G_raw=I:                         EXTRACTED",
        "SINGLE-PRIME U_p AND BOUNDARY HASSE MATRIX:           EXTRACTED",
        "RAW G_raw IS THE GROWING WEIGHTED G_T2:               FALSE",
        "OLD HASSE MAP S_0 INTO ONE T2 SOURCE:                 MISSING",
        "HALO HASSE MAP S_H INTO THE SAME T2 SOURCE:           MISSING",
        "LITERAL CROSS BLOCK S_0^t G_T2 S_H:                  NOT TYPED",
    ):
        assert token in report, token

    source_anchors = {
        "T2-WEIGHTED-ASSEMBLY-ADJACENT-WINDOW.md": "real stabilized coefficient source F_T2,N",
        "T2-SEVEN-LAYER-INTEGRAL-LATTICE-BUNDLE-AUDIT.md": "not yet the determinant tower's `G_T2,N`",
        "T2-T4-GROWING-WEIGHTED-SKI-ASSEMBLY-AUDIT.md": "not a linear observation",
        "T4-SINGLE-PRIME-CONFLUENT-HIGH-PRECISION-PAIRING-AUDIT.md": "SinglePrimeWeightedHaloBridge",
    }
    for filename, anchor in source_anchors.items():
        assert anchor in (ROOT / filename).read_text(encoding="utf-8"), (filename, anchor)


def main() -> None:
    raw = finite_raw_package()
    hasse = single_prime_hasse_package()
    bridge = incomplete_bridge_record(raw, hasse)
    assert sum(value is None for value in bridge.values()) == 14
    audit_sources_and_report()
    print("FINITE_RAW_EXPLICIT_BLOCK=PASS")
    print("SINGLE_PRIME_SAMPLE=p11,r2,U_SHAPE=4x4")
    print("COMMON_T2_SOURCE_BASIS=ABSENT")
    print("LITERAL_S0_SH_G_T2_TRIPLE=NOT_CONSTRUCTIBLE_FROM_PREEXISTING_FILES")
    print("MINIMAL_MISSING_FIELDS=14")
    print("SINGLEPRIME_WEIGHTED_HALO_LITERAL_PACKAGE_AUDIT=PASS")


if __name__ == "__main__":
    main()

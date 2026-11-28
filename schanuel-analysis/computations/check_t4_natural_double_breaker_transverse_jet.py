"""Exact checks for the natural double-breaker transverse-jet audit."""

from __future__ import annotations

import importlib.util
from math import factorial
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-NATURAL-DOUBLE-BREAKER-TRANSVERSE-JET-NOGO-AUDIT.md"
BASE_CHECKER = ROOT / "computations" / "check_t4_special_congruence_breaker_toeplitz_nogo.py"


def load_base():
    spec = importlib.util.spec_from_file_location("special_packet_base", BASE_CHECKER)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


base = load_base()


def transverse_matrix(m: int, blocks: int, r: int) -> sp.Matrix:
    return sp.Matrix(
        [
            [
                0
                if k < i
                else sp.Rational(b ** (k - i + 1), factorial(k - i))
                for b in range(blocks)
                for i in range(m)
            ]
            for k in range(r)
        ]
    )


def reflection_matrix(m: int, blocks: int) -> sp.Matrix:
    result = sp.zeros(m * blocks, m * blocks)
    for b in range(blocks):
        for i in range(m):
            result[(blocks - 1 - b) * m + i, b * m + i] = (-1) ** i
    return result


def outputs(order: int, m: int, blocks: int, t: int) -> list[sp.Matrix]:
    source_jets = base.jet_matrix(m - order + 1, blocks - 1, t)
    breaker = base.breaker_matrix(order, m, blocks)
    return [breaker * vector for vector in source_jets.nullspace()]


def require_markers() -> None:
    text = REPORT.read_text(encoding="utf-8")
    markers = (
        "COMMON_TRANSVERSE_JET_ORDER:                        r",
        "TRANSVERSE_ROWS_INDEPENDENT_MOD_LONGITUDINAL_ROWS:  PROVED",
        "REFLECTED_PAIR_FULL_TOEPLITZ_RANK:                  FALSE",
        "ADJACENT_PAIR_FULL_TOEPLITZ_RANK:                   FALSE",
        "FINITE_MIDDLE_ORDER_TAYLOR_FAMILY_FULL_RANK:        FALSE",
        "DOUBLE_BREAKER_RANK_DEFICIT_LOWER_BOUND:            r",
        "REFLECTED_PAIR_RAW_COMMON_DENOMINATOR:               (r-1)!",
        "ADJACENT_PAIR_RAW_COMMON_DENOMINATOR:                r!",
        "SPECIAL_CONTENT_REPAIRS_TRANSVERSE_DEFICIT:          FALSE",
        "SCHANUEL_PROVED:                                     FALSE",
    )
    for marker in markers:
        assert marker in text, marker


def check_transverse_annihilation_and_rank() -> None:
    examples = (
        # order, m, local blocks, T, global blocks
        (2, 6, 4, 5, 7),
        (3, 8, 4, 7, 6),
    )
    for r, m, local_blocks, t, global_blocks in examples:
        original = outputs(r, m, local_blocks, t)
        reflected = [reflection_matrix(m, local_blocks) * vector for vector in original]
        adjacent = outputs(r + 1, m, local_blocks, t)

        for family in (original, reflected, adjacent):
            local_transverse = transverse_matrix(m, local_blocks, r)
            for vector in family:
                assert local_transverse * vector == sp.zeros(r, 1)

        jets = base.jet_matrix(m, global_blocks, t)
        transverse = transverse_matrix(m, global_blocks, r)
        augmented = sp.Matrix.vstack(jets, transverse)
        assert jets.rank() == t
        assert augmented.rank() == t + r

        d_b = m * global_blocks - t
        for family in (original + reflected, original + adjacent):
            packet = base.all_shifts(family, m, local_blocks, global_blocks)
            assert jets * packet == sp.zeros(t, packet.cols)
            assert transverse * packet == sp.zeros(r, packet.cols)
            assert packet.rank() <= d_b - r


def check_translation_and_reflection_invariance_directly() -> None:
    # A generic vector satisfying longitudinal order T and transverse order r
    # is obtained here as a nullspace vector of the augmented finite matrix.
    m, blocks, t, r = 6, 4, 5, 2
    augmented = sp.Matrix.vstack(
        base.jet_matrix(m, blocks, t), transverse_matrix(m, blocks, r)
    )
    vector = augmented.nullspace()[0]
    reflected = reflection_matrix(m, blocks) * vector
    assert base.jet_matrix(m, blocks, t) * reflected == sp.zeros(t, 1)
    assert transverse_matrix(m, blocks, r) * reflected == sp.zeros(r, 1)

    global_blocks = blocks + 2
    for shift in range(global_blocks - blocks + 1):
        moved = base.shifted(vector, m, blocks, global_blocks, shift)
        assert base.jet_matrix(m, global_blocks, t) * moved == sp.zeros(t, 1)
        assert transverse_matrix(m, global_blocks, r) * moved == sp.zeros(r, 1)


def check_independence_bound_examples() -> None:
    for m, blocks, t, r in ((6, 7, 5, 2), (8, 6, 7, 3), (10, 5, 9, 4)):
        b = blocks - 1
        assert t <= (m - r) * (b + 1) + r
        augmented = sp.Matrix.vstack(
            base.jet_matrix(m, blocks, t), transverse_matrix(m, blocks, r)
        )
        assert augmented.rank() == t + r


def check_active_exponents() -> None:
    r = sp.Rational(23, 20)
    m = sp.Rational(6, 5)
    b = sp.Rational(3, 5)
    t = sp.Rational(27, 20)
    assert t > r
    assert m > r
    assert m + b == sp.Rational(9, 5) > t


def main() -> None:
    require_markers()
    check_transverse_annihilation_and_rank()
    check_translation_and_reflection_invariance_directly()
    check_independence_bound_examples()
    check_active_exponents()
    print("PASS: natural double breakers have an independent transverse-jet rank deficit")


if __name__ == "__main__":
    main()

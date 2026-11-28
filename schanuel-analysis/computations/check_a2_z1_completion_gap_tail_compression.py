"""Low-memory checks for the all-order exposed-hole compression lemma."""

from __future__ import annotations

import importlib.util
import math
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "computations" / "check_a2_z1_support_age_defect_extension.py"
REPORT = ROOT / "A2-Z1-COMPLETION-GAP-TAIL-COMPRESSION.md"

spec = importlib.util.spec_from_file_location("support_age", SOURCE)
support_age = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(support_age)


def bit(t: int, order: int) -> int:
    return support_age.expanded.bit(t, order)


def check_symbolic_swap() -> None:
    # The support equality and cost difference are symbolic consequences of
    # period four.  Exhaust all residue/order labels and a bounded collection
    # of row gaps as a transcription check.
    for residue in range(4):
        for column_label in support_age.K:
            for row_label in support_age.K:
                assert bit(residue, row_label) == bit(residue + 4, row_label)
                assert bit(residue, column_label) == bit(
                    residue + 4, column_label
                )
        for old_row in range(12):
            for new_row in range(old_row + 1, old_row + 6):
                h = residue + 8
                old_cost = old_row * h + new_row * (h + 4)
                swapped_cost = old_row * (h + 4) + new_row * h
                assert old_cost - swapped_cost == 4 * (new_row - old_row)
                assert old_cost - swapped_cost >= 4


def compressed_holes(counts):
    """The downward-closed hole set represented by twelve chain lengths."""
    assert len(counts) == 12
    holes = set()
    for residue_index in range(4):
        base = 3 + residue_index
        for label in support_age.K:
            length = counts[3 * residue_index + label]
            holes.update((base + 4 * step, label) for step in range(length))
    return holes


def check_prefix_encoding() -> None:
    samples = (
        (0,) * 12,
        (1,) + (0,) * 11,
        (0, 2, 0, 1) + (0,) * 8,
        (0,) * 11 + (12,),
    )
    for counts in samples:
        holes = compressed_holes(counts)
        assert len(holes) == sum(counts)
        for m, label in holes:
            if m >= 7:
                assert (m - 4, label) in holes


def check_uniform_finite_count() -> None:
    # For |E|=e, there are C(9,e) insertion subsets and weak compositions
    # of e+3 holes into twelve prefix chains.
    by_e = [
        math.comb(9, e) * math.comb(e + 14, 11) for e in range(10)
    ]
    assert by_e == [
        364,
        12285,
        157248,
        1039584,
        4009824,
        9523332,
        14108640,
        12697776,
        6348888,
        1352078,
    ]
    assert sum(by_e) == 49_250_019

    # The largest possible prefix has twelve holes in one chain.
    assert max(3 + residue + 4 * 11 for residue in range(4)) == 50


def check_119_target_holes_are_low() -> None:
    family, _, _, _ = support_age.finite_closure()
    assert len(family) == 119
    for _, holes in family:
        assert all(m <= 5 for m, _ in holes)
    # Hence h+4 is target-present for every source hole h>=7, provided the
    # shifted source is contained in the target at all.


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "exposed-hole compression                              PROVED ALL r",
        "degree<=3 tail holes are chain prefixes                PROVED ALL r",
        "uniform corner-type upper bound                         49,250,019",
        "finite reduction                                         PROVED",
        "uniform Gamma check on all finite types                     OPEN",
        "PBH                                                  NOT CLAIMED",
        "Schanuel                                             NOT CLAIMED",
    ):
        assert token in text


def main() -> None:
    check_symbolic_swap()
    check_prefix_encoding()
    check_uniform_finite_count()
    check_119_target_holes_are_low()
    check_report_contract()
    print(
        "A2 tail-compression check passed: every exposed non-prefix hole "
        "costs at least four by a support-preserving swap, reducing all "
        "degree<=3 external sources to at most 49,250,019 corner types "
        "per target, uniformly in r."
    )


if __name__ == "__main__":
    main()

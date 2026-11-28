#!/usr/bin/env python3
"""Shifted-window chain maps that preserve the moving free coordinates.

The production entry depends on t and s only through t-s.  Translating both
labels by one therefore gives an all-q chain map.  Small windows are rebuilt
exactly here to check every typed square and to expose the two costs: the
primitive constant label moves, and evaluation is multiplied by three.
"""

from __future__ import annotations

import sympy as sp

from t4_adjacent_external_typed_diagram import window


def shifted_inclusion(target, source, coordinate: int) -> sp.SparseMatrix:
    target_index = {label: index for index, label in enumerate(target)}
    entries = {}
    for column, label in enumerate(source):
        moved = list(label)
        moved[coordinate] += 1
        entries[(target_index[tuple(moved)], column)] = 1
    return sp.SparseMatrix(len(target), len(source), entries)


def check_pair(q: int) -> dict[str, object]:
    left, right = window(q), window(q + 1)
    row_shift = shifted_inclusion(right["rows"], left["rows"], 0)
    label_shift = shifted_inclusion(right["labels"], left["labels"], 0)
    source_shift = sp.kronecker_product(label_shift, sp.eye(6))

    # phi_entry(t+1,s+1)=phi_entry(t,s), since u=t-s is unchanged.
    assert row_shift * left["actual"] == right["actual"] * source_shift
    assert row_shift * left["raw"] == right["raw"] * source_shift
    assert source_shift * left["source_map"] == right["source_map"] * source_shift

    # Unlike the literal-label inclusion, the moving top free quotient is
    # now preserved exactly.
    assert right["quotient"] * row_shift == left["quotient"]
    coordinate_map = (
        right["quotient"] * row_shift * left["quotient_section"]
    )
    assert coordinate_map == sp.eye(2)

    # Evaluation at z=3 is homogeneous under the label shift.
    assert right["lambda"] * row_shift == 3 * left["lambda"]
    assert right["eta_actual"] * source_shift == 3 * left["eta_actual"]
    assert right["eta_raw"] * source_shift == 3 * left["eta_raw"]

    # The source inclusion is based-isometric for the fixed-window pullback
    # Grams.  This does not yet identify the global weighted T2 Gram.
    assert source_shift.T * right["gram_pull"] * source_shift == left["gram_pull"]

    old_constant = left["labels"].index((0, 0, 0))
    image = source_shift[:, 6 * old_constant]
    new_constant = 6 * right["labels"].index((0, 0, 0))
    moved_constant = 6 * right["labels"].index((1, 0, 0))
    assert image[new_constant, 0] == 0
    assert image[moved_constant, 0] == 1

    return {
        "pair": (q, q + 1),
        "coordinate_transition": "identity Z^2",
        "evaluation_scalar": 3,
        "gram_restriction": "exact",
        "primitive_constant_label_preserved": False,
    }


def main() -> None:
    records = tuple(check_pair(q) for q in range(3))
    print({
        "checked_pairs": tuple(record["pair"] for record in records),
        "all_q_chain_map_reason": "phi_entry depends on t,s through t-s",
        "moving_coordinate_transition": "identity Z^2",
        "evaluation_transition": "multiplication by 3 per shift",
        "source_gram_restriction": "exact",
        "primitive_constant_label_preserved": False,
        "literal_label_transition_repaired": True,
        "commonroy_admissible_transition_proved": False,
        "T4_SHIFTED_WINDOW_COORDINATE_TELESCOPE": "PASS",
    })


if __name__ == "__main__":
    main()

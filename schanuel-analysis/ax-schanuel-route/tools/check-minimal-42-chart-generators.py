#!/usr/bin/env python3
"""Test chart-column selections against the full row nullity.

Candidates are:
  * layers h=0,1 on both charts;
  * one layerwise P^h T_h chain per chart for every h>=2;
  * optionally, coupled P^h(T_(h+1)+zT_h) chains in odd or all h>=3.

At a terminal cutoff this has the predicted 4,2,4,2 block profile.  The
test compares its span with the complete left kernel of the actual centered
Stirling--Hermite matrix over a large finite field.
"""

from __future__ import annotations

import importlib.util
from pathlib import Path

from flint import nmod_mat


HERE = Path(__file__).resolve().parent


def load(filename: str, name: str):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


ANALYZER = load("analyze-logproduct-stirling-hilbert.py", "analyzer_42")
LAYER = load("check-all-layerwise-chart-chains.py", "layers_42")
COUPLING = load("check-multilayer-coupling-chains.py", "couplings_42")
BASE = LAYER.BASE


def candidates(degree: int, cutoff: int, coupling_policy: str = "odd"):
    assert coupling_policy in {"odd", "all"}
    block = 2 * degree + 1
    columns = []
    names = []
    max_h = (cutoff - 1) // block
    for h in range(max_h + 1):
        operator_order = block * max(1, h)
        for q in range(cutoff - operator_order):
            lower = LAYER.layer_relation(degree, h, q)
            columns.extend((lower, BASE.reflect(lower)))
            names.extend((("layer", h, q, "lower"), ("layer", h, q, "upper")))
            if h >= 3 and (coupling_policy == "all" or h % 2 == 1):
                coupled = COUPLING.coupling_relation(degree, h, q)
                columns.extend((coupled, BASE.reflect(coupled)))
                names.extend(
                    (("coupling", h, q, "lower"), ("coupling", h, q, "upper"))
                )
    return columns, names


def check(
    degree: int,
    cutoff: int,
    prime: int = 1_000_003,
    require_spanning: bool = True,
    coupling_policy: str = "odd",
):
    basis, labels, sparse_rows = ANALYZER.labeled_rows(degree, cutoff, prime)
    label_index = {label: index for index, label in enumerate(labels)}

    actual_transpose = nmod_mat(len(basis), len(labels), prime)
    for row_index, row in enumerate(sparse_rows):
        for column, value in row.items():
            actual_transpose[column, row_index] = value

    relation_columns, names = candidates(degree, cutoff, coupling_policy)
    relation_matrix = nmod_mat(len(labels), len(relation_columns), prime)
    for column, relation in enumerate(relation_columns):
        for label, value in relation.items():
            assert label in label_index, (degree, cutoff, names[column], label)
            numerator = value.numerator % prime
            denominator = value.denominator % prime
            relation_matrix[label_index[label], column] = (
                numerator * pow(denominator, -1, prime)
            ) % prime

    residue = actual_transpose * relation_matrix
    assert residue == nmod_mat(residue.nrows(), residue.ncols(), prime), (
        degree,
        cutoff,
    )
    actual_rank = actual_transpose.rank()
    full_nullity = len(labels) - actual_rank
    candidate_rank = relation_matrix.rank()
    if coupling_policy == "odd":
        assert candidate_rank == len(relation_columns), (
            degree,
            cutoff,
            candidate_rank,
            len(relation_columns),
        )
    if require_spanning:
        assert candidate_rank == full_nullity, (
            degree,
            cutoff,
            candidate_rank,
            full_nullity,
        )
    return {
        "L": degree,
        "T": cutoff,
        "rows": len(labels),
        "source_columns": len(basis),
        "full_left_nullity": full_nullity,
        "candidate_count": len(relation_columns),
        "candidate_rank": candidate_rank,
        "coupling_policy": coupling_policy,
        "terminal_excess": full_nullity - candidate_rank,
    }


if __name__ == "__main__":
    for L in (1, 2, 3):
        B = 2 * L + 1
        terminal = (L + 1) * B
        for T in sorted(set((2 * B, terminal - 1))):
            print(check(L, T))
        print(check(L, terminal, require_spanning=False))
    # The odd-only shortcut first fails at L=4: even coupling equations are
    # required to propagate the odd-tail complex, although they add no new
    # minimal generator in the associated-graded Betti series.
    odd_columns, _ = candidates(4, 44, "odd")
    all_columns, _ = candidates(4, 44, "all")
    labels = sorted(set().union(*(set(column) for column in all_columns)))
    index = {label: row for row, label in enumerate(labels)}
    ranks = {}
    for policy, columns in (("odd", odd_columns), ("all", all_columns)):
        matrix = nmod_mat(len(labels), len(columns), 1_000_003)
        for column, relation in enumerate(columns):
            for label, value in relation.items():
                matrix[index[label], column] = (
                    value.numerator
                    * pow(value.denominator % 1_000_003, -1, 1_000_003)
                ) % 1_000_003
        ranks[policy] = (len(columns), matrix.rank())
    print({"L": 4, "T": 44, "column_count_and_rank": ranks})
    assert ranks == {"odd": (276, 260), "all": (292, 276)}
    print(
        "PASS: odd-only spans through L=3 but fails at L=4; all-layer "
        "couplings recover the predicted rank with explicit syzygies"
    )

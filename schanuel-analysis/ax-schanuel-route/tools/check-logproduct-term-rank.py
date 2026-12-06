"""Compare exact rank with the bipartite term rank of the jet matrix."""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path

from flint import nmod_mat
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import maximum_bipartite_matching


def load_analyzer():
    path = Path(__file__).with_name("analyze-logproduct-stirling-hilbert.py")
    spec = importlib.util.spec_from_file_location("stirling_hilbert", path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


_ANALYZER = load_analyzer()


def dense_rows(rows, columns: int):
    dense = [[0] * columns for _ in rows]
    for row_index, row in enumerate(rows):
        for column, value in row.items():
            dense[row_index][column] = value
    return dense


def check(degree: int, jets: int, prime: int = 1_000_003):
    basis, labels, rows = _ANALYZER.labeled_rows(degree, jets, prime)
    row_indices = []
    column_indices = []
    for row_index, row in enumerate(rows):
        for column in row:
            row_indices.append(row_index)
            column_indices.append(column)
    support = csr_matrix(
        ([1] * len(row_indices), (row_indices, column_indices)),
        shape=(len(rows), len(basis)),
    )
    matching = maximum_bipartite_matching(support, perm_type="column")
    term_rank = sum(index >= 0 for index in matching)
    exact_rank = nmod_mat(dense_rows(rows, len(basis)), prime).rank()
    return {
        "degree": degree,
        "jets": jets,
        "rows": len(labels),
        "columns": len(basis),
        "edges": len(row_indices),
        "term_rank": term_rank,
        "exact_rank": exact_rank,
        "term_rank_gap": term_rank - exact_rank,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--degree", type=int, required=True)
    parser.add_argument("--jets", type=int, nargs="+", required=True)
    parser.add_argument("--prime", type=int, default=1_000_003)
    args = parser.parse_args()
    for jets in args.jets:
        print(check(args.degree, jets, args.prime), flush=True)


if __name__ == "__main__":
    main()

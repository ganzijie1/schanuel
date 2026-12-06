"""Check the rational anchor one order before verified rank saturation."""

from __future__ import annotations

import importlib.util
from pathlib import Path

from flint import nmod_mat


def load_module(name: str, filename: str):
    path = Path(__file__).with_name(filename)
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


_ANALYZER = load_module(
    "logproduct_stirling_hilbert", "analyze-logproduct-stirling-hilbert.py"
)
_CENTERED = load_module(
    "logproduct_centered_stirling", "check-logproduct-centered-stirling.py"
)


def dense_rows(rows, columns: int):
    dense = [[0] * columns for _ in rows]
    for row_index, row in enumerate(rows):
        for column, value in row.items():
            dense[row_index][column] = value
    return dense


def check_case(degree: int, saturation: int, prime: int = 1_000_003):
    jets = saturation - 1
    basis, _labels, rows = _ANALYZER.labeled_rows(degree, jets, prime)
    dense = dense_rows(rows, len(basis))
    rank = nmod_mat(dense, prime).rank()
    anchor = [0] * len(basis)
    for column, value in _CENTERED.centered_anchor(basis, prime).items():
        anchor[column] = value
    augmented_rank = nmod_mat(dense + [anchor], prime).rank()
    bare_extremal = [0] * len(basis)
    bare_column = basis.index((0, 0, 2 * degree, 2 * degree))
    bare_extremal[bare_column] = 1
    bare_rank = nmod_mat(dense + [bare_extremal], prime).rank()
    combined_rank = nmod_mat(dense + [bare_extremal, anchor], prime).rank()
    result = {
        "degree": degree,
        "saturation": saturation,
        "tested_jets": jets,
        "columns": len(basis),
        "rank": rank,
        "kernel": len(basis) - rank,
        "bare_extremal_gain": bare_rank - rank,
        "combined_gain": combined_rank - rank,
        "anchor_gain": augmented_rank - rank,
    }
    assert result["kernel"] > 0, result
    assert result["bare_extremal_gain"] == 1, result
    assert result["anchor_gain"] == 1, result
    return result


def main():
    verified_saturation = {1: 6, 2: 15, 3: 28, 4: 45, 5: 65}
    for degree, saturation in verified_saturation.items():
        print(check_case(degree, saturation), flush=True)
    print("last-kernel anchor checks passed")


if __name__ == "__main__":
    main()

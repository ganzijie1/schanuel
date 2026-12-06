#!/usr/bin/env python3
"""Decompose the first ramified Bockstein by the eight A3 residue blocks."""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path

from flint import nmod_mat


_PATH = Path(__file__).with_name("analyze-ramified-cartier-smith.py")
_SPEC = importlib.util.spec_from_file_location("ramified_cartier", _PATH)
assert _SPEC is not None and _SPEC.loader is not None
_R = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(_R)


def residue_data(L: int):
    rows, _data = _R._S._N.selected_rows(L)
    cols = _R._S._N.columns(L)
    residues = [(i, j) for i in range(4) for j in range(4) if i % 2 == j % 2]
    row_blocks = {
        residue: [
            index
            for index, (q, n) in enumerate(rows)
            if ((L + q + n) % 4, (L + q - n) % 4) == residue
        ]
        for residue in residues
    }
    column_blocks = {}
    for residue in residues:
        indices = []
        for index, (e, r, k, ell) in enumerate(cols):
            actual = ((L + r + e + 2 * k) % 4, (L + r - e + 2 * ell) % 4)
            if actual == residue:
                indices.append(index)
        column_blocks[residue] = indices
    return residues, row_blocks, column_blocks


def kernel_and_cokernel(a0, rows, columns):
    block = _R._S.submatrix(a0, rows, columns, 3)
    right_full, right_nullity = block.nullspace()
    left_full, left_nullity = block.transpose().nullspace()
    right = _R._S.leading_columns(right_full, right_nullity, 3)
    left = _R._S.leading_columns(left_full, left_nullity, 3)
    return block, right, left


def component_block(
    L: int, row_labels, column_labels, degree: int, coefficients, predicate=None
):
    matrix = nmod_mat(len(row_labels), len(column_labels), 3)
    inverse_two = 2
    for column, (e, r, k, ell) in enumerate(column_labels):
        if predicate is not None and not predicate(e, r, k, ell):
            continue
        units = _R._S._N.unit_coefficients(e, r)
        if degree >= len(units):
            continue
        unit = units[degree] % 3
        scalar = unit * pow(inverse_two, k + ell, 3) % 3
        w = r + k + ell
        m = e + k - ell
        i0 = L + w + m
        j0 = L + w - m
        for row, (q, n) in enumerate(row_labels):
            i = L + q + n
            j = L + q - n
            di = i - i0 - degree
            dj = j - j0 - degree
            if di < 0 or dj < 0 or di % 4 or dj % 4:
                continue
            value = scalar * coefficients[k][di // 4] * coefficients[ell][dj // 4]
            if value % 3:
                matrix[row, column] = value % 3
    return matrix


def profile(L: int):
    all_rows, _data = _R._S._N.selected_rows(L)
    all_columns = _R._S._N.columns(L)
    coefficients = _R.h_power_table(2 * L, max(q for q, _n in all_rows), 1)
    residues, row_blocks, column_blocks = residue_data(L)
    homology = {}
    for residue in residues:
        row_labels = [all_rows[index] for index in row_blocks[residue]]
        column_labels = [all_columns[index] for index in column_blocks[residue]]
        block = component_block(L, row_labels, column_labels, 0, coefficients)
        right_full, right_nullity = block.nullspace()
        left_full, left_nullity = block.transpose().nullspace()
        right = _R._S.leading_columns(right_full, right_nullity, 3)
        left = _R._S.leading_columns(left_full, left_nullity, 3)
        homology[residue] = {
            "block": block,
            "right": right,
            "left": left,
            "rows": block.nrows(),
            "columns": block.ncols(),
            "rank": block.rank(),
        }

    arrows = []
    for source in residues:
        target = ((source[0] + 1) % 4, (source[1] + 1) % 4)
        middle = component_block(
            L,
            [all_rows[index] for index in row_blocks[target]],
            [all_columns[index] for index in column_blocks[source]],
            1,
            coefficients,
        )
        obstruction = homology[target]["left"].transpose() * middle * homology[source]["right"]
        def edge_x(e, r, _k, _ell):
            return L + r + e == 2 * L

        def edge_y(e, r, _k, _ell):
            return L + r - e == 2 * L

        def edge_diagonal(_e, r, _k, _ell):
            return r == 0

        def boundary(e, r, k, ell):
            return edge_x(e, r, k, ell) or edge_y(e, r, k, ell) or edge_diagonal(e, r, k, ell)

        def induced_rank(predicate):
            restricted = component_block(
                L,
                [all_rows[index] for index in row_blocks[target]],
                [all_columns[index] for index in column_blocks[source]],
                1,
                coefficients,
                predicate,
            )
            return (
                homology[target]["left"].transpose()
                * restricted
                * homology[source]["right"]
            ).rank()
        arrows.append(
            {
                "source": source,
                "target": target,
                "source_kernel": homology[source]["right"].ncols(),
                "target_cokernel": homology[target]["left"].ncols(),
                "rank": obstruction.rank(),
                "edge_x_rank": induced_rank(edge_x),
                "edge_y_rank": induced_rank(edge_y),
                "edge_diagonal_rank": induced_rank(edge_diagonal),
                "boundary_union_rank": induced_rank(boundary),
                "interior_rank": induced_rank(lambda e, r, k, ell: not boundary(e, r, k, ell)),
            }
        )
    return {
        "L": L,
        "blocks": [
            {
                "residue": residue,
                **{key: value for key, value in homology[residue].items() if key not in {"block", "right", "left"}},
                "kernel": homology[residue]["right"].ncols(),
                "cokernel": homology[residue]["left"].ncols(),
            }
            for residue in residues
        ],
        "arrows": arrows,
        "total_first_bockstein_rank": sum(arrow["rank"] for arrow in arrows),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("degrees", nargs="*", type=int, default=[1, 2, 3, 4])
    args = parser.parse_args()
    for degree in args.degrees:
        print(profile(degree), flush=True)

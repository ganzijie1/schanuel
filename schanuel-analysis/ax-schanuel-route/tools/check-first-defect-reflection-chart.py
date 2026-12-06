#!/usr/bin/env python3
"""Split the first-defect Pluecker chart into reflection parity blocks.

This is a finite chart audit, not an all-L unisolvence theorem.  It exposes
an exact determinant factorization that the unsymmetrized lexicographic
chart hides, and records where that original chart fails to be reflection
closed.
"""

from __future__ import annotations

import argparse
import hashlib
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


PLUECKER = load(
    "check-first-defective-page-depth-two-pluecker.py",
    "reflection_first_defect",
)


def reflected(column):
    i, j, u, v = column
    return j, i, v, u


def restriction(matrix, row_indices, column_indices):
    out = nmod_mat(
        len(row_indices), len(column_indices), matrix.modulus()
    )
    for r, source_row in enumerate(row_indices):
        for c, source_column in enumerate(column_indices):
            if matrix[source_row, source_column]:
                out[r, c] = matrix[source_row, source_column]
    return out


def parity_data(L: int, prime: int):
    B, old_rows, endpoint_rows, columns, matrix = PLUECKER.build(L, prime)
    rows = old_rows + endpoint_rows
    column_index = {column: index for index, column in enumerate(columns)}
    row_index = {row: index for index, row in enumerate(rows)}
    assert all(reflected(column) in column_index for column in columns)
    assert all((q, -n) in row_index for q, n in rows)

    # One representative from each reflection orbit, in the inherited
    # staircase order.  An orbit is stored as indices (c,Rc).
    orbits = []
    for c, column in enumerate(columns):
        rc = column_index[reflected(column)]
        if c <= rc:
            orbits.append((c, rc))

    plus_rows = [row_index[row] for row in rows if row[1] >= 0]
    minus_rows = [row_index[row] for row in rows if row[1] > 0]
    plus = nmod_mat(len(plus_rows), len(orbits), prime)
    minus = nmod_mat(len(minus_rows), len(orbits), prime)
    for target, source_row in enumerate(plus_rows):
        for orbit, (c, rc) in enumerate(orbits):
            value = matrix[source_row, c]
            if c != rc:
                value += matrix[source_row, rc]
            plus[target, orbit] = value
    for target, source_row in enumerate(minus_rows):
        for orbit, (c, rc) in enumerate(orbits):
            if c != rc:
                minus[target, orbit] = (
                    matrix[source_row, c] - matrix[source_row, rc]
                )
    return {
        "B": B,
        "rows": rows,
        "columns": columns,
        "matrix": matrix,
        "orbits": orbits,
        "plus_rows": plus_rows,
        "minus_rows": minus_rows,
        "plus": plus,
        "minus": minus,
    }


def discover(matrix):
    reduced, rank = matrix.rref()
    assert rank == matrix.nrows()
    return PLUECKER.pivot_columns(reduced, rank)


def parity_minor(data, parity: str, selected):
    matrix = data[parity]
    return restriction(matrix, range(matrix.nrows()), selected)


def full_parity_chart(data, plus_selected, minus_selected):
    """Use c+Rc in the plus chart and c-Rc in the minus chart."""
    matrix = data["matrix"]
    orbits = data["orbits"]
    size = matrix.nrows()
    assert len(plus_selected) + len(minus_selected) == size
    out = nmod_mat(size, size, matrix.modulus())
    target = 0
    for orbit in plus_selected:
        c, rc = orbits[orbit]
        for row in range(size):
            out[row, target] = (
                matrix[row, c]
                + (matrix[row, rc] if c != rc else 0)
            )
        target += 1
    for orbit in minus_selected:
        c, rc = orbits[orbit]
        assert c != rc
        for row in range(size):
            out[row, target] = matrix[row, c] - matrix[row, rc]
        target += 1
    return out


def diagonal_anchor(L: int):
    """The first 2L+2 fixed columns in total-degree staircase order."""
    answer = []
    degree = 0
    while len(answer) < 2 * L + 2:
        for i in range(min(L, degree) + 1):
            u = degree - i
            answer.append((i, i, u, u))
            if len(answer) == 2 * L + 2:
                return answer
        degree += 1
    raise AssertionError("unreachable")


def original_orbit_chart(data, minus_selected, fixed_selected):
    """Take both original columns in each odd orbit, then fixed columns."""
    selected = []
    for orbit in minus_selected:
        c, rc = data["orbits"][orbit]
        assert c != rc
        selected.extend((c, rc))
    for orbit in fixed_selected:
        c, rc = data["orbits"][orbit]
        assert c == rc
        selected.append(c)
    assert len(selected) == data["matrix"].nrows()
    return restriction(data["matrix"], range(data["matrix"].nrows()), selected)


def fingerprint(data, selected):
    columns = data["columns"]
    coordinates = [columns[data["orbits"][orbit][0]] for orbit in selected]
    return hashlib.sha256(repr(coordinates).encode("ascii")).hexdigest()[:20]


def original_reflection_defect(data):
    reduced, rank = data["matrix"].rref()
    selected = PLUECKER.pivot_columns(reduced, rank)
    selected_columns = {data["columns"][index] for index in selected}
    reflected_columns = {reflected(column) for column in selected_columns}
    # The two sides of the symmetric difference have the same cardinality.
    left = selected_columns - reflected_columns
    right = reflected_columns - selected_columns
    assert len(left) == len(right)
    return len(left)


def audit(L: int, primes):
    discovery = parity_data(L, primes[0])
    greedy_plus_selected = discover(discovery["plus"])
    minus_selected = discover(discovery["minus"])
    assert set(minus_selected) <= set(greedy_plus_selected)
    assert len(greedy_plus_selected) - len(minus_selected) == 2 * L + 2

    orbit_by_column = {
        discovery["columns"][c]: orbit
        for orbit, (c, _rc) in enumerate(discovery["orbits"])
    }
    anchor_columns = diagonal_anchor(L)
    assert all(column in orbit_by_column for column in anchor_columns)
    fixed_selected = [orbit_by_column[column] for column in anchor_columns]
    assert all(
        discovery["orbits"][orbit][0] == discovery["orbits"][orbit][1]
        for orbit in fixed_selected
    )
    assert not (set(fixed_selected) & set(minus_selected))
    # This is the reflection-stable original-column chart: common odd
    # orbits plus a closed diagonal Ferrers anchor for the zero rows.
    plus_selected = minus_selected + fixed_selected
    assert len(plus_selected) == discovery["plus"].nrows()

    plus_fingerprint = fingerprint(discovery, plus_selected)
    minus_fingerprint = fingerprint(discovery, minus_selected)
    reflection_defect = original_reflection_defect(discovery)
    determinants = {}
    for prime in primes:
        data = parity_data(L, prime)
        # The same coordinate chart, not a newly discovered one, is audited
        # at every later prime.
        plus_minor = parity_minor(data, "plus", plus_selected)
        minus_minor = parity_minor(data, "minus", minus_selected)
        det_plus = int(plus_minor.det())
        det_minus = int(minus_minor.det())
        assert det_plus and det_minus

        full = full_parity_chart(data, plus_selected, minus_selected)
        det_full = int(full.det())
        pairs = len(data["minus_rows"])
        product = (pow(2, pairs, prime) * det_plus * det_minus) % prime
        # The sign depends only on the inherited ordering of reflected rows.
        assert det_full in (product, (-product) % prime)

        original = original_orbit_chart(data, minus_selected, fixed_selected)
        det_original = int(original.det())
        # Passing from (c,Rc) to (c+Rc,c-Rc) contributes 2^N_-,
        # exactly cancelling the reflection-row factor in (2.1).
        parity_product = (det_plus * det_minus) % prime
        assert det_original in (parity_product, (-parity_product) % prime)
        determinants[prime] = {
            "plus": det_plus,
            "minus": det_minus,
            "full": det_full,
            "original_reflection_stable_minor": det_original,
            "factorization_sign": 1 if det_full == product else -1,
        }

    return {
        "L": L,
        "full_size": len(discovery["rows"]),
        "reflection_orbits": len(discovery["orbits"]),
        "plus_size": len(plus_selected),
        "minus_size": len(minus_selected),
        "minus_chart_is_contained_in_plus_chart": True,
        "extra_plus_orbits": len(plus_selected) - len(minus_selected),
        "extra_plus_anchor": anchor_columns,
        "original_lex_chart_unpaired_orbits": reflection_defect,
        "plus_fingerprint": plus_fingerprint,
        "minus_fingerprint": minus_fingerprint,
        "determinants_mod_p": determinants,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("degrees", nargs="*", type=int, default=[2, 3, 4, 5, 6])
    parser.add_argument(
        "--primes", nargs="*", type=int, default=[1_000_003, 1_000_033]
    )
    args = parser.parse_args()
    for degree in args.degrees:
        print(audit(degree, args.primes), flush=True)
    print("PASS: first-defect chart splits into reflection parity determinants")

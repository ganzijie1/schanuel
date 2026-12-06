#!/usr/bin/env python3
"""First actual terminal-beta / parameterized Macaulay-Psi calculation.

The Hermite side is the literal L=2 terminal presentation.  The Macaulay
side is deliberately parameterized: terminal beta contains no circuit
Taylor coefficients, so two circuit ideals with different local dimension
must give different answers to the pointed-Psi existence question.
"""

from __future__ import annotations

import importlib.util
from pathlib import Path

from flint import nmod_mat
from sympy import Matrix, symbols, zeros


HERE = Path(__file__).resolve().parent


def load(filename: str, name: str):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


ANALYZER = load("analyze-logproduct-stirling-hilbert.py", "psi_small_analyzer")
ATTACH = load("check-terminal-ferrers-attachment.py", "psi_small_attach")
CENTERED = load("check-logproduct-centered-stirling.py", "psi_small_centered")


def residue(value, prime: int) -> int:
    return (value.numerator % prime) * pow(value.denominator % prime, -1, prime) % prime


def column_matrix(rows: int, sparse_columns, label_index, prime: int):
    matrix = nmod_mat(rows, len(sparse_columns), prime)
    for j, column in enumerate(sparse_columns):
        for label, value in column.items():
            matrix[label_index[label], j] = residue(value, prime)
    return matrix


def select_columns(matrix, indices, prime: int):
    out = nmod_mat(matrix.nrows(), len(indices), prime)
    for j, source_j in enumerate(indices):
        for i in range(matrix.nrows()):
            out[i, j] = matrix[i, source_j]
    return out


def hstack(left, right, prime: int):
    assert left.nrows() == right.nrows()
    out = nmod_mat(left.nrows(), left.ncols() + right.ncols(), prime)
    for i in range(out.nrows()):
        for j in range(left.ncols()):
            out[i, j] = left[i, j]
        for j in range(right.ncols()):
            out[i, left.ncols() + j] = right[i, j]
    return out


def actual_l2_terminal_beta(prime: int):
    """Check the literal beta_2 presentation and its quotient effect."""
    L = 2
    Q = ATTACH.terminal_order(L)
    cutoff = Q + 1
    basis, labels, sparse_rows = ANALYZER.labeled_rows(L, cutoff, prime)
    label_index = {label: i for i, label in enumerate(labels)}

    # J has one column per Hermite label and takes coefficients to the finite
    # centered source.  This is the orientation used in Note 1004.
    J = nmod_mat(len(basis), len(labels), prime)
    for j, row in enumerate(sparse_rows):
        for i, value in row.items():
            J[i, j] = value

    old_indices = [i for i, (q, _h) in enumerate(labels) if q < Q]
    shell_indices = [i for i, (q, _h) in enumerate(labels) if q == Q]
    J_old = select_columns(J, old_indices, prime)
    old_rank = J_old.rank()
    pointed_carrier = len(basis) - old_rank
    assert pointed_carrier == 17

    full_columns = ATTACH.ferrers_terminal_columns(L)
    assert len(full_columns) == 6
    beta_full = column_matrix(len(labels), full_columns, label_index, prime)
    assert beta_full.rank() == 6
    assert J * beta_full == nmod_mat(len(basis), 6, prime)

    # beta is the restriction of each genuine relation to the terminal shell.
    beta_shell = nmod_mat(len(labels), 6, prime)
    shell_set = set(shell_indices)
    for i in shell_set:
        for j in range(6):
            beta_shell[i, j] = beta_full[i, j]
    assert beta_shell.rank() == 6

    # J_* beta is generally nonzero in V, but is zero in P_2=V/im(J_<).
    terminal_image = J * beta_shell
    assert terminal_image.rank() == 6
    assert hstack(J_old, terminal_image, prime).rank() == old_rank

    # The centered anchor is a genuinely nonzero class of P_2 and is not
    # produced by beta.  Thus beta supplies descent but no pointed map.
    anchor_sparse = CENTERED.centered_anchor(basis, prime)
    anchor = nmod_mat(len(basis), 1, prime)
    for i, value in anchor_sparse.items():
        anchor[i, 0] = value
    assert hstack(J_old, anchor, prime).rank() == old_rank + 1

    return {
        "prime": prime,
        "L": L,
        "terminal_order": Q,
        "beta_rank": beta_shell.rank(),
        "terminal_image_rank_before_quotient": terminal_image.rank(),
        "terminal_image_rank_in_P": 0,
        "dim_P": pointed_carrier,
        "anchor_gain_in_P": 1,
    }


def parameterized_macaulay_targets():
    """Same endpoint presentation, opposite pointed-Psi answers.

    Basis order in A/m^3 is 1,x,y,x^2,xy,y^2.  For I_a=(y-a*x),
    coefficient extraction on the line y=a*x gives a normalized inverse-
    system vector.  For I_0=(x,y), no functional can both annihilate the
    ideal and take value one on x^2.
    """
    a = symbols("a")
    # Rows F, xF, yF for F=y-a*x.
    M_curve = Matrix([
        [0, -a, 1, 0, 0, 0],
        [0, 0, 0, -a, 1, 0],
        [0, 0, 0, 0, -a, 1],
    ])
    lam_curve = Matrix([0, 0, 0, 1, a, a**2])
    assert M_curve * lam_curve == zeros(3, 1)
    assert lam_curve[3] == 1

    # Full truncated rows of the isolated ideal (x,y).
    M_point = Matrix([
        [0, 1, 0, 0, 0, 0],
        [0, 0, 1, 0, 0, 0],
        [0, 0, 0, 1, 0, 0],
        [0, 0, 0, 0, 1, 0],
        [0, 0, 0, 0, 0, 1],
    ])
    pointed_row = Matrix([[0, 0, 0, 1, 0, 0]])
    coefficient = M_point.col_join(pointed_row)
    rhs = Matrix([0, 0, 0, 0, 0, 1])
    assert coefficient.rank() < coefficient.row_join(rhs).rank()

    # Even on the positive-dimensional branch, the actual Psi coefficients
    # depend on the omitted circuit parameter a.
    assert lam_curve.diff(a) != zeros(6, 1)
    return {
        "curve_macaulay_rank": M_curve.rank(),
        "curve_pointed_solution": tuple(lam_curve),
        "isolated_macaulay_rank": M_point.rank(),
        "isolated_pointed_system_consistent": False,
        "parameter_derivative": tuple(lam_curve.diff(a)),
    }


if __name__ == "__main__":
    actual = [actual_l2_terminal_beta(p) for p in (1_000_003, 1_000_033)]
    target = parameterized_macaulay_targets()
    print({"actual_terminal_beta": actual})
    print({"parameterized_macaulay_targets": target})
    print("PASS: beta_2 gives descent, while pointed Psi depends on omitted circuit data")

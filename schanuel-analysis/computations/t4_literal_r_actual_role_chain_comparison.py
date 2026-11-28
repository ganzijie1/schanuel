"""Typed comparison from the repaired literal R face to the actual role endpoint.

The proof is local in multiplier degree.  Extra (mode, Euler-order) production
columns are interpolated by the six actual columns with modes 0,1 and orders
0,1,2.  The actual conormal differential has content three, so the comparison
is rational with optimal denominator three.  Matrices are kept at the raw
K0 tensor component; this is exactly the first component of Tot_1 -> Tot_0.
"""

from __future__ import annotations

import sympy as sp

from t4_actual_evaluation_row_intertwining import evaluation_row
from t4_actual_labelled_multigenerator_four_face import production_conormal_complex
from t4_actual_labelled_multigenerator_four_face import signed_total_differential
from crc_wmtt_four_face_totalization import four_face_completion
from t4_literal_consumer_augmentation import repaired_production
from t4_literal_source_mapping_cone_repair import common_enlargement
from t4_production_conormal_window_embedding import (
    production_matrix,
    source_labels,
    target_labels,
)


ACTUAL_PAIRS = tuple((mode, order) for mode in range(2) for order in range(3))


def local_interpolation_table():
    """Integer coordinates of every extra local column in the actual six."""
    rows = target_labels(0, ordinary_order=1, colours=1)
    actual = [(0, mode, order) for mode, order in ACTUAL_PAIRS]
    basis = production_matrix(rows, actual)
    assert basis.rank() == 6

    pairs = set()
    added, _ = common_enlargement(2)
    pairs.update((mode, order) for _, mode, order in added)
    table = {}
    for pair in sorted(pairs):
        rhs = production_matrix(rows, [(0, *pair)])
        solution, parameters = basis.gauss_jordan_solve(rhs)
        solution = solution.subs({parameter: 0 for parameter in parameters})
        assert basis * solution == rhs
        assert all(value.q == 1 for value in solution)
        table[pair] = sp.ImmutableSparseMatrix(solution)
    return table


LOCAL_TABLE = local_interpolation_table()


def label_interpolation(q: int, literal_columns):
    """Block-diagonal, shift-equivariant map literal labels -> actual labels."""
    actual = source_labels(q, modes=2, orders=3)
    index = {label: position for position, label in enumerate(actual)}
    entries = {}
    for column, (degree, mode, order) in enumerate(literal_columns):
        if (mode, order) in ACTUAL_PAIRS:
            entries[(index[(degree, mode, order)], column)] = 1
            continue
        vector = LOCAL_TABLE[(mode, order)]
        for local_row, value in vector.todok().items():
            row = index[(degree, *ACTUAL_PAIRS[local_row[0]])]
            entries[(row, column)] = value
    return sp.SparseMatrix(len(actual), len(literal_columns), entries)


def target_comparison(q: int, literal_rows):
    """Identity on common rows, with the unique evaluation boundary repaired."""
    actual = target_labels(q, ordinary_order=1, colours=1)
    index = {label: position for position, label in enumerate(actual)}
    entries = {}
    for column, label in enumerate(literal_rows):
        if label in index:
            entries[(index[label], column)] = 1
    top_constant = (q + 2, 0, 0)
    assert top_constant in literal_rows and top_constant not in index
    entries[(index[(0, 0, 0)], literal_rows.index(top_constant))] = 3 ** (q + 2)
    return sp.SparseMatrix(len(actual), len(literal_rows), entries)


def role_lift(interpolation: sp.MatrixBase):
    """Use shifted_f, whose evaluated conormal coefficient is three."""
    entries = {
        (6 * label + 0, column): sp.Rational(value, 3)
        for (label, column), value in sp.SparseMatrix(interpolation).todok().items()
    }
    return sp.SparseMatrix(6 * interpolation.rows, interpolation.cols, entries)


def certificate(q: int):
    literal_rows, literal_columns, d_literal = repaired_production(q, "R")
    actual_rows = target_labels(q, ordinary_order=1, colours=1)
    actual_labels, phi, (d_actual, _, _) = production_conormal_complex(q, actual_rows)
    assert actual_labels == source_labels(q, modes=2, orders=3)

    j0 = target_comparison(q, literal_rows)
    interpolation = label_interpolation(q, literal_columns)
    j1 = role_lift(interpolation)

    # The top constant tail is a genuine zero row, not a discarded equation.
    top = literal_rows.index((q + 2, 0, 0))
    assert d_literal[top, :] == sp.zeros(1, d_literal.cols)
    assert j0 * d_literal == production_matrix(actual_rows, literal_columns)
    assert phi * interpolation == j0 * d_literal
    assert d_actual * j1 == j0 * d_literal

    epsilon_literal = evaluation_row(literal_rows, 3, 0, 0)
    epsilon_actual = evaluation_row(actual_rows, 3, 0, 0)
    assert epsilon_actual * j0 == epsilon_literal

    cleared = 3 * j1
    assert all(value.q == 1 for value in cleared.todok().values())
    assert d_actual * cleared == 3 * j0 * d_literal

    common = set(actual_labels)
    added = [label for label in literal_columns if label not in common]
    tails = [label for label in literal_rows if label not in set(actual_rows)]
    return {
        "literal_shape": d_literal.shape,
        "actual_raw_role_shape": d_actual.shape,
        "added_literal_source_labels": len(added),
        "tail_target_rows": len(tails),
        "rational_chain_identity": True,
        "evaluation_compatible": True,
        "cleared_chain_identity_factor": 3,
        "max_integer_interpolation_entry": max(
            abs(int(value)) for value in interpolation.todok().values()
        ),
    }


def strict_window_naturality_obstruction():
    """The label-faithful J0 cannot commute with naive q truncations."""
    q = 2
    rows_q, _, _ = repaired_production(q, "R")
    rows_next, _, _ = repaired_production(q + 1, "R")
    actual_q = target_labels(q, 1, 1)
    actual_next = target_labels(q + 1, 1, 1)
    j0_q = target_comparison(q, rows_q)
    j0_next = target_comparison(q + 1, rows_next)

    boundary = (q + 2, 0, 0)
    source_column = rows_next.index(boundary)
    # Restrict the next actual window to the old one and compare with the old
    # source restriction.  The next map is identity on boundary, so it dies;
    # the old evaluation-compatible map sends it to 3^(q+2) times the constant.
    restrict_actual = sp.zeros(len(actual_q), len(actual_next))
    next_index = {label: i for i, label in enumerate(actual_next)}
    for i, label in enumerate(actual_q):
        restrict_actual[i, next_index[label]] = 1
    left = restrict_actual * j0_next[:, source_column]
    right = j0_q[:, rows_q.index(boundary)]
    assert left == sp.zeros(len(actual_q), 1)
    assert right[actual_q.index((0, 0, 0)), 0] == 3 ** (q + 2)
    return {
        "strict_naive_truncation_natural": False,
        "witness_label": boundary,
        "left_constant_coefficient": 0,
        "right_constant_coefficient": 3 ** (q + 2),
        "minimal_target_boundary_cells_per_window": 1,
    }


def full_endpoint_q2_certificate():
    """Embed the comparison in the literal 144 x 1164 actual endpoint."""
    q = 2
    literal_rows, literal_columns, d_literal = repaired_production(q, "R")
    actual_rows = target_labels(q, ordinary_order=1, colours=1)
    _, _, actual_complex = production_conormal_complex(q, actual_rows)
    d_a1, d_a2, d_a3 = actual_complex

    d_k1, d_k2, _, _, _, _, _ = four_face_completion()
    kdiff = {1: sp.SparseMatrix(d_k1), 2: sp.SparseMatrix(d_k2)}
    kdims = [d_k1.rows, d_k1.cols, d_k2.cols]
    adiff = {1: d_a1, 2: d_a2, 3: d_a3}
    adims = [d_a1.rows, d_a1.cols, d_a2.cols, d_a3.cols]
    endpoint = signed_total_differential(kdiff, adiff, kdims, adims, 1)
    assert endpoint.shape == (144, 1164)

    raw_j0 = target_comparison(q, literal_rows)
    raw_j1 = role_lift(label_interpolation(q, literal_columns))
    full_j0 = sp.SparseMatrix(
        endpoint.rows,
        len(literal_rows),
        raw_j0.todok(),
    )
    full_j1 = sp.SparseMatrix(
        endpoint.cols,
        len(literal_columns),
        raw_j1.todok(),
    )
    assert endpoint * full_j1 == full_j0 * d_literal

    full_epsilon = sp.zeros(1, endpoint.rows)
    full_epsilon[:, :len(actual_rows)] = evaluation_row(actual_rows, 3, 0, 0)
    assert full_epsilon * full_j0 == evaluation_row(literal_rows, 3, 0, 0)
    return {
        "actual_endpoint_shape": endpoint.shape,
        "J0_shape": full_j0.shape,
        "J1_shape": full_j1.shape,
        "full_endpoint_chain_identity": True,
        "full_endpoint_evaluation_identity": True,
    }


def main():
    records = {q: certificate(q) for q in range(1, 7)}
    assert records[2]["added_literal_source_labels"] == 38
    assert records[2]["tail_target_rows"] == 14

    # Optimality: every entry of d_actual is divisible by 3, while the common
    # literal column (0,0,0) has a unit entry after J0.  An integral J1 is impossible.
    rows, columns, d_literal = repaired_production(2, "R")
    j0 = target_comparison(2, rows)
    unit_column = columns.index((0, 0, 0))
    assert sp.gcd_list(list(j0 * d_literal[:, unit_column])) == 1
    actual_rows = target_labels(2, 1, 1)
    _, _, (d_actual, _, _) = production_conormal_complex(2, actual_rows)
    assert sp.gcd_list(list(d_actual)) == 3

    print({
        "typed_totalization_component": "fixed K0 tensor (A1 -> A0)",
        "local_integer_interpolation_pairs": len(LOCAL_TABLE),
        "source_formula_shift_equivariant_and_window_independent": True,
        "q2_requested_counts": {"added_sources": 38, "tail_rows": 14},
        "optimal_common_denominator": 3,
        "strict_window_naturality": strict_window_naturality_obstruction(),
        "full_q2_endpoint_embedding": full_endpoint_q2_certificate(),
        "regression_q_1_to_6": records,
        "T4_LITERAL_R_ACTUAL_ROLE_CHAIN_COMPARISON": "PASS",
    })


if __name__ == "__main__":
    main()

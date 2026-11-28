"""Combined B/R literal-to-actual comparison and cancellation audit.

The R target is stabilized by one moving top halo cell.  Both comparisons
are then cleared with the common factor six.  The resulting integral maps
form honest mapping cones, but are controlled isogenies rather than based
Cone(id) blocks: their target pivots are six, not units.
"""

from __future__ import annotations

from math import lcm

import sympy as sp

from t4_actual_labelled_multigenerator_four_face import production_conormal_complex
from t4_literal_consumer_augmentation import repaired_production
from t4_literal_r_actual_role_chain_comparison import (
    label_interpolation,
    role_lift,
)
from t4_production_conormal_window_embedding import target_labels


COMMON_DENOMINATOR = 6


def denominator(matrix: sp.MatrixBase) -> int:
    result = 1
    for value in matrix:
        result = lcm(result, int(sp.denom(value)))
    return result


def matrix_norms(matrix: sp.MatrixBase):
    row = max((sum(abs(x) for x in matrix.row(i)) for i in range(matrix.rows)), default=0)
    column = max(
        (sum(abs(x) for x in matrix[:, j]) for j in range(matrix.cols)), default=0
    )
    return row, column


def b_comparison(q: int):
    literal_rows, literal_columns, d_literal = repaired_production(q, "B")
    actual_rows = target_labels(q, ordinary_order=1, colours=1)
    actual_labels, phi, (d_actual, _, _) = production_conormal_complex(q, actual_rows)

    j0 = sp.zeros(len(actual_rows), len(literal_rows))
    for row, label in enumerate(actual_rows):
        j0[row, literal_rows.index(label)] = 1
    required = j0 * d_literal
    # Use the shift-equivariant local integer interpolation.  The earlier
    # free-parameters-zero RREF section had denominator two, but that was a
    # nonintegral choice of section rather than a column-lattice obstruction.
    coefficients = label_interpolation(q, literal_columns)
    assert phi * coefficients == required

    j1 = sp.zeros(d_actual.cols, len(literal_columns))
    for label in range(len(actual_labels)):
        j1[6 * label, :] = coefficients[label, :] / 3
    assert d_actual * j1 == required
    epsilon_actual = sp.Matrix(
        [[3 ** label[0] if label[1:] == (0, 0) else 0 for label in actual_rows]]
    )
    epsilon_literal = sp.Matrix(
        [[3 ** label[0] if label[1:] == (0, 0) else 0 for label in literal_rows]]
    )
    assert epsilon_actual * j0 == epsilon_literal
    return {
        "rows": literal_rows,
        "columns": literal_columns,
        "d_literal": d_literal,
        "actual_rows": actual_rows,
        "actual_labels": actual_labels,
        "phi": phi,
        "d_actual": d_actual,
        "j0": j0,
        "j1": j1,
        "coefficients": coefficients,
        "epsilon_actual": epsilon_actual,
        "epsilon_literal": epsilon_literal,
    }


def r_comparison_with_halo(q: int):
    literal_rows, literal_columns, d_literal = repaired_production(q, "R")
    actual_rows = target_labels(q, ordinary_order=1, colours=1)
    actual_labels, _, (d_actual_raw, _, _) = production_conormal_complex(q, actual_rows)
    halo = (q + 2, 0, 0)
    assert halo in literal_rows and halo not in actual_rows
    assert d_literal[literal_rows.index(halo), :] == sp.zeros(1, d_literal.cols)

    # The halo is a genuine target cell with zero incoming differential.
    d_actual = d_actual_raw.col_join(sp.zeros(1, d_actual_raw.cols))
    stabilized_rows = [("actual", label) for label in actual_rows] + [("halo", halo)]
    j0 = sp.zeros(len(stabilized_rows), len(literal_rows))
    for row, label in enumerate(actual_rows):
        j0[row, literal_rows.index(label)] = 1
    j0[-1, literal_rows.index(halo)] = 1

    interpolation = label_interpolation(q, literal_columns)
    j1 = role_lift(interpolation)
    assert actual_labels == target_source_labels(q)
    assert d_actual * j1 == j0 * d_literal

    epsilon_actual = sp.Matrix(
        [[3 ** label[0] if label[1:] == (0, 0) else 0 for label in actual_rows]]
    )
    epsilon_stable = epsilon_actual.row_join(sp.Matrix([[3 ** (q + 2)]]))
    epsilon_literal = sp.Matrix(
        [[3 ** label[0] if label[1:] == (0, 0) else 0 for label in literal_rows]]
    )
    assert epsilon_stable * j0 == epsilon_literal
    return {
        "rows": literal_rows,
        "columns": literal_columns,
        "d_literal": d_literal,
        "actual_rows": actual_rows,
        "stabilized_rows": stabilized_rows,
        "actual_labels": actual_labels,
        "d_actual": d_actual,
        "j0": j0,
        "j1": j1,
        "epsilon_actual": epsilon_stable,
        "epsilon_literal": epsilon_literal,
        "halo": halo,
    }


def target_source_labels(q: int):
    # Kept local to make the equality assertion independent of implementation
    # ordering in the interpolation helper.
    return [(s, mode, order) for s in range(q + 1) for mode in range(2) for order in range(3)]


def rank_mod_prime(matrix: sp.MatrixBase, prime: int) -> int:
    values = [[int(matrix[i, j]) % prime for j in range(matrix.cols)] for i in range(matrix.rows)]
    rank = 0
    for column in range(matrix.cols):
        pivot = next((row for row in range(rank, matrix.rows) if values[row][column]), None)
        if pivot is None:
            continue
        values[rank], values[pivot] = values[pivot], values[rank]
        inverse = pow(values[rank][column], -1, prime)
        values[rank] = [(inverse * value) % prime for value in values[rank]]
        for row in range(matrix.rows):
            if row != rank and values[row][column]:
                factor = values[row][column]
                values[row] = [
                    (a - factor * b) % prime for a, b in zip(values[row], values[rank])
                ]
        rank += 1
    return rank


def check_mapping_cone(data):
    d_actual = data["d_actual"]
    d_literal = data["d_literal"]
    j0 = data["j0"]
    j1 = data["j1"]
    d1 = d_actual.row_join(COMMON_DENOMINATOR * j0)
    d2 = (-COMMON_DENOMINATOR * j1).col_join(d_literal)
    assert denominator(d1) == denominator(d2) == 1
    assert d1 * d2 == sp.zeros(d1.rows, d2.cols)
    return {
        "D1_shape": d1.shape,
        "D2_shape": d2.shape,
        "D1_norms_row_column": matrix_norms(d1),
        "D2_norms_row_column": matrix_norms(d2),
        "square_zero": True,
    }


def assert_naturality(left, right, face: str):
    right_literal_rows = {label: i for i, label in enumerate(right["rows"])}
    right_literal_columns = {label: i for i, label in enumerate(right["columns"])}
    right_actual_labels = {label: i for i, label in enumerate(right["actual_labels"])}

    # Source comparison commutes with ordinary inclusion.
    for old_column, label in enumerate(left["columns"]):
        new_column = right_literal_columns[label]
        embedded = sp.zeros(right["j1"].rows, 1)
        for old_label, actual_label in enumerate(left["actual_labels"]):
            new_label = right_actual_labels[actual_label]
            embedded[6 * new_label : 6 * new_label + 6, 0] = left["j1"][
                6 * old_label : 6 * old_label + 6, old_column
            ]
        assert embedded == right["j1"][:, new_column]

    # Target comparison.  For R, the old halo becomes an ordinary actual row.
    if face == "R":
        right_stable = {label: i for i, label in enumerate(right["stabilized_rows"])}
        inclusion = sp.zeros(len(right["stabilized_rows"]), len(left["stabilized_rows"]))
        for old_index, (kind, label) in enumerate(left["stabilized_rows"]):
            new_key = ("actual", label) if kind == "halo" else (kind, label)
            inclusion[right_stable[new_key], old_index] = 1
    else:
        right_rows = {label: i for i, label in enumerate(right["actual_rows"])}
        inclusion = sp.zeros(len(right["actual_rows"]), len(left["actual_rows"]))
        for old_index, label in enumerate(left["actual_rows"]):
            inclusion[right_rows[label], old_index] = 1
    literal_inclusion = sp.zeros(len(right["rows"]), len(left["rows"]))
    for old_index, label in enumerate(left["rows"]):
        if (
            face == "R"
            and label in right["actual_rows"]
            and label not in left["actual_rows"]
            and label != left["halo"]
        ):
            # These nonconstant R-tail coordinates are zero equations with
            # zero evaluation.  The reduced window transition kills them.
            assert left["d_literal"][old_index, :] == sp.zeros(1, left["d_literal"].cols)
            assert left["epsilon_literal"][0, old_index] == 0
            continue
        literal_inclusion[right_literal_rows[label], old_index] = 1
    assert inclusion * left["j0"] == right["j0"] * literal_inclusion

    source_inclusion = sp.zeros(len(right["columns"]), len(left["columns"]))
    for old_index, label in enumerate(left["columns"]):
        source_inclusion[right_literal_columns[label], old_index] = 1
    assert literal_inclusion * left["d_literal"] == right["d_literal"] * source_inclusion


def main():
    records = {}
    data = {}
    for face in ("B", "R"):
        constructor = b_comparison if face == "B" else r_comparison_with_halo
        left, right = constructor(1), constructor(2)
        assert_naturality(left, right, face)
        data[face] = right
        records[face] = {
            "q1_to_q2_chain_natural": True,
            "q2_J0_rank_codomain": (right["j0"].rank(), right["j0"].rows),
            "J1_denominator_q1_q2": (denominator(left["j1"]), denominator(right["j1"])),
            "cleared_J0_norms_row_column": matrix_norms(COMMON_DENOMINATOR * right["j0"]),
            "cleared_J1_norms_row_column": matrix_norms(COMMON_DENOMINATOR * right["j1"]),
            "mapping_cone": check_mapping_cone(right),
        }

    assert records["B"]["J1_denominator_q1_q2"] == (3, 3)
    assert records["R"]["J1_denominator_q1_q2"] == (3, 3)

    # Every nonzero entry of 6*J0 is divisible by six.  Hence the cleared
    # target comparison contains no unimodular pivot and cannot be cancelled
    # as a based Cone(id).  Evaluation is transported only after multiplication
    # by six, so a primitive post-cancellation endpoint is not defined.
    for face in ("B", "R"):
        cleared_j0 = COMMON_DENOMINATOR * data[face]["j0"]
        assert all(int(value) % 6 == 0 for value in cleared_j0 if value)
        assert not any(abs(int(value)) == 1 for value in cleared_j0)
        assert (
            data[face]["epsilon_actual"] * cleared_j0
            == COMMON_DENOMINATOR * data[face]["epsilon_literal"]
        )
        # Lower bound three: the actual role differential has content three,
        # whereas the required target image contains a primitive entry.
        assert sp.gcd_list(list(data[face]["d_actual"])) == 3
        assert sp.gcd_list(list(data[face]["j0"] * data[face]["d_literal"])) == 1

    # R's halo is exactly the one requested moving boundary cell.
    assert data["R"]["halo"] == (4, 0, 0)
    assert data["R"]["d_actual"][-1, :] == sp.zeros(1, data["R"]["d_actual"].cols)
    assert data["R"]["epsilon_actual"][0, -1] == 3 ** 4

    print({
        "common_integral_comparison_denominator": COMMON_DENOMINATOR,
        "R_top_target_halo_cells_per_window": 1,
        "R_halo_boundary_is_zero": True,
        "R_halo_repairs_reduced_q1_to_q2_chain_naturality": True,
        "R_structural_zero_nonevaluation_tail_transition": "sent to zero",
        "face_records": records,
        "minimal_chain_killing_exponent": {"B": 3, "R": 3, "combined": 3},
        "requested_common_clearance_6_is_minimal": False,
        "reason_for_extra_factor_2_in_old_B_section": "nonintegral RREF section choice",
        "B_mod3_primitive_evaluation_obstruction": True,
        "cleared_evaluation_identity": "epsilon_actual*(6 J0)=6 epsilon_literal",
        "integral_unit_pivots_in_cleared_target_comparisons": 0,
        "controlled_isogeny_mapping_cones_emitted": True,
        "integral_common_bulk_cancellation_executable": False,
        "surviving_T0_T1_based_labels_emitted": False,
        "post_common_bulk_P_C_R_emitted": False,
        "L_P_C_K_R_status": "NOT_TYPED_BECAUSE_C_IS_NOT_EMITTED",
        "split_C_zero_substitution_used": False,
        "T4_COMBINED_BR_CHAIN_COMPARISON": "PASS",
    })


if __name__ == "__main__":
    main()

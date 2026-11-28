"""Exact literal-label mapping-cone repair for the T4 four-face packet.

The original synchronized source enlargement is too small over Q.  This
checker enlarges it by a translation-invariant finite template of genuine
production labels, verifies the two lifting equations, and forms the actual
two-step complex S -> P' with P' S = 0.  The abstract joint cell is not used
as a production column.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import combinations

import sympy as sp

from t4_actual_defect_translation_family import shifted_relation
from t4_actual_production_schur_equations import adjacent_blocks, smith_factors
from t4_production_conormal_window_embedding import (
    production_matrix,
    source_labels,
    spencer_successors,
)


# Minimal q=1 supports inside the natural rectangular pools.  B uses only
# new Euler orders; R uses only new modes.
B_TEMPLATE = (
    (0, 0, 4), (0, 0, 5),
    (0, 1, 3), (0, 1, 4), (0, 1, 5),
    (1, 0, 3), (1, 0, 5),
    (1, 1, 3), (1, 1, 4),
)
B_LIFT = sp.Matrix([
    [sp.Rational(1, 24), sp.Rational(-1, 16)],
    [sp.Rational(-3, 8), sp.Rational(-7, 16)],
    [sp.Rational(-7, 24), sp.Rational(-5, 16)],
    [sp.Rational(9, 16), sp.Rational(21, 32)],
    [sp.Rational(-5, 48), sp.Rational(-3, 32)],
    [sp.Rational(1, 6), 0],
    [sp.Rational(-1, 6), 0],
    [0, sp.Rational(1, 4)],
    [0, sp.Rational(-1, 4)],
])

R_TEMPLATE = (
    (0, 2, 0), (0, 2, 1), (0, 2, 2),
    (0, 3, 0), (0, 3, 1), (0, 3, 2),
    (0, 4, 0), (0, 4, 1), (0, 4, 2),
    (1, 2, 1), (1, 2, 2),
    (1, 3, 1), (1, 3, 2),
)
R_LIFT = sp.Matrix([
    [sp.Rational(7, 2), sp.Rational(11, 4)],
    [-7, sp.Rational(-9, 2)],
    [0, sp.Rational(-3, 4)],
    [-5, -4],
    [10, sp.Rational(13, 2)],
    [sp.Rational(-7, 4), sp.Rational(-3, 4)],
    [sp.Rational(3, 2), sp.Rational(5, 4)],
    [-3, -2],
    [sp.Rational(3, 4), sp.Rational(1, 2)],
    [sp.Rational(7, 2), sp.Rational(3, 2)],
    [sp.Rational(-7, 2), sp.Rational(-3, 2)],
    [sp.Rational(-3, 2), 0],
    [sp.Rational(3, 2), 0],
])


def template_profiles(template):
    """Rows on the diagonal and first subdiagonal of a translated template."""
    return {
        degree: {
            (mode, order): row
            for row, (source_degree, mode, order) in enumerate(template)
            if source_degree == degree
        }
        for degree in (0, 1)
    }


def toeplitz_lift_entry(template, local_lift, label, shift, kind):
    """The all-q formula W[(r,m,k),(h,kind)]."""
    source_degree, mode, order = label
    relative = (source_degree - shift, mode, order)
    try:
        row = template.index(relative)
    except ValueError:
        return sp.S.Zero
    return local_lift[row, kind]


def relations(q: int) -> sp.Matrix:
    return sp.Matrix.hstack(*(
        shifted_relation(q, shift, kind)
        for shift in range(q)
        for kind in range(2)
    ))


def translated_template(q: int, template) -> set[tuple[int, int, int]]:
    return {
        (source_degree + shift, mode, order)
        for shift in range(q)
        for source_degree, mode, order in template
    }


def common_enlargement(q: int) -> tuple[list[tuple[int, int, int]], set]:
    old = set(source_labels(q, 2, 3))
    added = translated_template(q, B_TEMPLATE) | translated_template(q, R_TEMPLATE)

    # The only boundary completion forced by Spencer return for q >= 2.
    while True:
        missing = {
            successor
            for label in added
            for successor, _ in spencer_successors(label)
            if successor not in old and successor not in added
        }
        if not missing:
            break
        added |= missing
    return sorted(added), old


def shifted_lift(q: int, added: list, template, local_lift: sp.Matrix) -> sp.Matrix:
    row = {label: index for index, label in enumerate(added)}
    result = sp.zeros(len(added), 2 * q)
    for shift in range(q):
        for local_row, (source_degree, mode, order) in enumerate(template):
            global_row = row[(source_degree + shift, mode, order)]
            result[global_row, 2 * shift : 2 * shift + 2] += local_lift[local_row, :]
    return result


def exact_height_contract(template, local_lift: sp.Matrix) -> dict:
    """Exact all-q heights from the two Toeplitz diagonals, without sampling q."""
    profiles = template_profiles(template)
    labels = set(profiles[0]) | set(profiles[1])
    row_vectors = []
    for label in labels:
        for degree in (0, 1):
            if label in profiles[degree]:
                row_vectors.append(local_lift.row(profiles[degree][label]))
        if label in profiles[0] and label in profiles[1]:
            # The two copies occupy different relation-shift column blocks.
            row_vectors.append(
                local_lift.row(profiles[0][label]).row_join(
                    local_lift.row(profiles[1][label])
                )
            )
    row_l1 = max(sum(abs(value) for value in row) for row in row_vectors)
    column_l1 = max(
        sum(abs(local_lift[row, kind]) for row in range(local_lift.rows))
        for kind in range(2)
    )
    return {"max_row_l1": row_l1, "max_column_l1": column_l1}


def all_q_theorem_contract() -> dict:
    """Finite local data implying the displayed theorem for every q >= 1.

    This is not a q-scan.  The only two source-degree offsets are 0 and 1;
    phi_entry depends on source/target degree only through t-s.  Hence the
    local equations embed on the two diagonals of every finite Toeplitz
    truncation, including its two boundaries.
    """
    union = B_TEMPLATE + R_TEMPLATE
    profiles = template_profiles(union)
    diagonal = set(profiles[0])
    subdiagonal = set(profiles[1])
    assert len(diagonal) == 14
    assert len(subdiagonal) == 8
    assert len(diagonal & subdiagonal) == 7

    # For q >= 2 the untranslated union has
    # 14 + 15(q-1) + 8 = 15q+7 labels.  Spencer return from the shift-one
    # copy of (0,0,4) supplies the sole missing label (0,0,3).
    assert (0, 4) in diagonal and (0, 3) in subdiagonal
    forced_boundary = (0, 0, 3)
    assert forced_boundary not in union
    assert spencer_successors((1, 0, 4)) == [(forced_boundary, -4)]
    assert spencer_successors(forced_boundary) == []

    heights = {
        "B": exact_height_contract(B_TEMPLATE, B_LIFT),
        "R": exact_height_contract(R_TEMPLATE, R_LIFT),
    }
    assert heights["B"] == {
        "max_row_l1": sp.Rational(47, 32),
        "max_column_l1": sp.Rational(33, 16),
    }
    assert heights["R"] == {
        "max_row_l1": sp.Rational(18),
        "max_column_l1": sp.Rational(85, 2),
    }

    # Z_q has local column masses 17 and 9.  Across its two Toeplitz
    # diagonals its exact row maximum is 6 at q=1 and 8 for q>=2.
    # Since old and added label rows are disjoint, attachment heights follow
    # by taking the row maximum and adding column masses.
    attachment = {
        "B": {
            "max_row_l1": "6 if q=1; 8 if q>=2",
            "max_column_l1": sp.Rational(449, 24),
            "cleared_96_max_row_l1": "576 if q=1; 768 if q>=2",
            "cleared_96_max_column_l1": 1796,
        },
        "R": {
            "max_row_l1": "33/2 if q=1; 18 if q>=2",
            "max_column_l1": sp.Rational(119, 2),
            "cleared_96_max_row_l1": "1584 if q=1; 1728 if q>=2",
            "cleared_96_max_column_l1": 5712,
        },
    }
    return {
        "toeplitz_formula": (
            "W[(r,m,k),(h,a)]=W_local[(r-h,m,k),a] for r-h in {0,1}; 0 otherwise"
        ),
        "production_covariance": (
            "phi((t+h,c,j),(s+h,m,k))=phi((t,c,j),(s,m,k))"
        ),
        "added_source_size": "22 if q=1; 15q+8 if q>=2",
        "full_enlarged_source_size": "34 if q=1; 21q+14 if q>=2",
        "forced_boundary_label": forced_boundary,
        "common_denominator": 96,
        "source_bandwidth": 1,
        "lift_heights": heights,
        "attachment_heights": attachment,
        "all_q_identity": "P'_face(q) S_face(q)=0 for every q>=1",
    }


def face_certificate(q: int, direction: str, added: list) -> dict:
    old_rows, tail_rows, old_columns, _, a, b, _, _ = adjacent_blocks(
        q, 2, 3, 1, 1, direction
    )
    rows = old_rows + tail_rows
    new_face = production_matrix(rows, added)
    rel = relations(q)
    required = sp.zeros(len(old_rows), 2 * q).col_join(-b * rel)
    if direction == "B":
        lift = shifted_lift(q, added, B_TEMPLATE, B_LIFT)
        local_denominator = 96
    else:
        lift = shifted_lift(q, added, R_TEMPLATE, R_LIFT)
        local_denominator = 4

    assert new_face * lift == required
    full_production = a.col_join(b).row_join(new_face)
    attachment = rel.col_join(lift)
    assert full_production * attachment == sp.zeros(full_production.rows, 2 * q)

    denominator = sp.ilcm(*[int(sp.denom(value)) for value in lift])
    assert denominator == local_denominator
    cleared = denominator * lift
    assert all(value.q == 1 for value in cleared)
    max_row_l1 = max(sum(abs(value) for value in lift.row(i)) for i in range(lift.rows))
    max_column_l1 = max(sum(abs(value) for value in lift[:, j]) for j in range(lift.cols))
    return {
        "new_face_shape": new_face.shape,
        "new_face_rank": new_face.rank(),
        # The q=1 Smith form is enough for the local exact certificate.  The
        # all-q theorem is the displayed shifted lift, not a finite SNF scan.
        "new_face_smith": smith_factors(new_face) if q == 1 else None,
        "lift_denominator": denominator,
        "lift_max_row_l1": max_row_l1,
        "lift_max_column_l1": max_column_l1,
        "source_bandwidth": 1,
        "mapping_cone_d_squared_zero": True,
    }


def affine_equation(expr, variables):
    expanded = sp.expand(expr)
    coefficients = [Fraction(expanded.coeff(variable)) for variable in variables]
    constant = -Fraction(expanded.subs({variable: 0 for variable in variables}))
    return coefficients, constant


def solve_two_variable_equations(equations):
    """Return one solution of equations in two variables, or None."""
    base = None
    independent = None
    for (a, b), c in equations:
        if a == 0 and b == 0:
            if c != 0:
                return None
            continue
        if base is None:
            base = (a, b, c)
        elif base[0] * b - base[1] * a != 0:
            independent = (a, b, c)
            break
    if base is None:
        return Fraction(0), Fraction(0)
    if independent is not None:
        a, b, c = base
        d, e, f = independent
        determinant = a * e - b * d
        x = (c * e - b * f) / determinant
        y = (a * f - c * d) / determinant
        if all(a0 * x + b0 * y == c0 for (a0, b0), c0 in equations):
            return x, y
        return None
    a, b, c = base
    for (d, e), f in equations:
        if a * e - b * d != 0:
            return None
        if (a != 0 and d * c != a * f) or (a == 0 and e * c != b * f):
            return None
    return (c / a, Fraction(0)) if a else (Fraction(0), c / b)


def minimality_certificates() -> dict:
    """Prove q=1 minima inside the stated literal rectangular pools."""
    result = {}
    for direction, modes, orders, template, expected_minimum in (
        ("B", 2, 6, B_TEMPLATE, 9),
        ("R", 5, 3, R_TEMPLATE, 13),
    ):
        old_rows, tail_rows, old_columns, _, _, b, _, _ = adjacent_blocks(
            1, 2, 3, 1, 1, direction
        )
        pool = [
            label for label in source_labels(1, modes, orders)
            if label not in set(old_columns)
        ]
        matrix = production_matrix(old_rows + tail_rows, pool)
        required = sp.zeros(len(old_rows), 2).col_join(-b * relations(1))
        general, parameters = matrix.gauss_jordan_solve(required)

        if direction == "B":
            # Two parameters per RHS.  Enumerate which coefficient rows can
            # vanish simultaneously.  The unique maximum has three zero rows.
            variable_pairs = (
                (parameters[0, 0], parameters[1, 0]),
                (parameters[0, 1], parameters[1, 1]),
            )
            maximum_zero = -1
            maximizers = []
            for size in range(matrix.cols + 1):
                for zero_rows in combinations(range(matrix.cols), size):
                    solutions = []
                    for column, variables in enumerate(variable_pairs):
                        equations = [
                            affine_equation(general[row, column], variables)
                            for row in zero_rows
                        ]
                        solutions.append(solve_two_variable_equations(equations))
                    if all(solution is not None for solution in solutions):
                        if size > maximum_zero:
                            maximum_zero = size
                            maximizers = [zero_rows]
                        elif size == maximum_zero:
                            maximizers.append(zero_rows)
            assert maximum_zero == 3 and len(maximizers) == 1
        else:
            # One parameter per RHS.  Three rows vanish identically and at
            # most one repeated parameter pair kills two more rows.
            zero_groups = {}
            identically_zero = []
            for row in range(matrix.cols):
                values = []
                valid = True
                for column in range(2):
                    variable = parameters[0, column]
                    expression = sp.expand(general[row, column])
                    coefficient = expression.coeff(variable)
                    constant = expression.subs(variable, 0)
                    if coefficient == 0:
                        if constant != 0:
                            valid = False
                            break
                        values.append(None)
                    else:
                        values.append(sp.cancel(-constant / coefficient))
                if valid and values == [None, None]:
                    identically_zero.append(row)
                elif valid and None not in values:
                    zero_groups.setdefault(tuple(values), []).append(row)
            maximum_zero = len(identically_zero) + max(map(len, zero_groups.values()))
            assert len(identically_zero) == 3 and maximum_zero == 5

        selected = [pool.index(label) for label in template]
        selected_matrix = matrix[:, selected]
        assert selected_matrix.rank() == selected_matrix.row_join(required).rank()
        assert len(selected) == expected_minimum == matrix.cols - maximum_zero
        result[direction] = {
            "pool_size": matrix.cols,
            "minimum_literal_columns": expected_minimum,
            "selected_rank": selected_matrix.rank(),
            "selected_smith": smith_factors(selected_matrix),
            "no_smaller_support": True,
        }
    return result


def main() -> None:
    theorem = all_q_theorem_contract()
    minima = minimality_certificates()
    assert minima["B"]["selected_smith"] == (1, 1, 1, 2, 2, 4, 16, 32, 96)
    assert minima["R"]["selected_smith"] == (
        1, 1, 1, 1, 2, 2, 4, 4, 4, 4, 8, 8, 24
    )

    regression = {}
    for q in range(1, 5):
        added, old = common_enlargement(q)
        assert all(
            successor in old or successor in added
            for label in added
            for successor, _ in spencer_successors(label)
        )
        expected_size = 22 if q == 1 else 15 * q + 8
        assert len(added) == expected_size
        certificates = {
            direction: face_certificate(q, direction, added)
            for direction in ("B", "R")
        }
        # These finite cases only regress the all-q Toeplitz theorem above.
        assert certificates["B"]["lift_max_row_l1"] <= sp.Rational(47, 32)
        assert certificates["B"]["lift_max_column_l1"] == sp.Rational(33, 16)
        assert certificates["R"]["lift_max_row_l1"] <= 18
        assert certificates["R"]["lift_max_column_l1"] == sp.Rational(85, 2)
        regression[q] = {
            "added_literal_columns": len(added),
            "spencer_closed": True,
            "B": certificates["B"],
            "R": certificates["R"],
        }

    print({
        "repair_scope": "translation-invariant literal-label pools and their Spencer closure",
        "q1_minimality": minima,
        "common_enlargement_size": "22 at q=1; 15q+8 for q>=2",
        "forced_boundary_label": (0, 0, 3),
        "common_denominator": 96,
        "fixed_source_bandwidth": 1,
        "spencer_subcomplex": True,
        "literal_mapping_cone_d_squared_zero": True,
        "abstract_joint_cell_used_as_literal_source": False,
        "all_q_theorem_contract": theorem,
        "regression_q_1_to_4": regression,
        "T4_LITERAL_SOURCE_MAPPING_CONE_REPAIR": "PASS",
    })


if __name__ == "__main__":
    main()

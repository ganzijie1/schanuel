"""Exact embedding of the principal conormal cell into a Roy production window.

This checker keeps four independent production labels:

    s     multiplier degree,
    m     orbit mode,
    k     Euler/Roy jet order,
    (j,r) colour and ordinary-jet target labels.

The production block is the coefficient-Toeplitz matrix Phi_q from the
relation-free T2--T4 Spencer bridge.  It is tensored with the genuine
non-tangent principal conormal cell for p=(A-Y) and
delta=d/dY+A*d/dA.  The test also emits the actual Spencer return matrix
(s,m,k)->(s-1,m,k-1), of coefficient -k*s, for adjacent multiplier windows.
"""

from __future__ import annotations

from math import comb

import sympy as sp


Y, AVAR = sp.symbols("Y A")
F = AVAR - Y


def falling(value: int, degree: int) -> int:
    result = 1
    for offset in range(degree):
        result *= value - offset
    return result


def delta(poly: sp.Expr, order: int = 1) -> sp.Expr:
    result = sp.expand(poly)
    for _ in range(order):
        result = sp.expand(sp.diff(result, Y) + AVAR * sp.diff(result, AVAR))
    return result


def conormal_parts(s: int, k: int) -> tuple[sp.Expr, sp.Expr, sp.Expr]:
    """shifted, static and returned parts of delta^k(Y^s(A-Y))."""
    multiplier = Y**s
    shifted = delta(multiplier * F, k)
    static = sp.expand(F * delta(multiplier, k))
    returned = sp.expand(
        sum(
            comb(k, h) * delta(multiplier, h) * delta(F, k - h)
            for h in range(k)
        )
    )
    assert sp.expand(shifted - static - returned) == 0
    return shifted, static, returned


def source_labels(q: int, modes: int, orders: int) -> list[tuple[int, int, int]]:
    return [
        (s, mode, order)
        for s in range(q + 1)
        for mode in range(modes)
        for order in range(orders)
    ]


def target_labels(q_max: int, ordinary_order: int, colours: int):
    return [
        (t, colour, jet)
        for t in range(q_max + ordinary_order + 1)
        for colour in range(colours + 1)
        for jet in range(ordinary_order + 1)
    ]


def phi_entry(
    row: tuple[int, int, int], column: tuple[int, int, int]
) -> int:
    """The exact Phi_q entry, with global labels and no window dependence."""
    t, colour, ordinary_jet = row
    s, mode, euler_order = column
    u = t - s
    if not (0 <= u <= ordinary_jet):
        return 0
    if ordinary_jet - u > euler_order:
        return 0
    return int(
        2 ** (mode * colour)
        * comb(ordinary_jet, u)
        * mode**u
        * falling(euler_order, ordinary_jet - u)
        * colour ** (euler_order - ordinary_jet + u)
    )


def production_matrix(rows, columns) -> sp.Matrix:
    return sp.Matrix([[phi_entry(row, column) for column in columns] for row in rows])


def polynomial_basis(relation_label: tuple[int, int]):
    support: set[tuple[int, int]] = set()
    for polynomial in conormal_parts(*relation_label):
        support.update(sp.Poly(polynomial, Y, AVAR).monoms())
    return sorted(support, key=lambda exponent: (sum(exponent), exponent[1], exponent[0]))


def polynomial_vector(poly: sp.Expr, basis) -> sp.Matrix:
    terms = dict(sp.Poly(poly, Y, AVAR).terms())
    return sp.Matrix([terms.get(monomial, 0) for monomial in basis])


def decorated_conormal_matrix(rows, columns, basis, relation_label):
    """Phi production columns tensored with the three-role conormal cell."""
    phi = production_matrix(rows, columns)
    matrix_columns = []
    labels = []
    relation_multiplier, relation_order = relation_label
    shifted, static, returned = conormal_parts(relation_multiplier, relation_order)
    for index, (s, mode, order) in enumerate(columns):
        production_column = phi[:, index]
        for role, polynomial in (
            ("shifted", shifted),
            ("static", -static),
            ("returned", -returned),
        ):
            matrix_columns.append(sp.kronecker_product(production_column, polynomial_vector(polynomial, basis)))
            labels.append((role, s, mode, order, relation_multiplier, relation_order))
    matrix = sp.Matrix.hstack(*matrix_columns)
    cone = sp.zeros(3 * len(columns), len(columns))
    for index in range(len(columns)):
        cone[3 * index : 3 * index + 3, index] = sp.ones(3, 1)
    assert matrix * cone == sp.zeros(matrix.rows, cone.cols)
    return matrix, cone, labels


def spencer_successors(label: tuple[int, int, int]):
    s, mode, order = label
    if s > 0 and order > 0:
        return [((s - 1, mode, order - 1), -s * order)]
    return []


def forward_closure(seed, ambient):
    closure = set(seed)
    frontier = list(seed)
    while frontier:
        current = frontier.pop()
        for target, _ in spencer_successors(current):
            if target in ambient and target not in closure:
                closure.add(target)
                frontier.append(target)
    return closure


def returned_face_matrix(added, common):
    added = sorted(added)
    common = sorted(common)
    row_index = {label: index for index, label in enumerate(common)}
    result = sp.zeros(len(common), len(added))
    for column, label in enumerate(added):
        for target, coefficient in spencer_successors(label):
            if target in row_index:
                result[row_index[target], column] = coefficient
    return result, common, added


def column_one_norm(matrix: sp.Matrix, column: int) -> int:
    return int(sum(abs(value) for value in matrix[:, column]))


def main() -> None:
    # Minimal nontrivial production packet.  Both mode and colour labels are
    # genuinely active, and ordinary jets create a nonzero Toeplitz shift.
    q_left, q_right = 1, 2
    modes, orders = 2, 3
    ordinary_order, colours = 1, 1
    rows = target_labels(q_right, ordinary_order, colours)
    left_columns = source_labels(q_left, modes, orders)
    right_columns = source_labels(q_right, modes, orders)

    phi_left = production_matrix(rows, left_columns)
    phi_right = production_matrix(rows, right_columns)
    right_index = {label: index for index, label in enumerate(right_columns)}
    for left_index, label in enumerate(left_columns):
        assert phi_left[:, left_index] == phi_right[:, right_index[label]]

    # A displayed production column has simultaneous multiplier, mode, Euler
    # jet, colour and ordinary-jet content.
    representative_label = (1, 1, 2)
    representative = phi_right[:, right_index[representative_label]]
    representative_sparse = {
        rows[row]: int(value)
        for row, value in enumerate(representative)
        if value != 0
    }
    assert representative_sparse == {
        (1, 1, 0): 2,
        (1, 1, 1): 4,
        (2, 1, 1): 2,
    }

    # Relation multiplier/order are independent from Rees multiplier degree
    # and production Euler order.  All three roles are nonzero for (2,2).
    relation_label = (2, 2)
    basis = polynomial_basis(relation_label)
    conormal_left, cone_left, labels_left = decorated_conormal_matrix(
        rows, left_columns, basis, relation_label
    )
    conormal_right, cone_right, labels_right = decorated_conormal_matrix(
        rows, right_columns, basis, relation_label
    )
    conormal_right_index = {label: index for index, label in enumerate(labels_right)}
    for index, label in enumerate(labels_left):
        assert conormal_left[:, index] == conormal_right[:, conormal_right_index[label]]

    # The newly added top multiplier layer is not forward closed: genuine
    # Spencer arrows return from s=2 to the old s=1 window.
    left_set, right_set = set(left_columns), set(right_columns)
    added = right_set - left_set
    returned, returned_rows, returned_columns = returned_face_matrix(added, left_set)
    assert returned != sp.zeros(returned.rows, returned.cols)
    assert sorted(value for value in returned if value) == [-4, -4, -2, -2]
    assert max(abs(value) for value in returned) == (q_right) * (orders - 1)
    returned_labelled_entries = [
        {
            "source": returned_columns[column],
            "target": returned_rows[row],
            "coefficient": int(returned[row, column]),
        }
        for row in range(returned.rows)
        for column in range(returned.cols)
        if returned[row, column] != 0
    ]
    assert returned_labelled_entries == [
        {"source": (2, 0, 1), "target": (1, 0, 0), "coefficient": -2},
        {"source": (2, 0, 2), "target": (1, 0, 1), "coefficient": -4},
        {"source": (2, 1, 1), "target": (1, 1, 0), "coefficient": -2},
        {"source": (2, 1, 2), "target": (1, 1, 1), "coefficient": -4},
    ]

    closure = forward_closure(added, right_set)
    assert added < closure
    for label in closure:
        for target, _ in spencer_successors(label):
            if target in right_set:
                assert target in closure
    surviving_common = left_set - closure
    assert len(closure) == 12
    assert len(surviving_common) == 6

    # The returned conormal column is an actual Phi production column
    # tensored with -(AY^2+4AY-4Y), hence has l1 norm 8*9=72.
    returned_label = ("returned",) + representative_label + relation_label
    returned_column = conormal_right_index[returned_label]
    returned_norm = column_one_norm(conormal_right, returned_column)
    assert conormal_parts(*relation_label)[1] == 2 * AVAR - 2 * Y
    assert conormal_parts(*relation_label)[2] == AVAR * Y**2 + 4 * AVAR * Y - 4 * Y
    assert returned_norm == 72

    # The full finite packet verifies the conservative product-height bound
    # ||Phi_col tensor c||_1=||Phi_col||_1 ||c||_1 exactly.
    maximum_returned_norm = 0
    for column, (s, mode, order) in enumerate(right_columns):
        defect_norm = sum(abs(value) for value in polynomial_vector(conormal_parts(*relation_label)[2], basis))
        phi_norm = column_one_norm(phi_right, column)
        decorated_norm = column_one_norm(
            conormal_right,
            conormal_right_index[("returned", s, mode, order) + relation_label],
        )
        assert decorated_norm == phi_norm * int(defect_norm)
        maximum_returned_norm = max(maximum_returned_norm, decorated_norm)

    print(
        {
            "production_parameters": {
                "q_left": q_left,
                "q_right": q_right,
                "modes": modes,
                "euler_orders": orders,
                "ordinary_order": ordinary_order,
                "colours": colours,
            },
            "production_shapes": {
                "left": phi_left.shape,
                "right": phi_right.shape,
                "common_columns": len(left_columns),
            },
            "representative_label": representative_label,
            "representative_sparse_column": representative_sparse,
            "conormal_basis": basis,
            "independent_relation_label": relation_label,
            "decorated_shapes": {
                "left": conormal_left.shape,
                "right": conormal_right.shape,
            },
            "common_bulk_literal_identity": True,
            "new_layer_forward_closed": False,
            "returned_face_shape": returned.shape,
            "returned_face_nonzero_entries": [int(value) for value in returned if value],
            "returned_face_labelled_entries": returned_labelled_entries,
            "returned_face_max_coefficient": max(abs(value) for value in returned),
            "forward_closure_cells": len(closure),
            "surviving_common_cells": len(surviving_common),
            "representative_conormal_returned_norm": returned_norm,
            "maximum_conormal_returned_norm": maximum_returned_norm,
            "toy_box_renamed_production": False,
            "actual_phi_mode_colour_labels_used": True,
            "full_arbitrary_prime_gate_closed": False,
        }
    )


if __name__ == "__main__":
    main()

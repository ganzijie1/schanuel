"""Exact non-tangent conormal cone for adjacent Roy-labelled windows.

The prototype uses the genuine one-axis Roy derivation

    delta = d/dY + A d/dA

and the prime p=(A-Y).  The prime is deliberately non-tangent.  All
identities are checked in the ambient polynomial module before quotienting.
The checker distinguishes this finite prototype from an arbitrary-prime or
all-parameter statement.
"""

from __future__ import annotations

from math import comb

import sympy as sp


Y, A, Z = sp.symbols("Y A Z")
F = A - Y


def delta(poly: sp.Expr, order: int = 1) -> sp.Expr:
    value = sp.expand(poly)
    for _ in range(order):
        value = sp.expand(sp.diff(value, Y) + A * sp.diff(value, A))
    return value


def labelled_parts(multiplier: int, jet: int) -> tuple[sp.Expr, sp.Expr, sp.Expr]:
    """Return shifted relation, static relation part, and conormal defect."""
    h = Y**multiplier
    shifted = delta(h * F, jet)
    static = sp.expand(F * delta(h, jet))
    defect = sp.expand(
        sum(
            comb(jet, r) * delta(h, r) * delta(F, jet - r)
            for r in range(jet)
        )
    )
    assert sp.expand(shifted - static - defect) == 0
    return shifted, static, defect


def monomial_basis(polynomials: list[sp.Expr]) -> list[tuple[int, int]]:
    support: set[tuple[int, int]] = set()
    for poly in polynomials:
        support.update(sp.Poly(poly, Y, A).monoms())
    return sorted(support, key=lambda exponent: (sum(exponent), exponent[1], exponent[0]))


def coefficient_vector(poly: sp.Expr, basis: list[tuple[int, int]]) -> sp.Matrix:
    data = dict(sp.Poly(poly, Y, A).terms())
    return sp.Matrix([data.get(monomial, 0) for monomial in basis])


def box_labels(m_range: range, k_range: range) -> list[tuple[int, int]]:
    return [(m, k) for m in m_range for k in k_range]


def cone_matrices(
    labels: list[tuple[int, int]], basis: list[tuple[int, int]]
) -> tuple[sp.Matrix, sp.Matrix, list[tuple[str, int, int]]]:
    """C2 -> C1 -> P, one three-column conormal cone cell per label."""
    columns: list[sp.Matrix] = []
    column_labels: list[tuple[str, int, int]] = []
    for m, k in labels:
        shifted, static, defect = labelled_parts(m, k)
        for role, poly in (
            ("shifted", shifted),
            ("static", -static),
            ("returned", -defect),
        ):
            columns.append(coefficient_vector(poly, basis))
            column_labels.append((role, m, k))
    d1 = sp.Matrix.hstack(*columns)
    d2 = sp.zeros(3 * len(labels), len(labels))
    for index in range(len(labels)):
        d2[3 * index : 3 * index + 3, index] = sp.ones(3, 1)
    assert d1 * d2 == sp.zeros(d1.rows, d2.cols)
    return d1, d2, column_labels


def quotient_normal_form(poly: sp.Expr) -> sp.Expr:
    """Normal form modulo A-Y, represented in Q[Y]."""
    return sp.expand(poly.subs(A, Y))


def evaluation(poly: sp.Expr) -> sp.Expr:
    """Universal evaluation on the relation locus Y=A=Z."""
    return sp.expand(poly.subs({Y: Z, A: Z}))


def check_adjacent_pair(
    left: list[tuple[int, int]],
    right: list[tuple[int, int]],
    basis: list[tuple[int, int]],
) -> dict[str, int]:
    """Verify literal signed cancellation of every common labelled column."""
    d_left, c_left, labels_left = cone_matrices(left, basis)
    d_right, c_right, labels_right = cone_matrices(right, basis)
    common_cells = sorted(set(left) & set(right))

    left_index = {label: index for index, label in enumerate(labels_left)}
    right_index = {label: index for index, label in enumerate(labels_right)}
    common_column_labels = [
        (role, m, k)
        for m, k in common_cells
        for role in ("shifted", "static", "returned")
    ]

    # The glued endpoint has differential [d_left | -d_right].  The diagonal
    # inclusion of every common labelled column must be killed literally.
    glued_d1 = d_left.row_join(-d_right)
    diagonal_c1 = sp.zeros(d_left.cols + d_right.cols, len(common_column_labels))
    for column, label in enumerate(common_column_labels):
        diagonal_c1[left_index[label], column] = 1
        diagonal_c1[d_left.cols + right_index[label], column] = 1
        assert d_left[:, left_index[label]] == d_right[:, right_index[label]]
    assert glued_d1 * diagonal_c1 == sp.zeros(d_left.rows, diagonal_c1.cols)

    # The cone syzygy cells carry the same (m,k) labels too.  Their three
    # incident role-labelled columns agree term by term on the common bulk.
    left_cell = {label: index for index, label in enumerate(left)}
    right_cell = {label: index for index, label in enumerate(right)}
    diagonal_c2 = sp.zeros(c_left.cols + c_right.cols, len(common_cells))
    block_glue = sp.diag(c_left, c_right)
    common_incidence = sp.zeros(len(common_column_labels), len(common_cells))
    for column, label in enumerate(common_cells):
        diagonal_c2[left_cell[label], column] = 1
        diagonal_c2[c_left.cols + right_cell[label], column] = 1
        left_boundary = c_left[:, left_cell[label]]
        right_boundary = c_right[:, right_cell[label]]
        for role_offset in range(3):
            assert left_boundary[3 * left_cell[label] + role_offset] == 1
            assert right_boundary[3 * right_cell[label] + role_offset] == 1
            common_incidence[3 * column + role_offset, column] = 1
    assert block_glue * diagonal_c2 == diagonal_c1 * common_incidence

    return {
        "left_cells": len(left),
        "right_cells": len(right),
        "common_cells": len(common_cells),
        "common_columns_cancelled": len(common_column_labels),
    }


def main() -> None:
    # Two independently adjacent pairs: translate the multiplier interval,
    # then translate the jet interval.  Their intersections are the literal
    # common bulks, not merely isomorphic quotient modules.
    base = box_labels(range(0, 3), range(0, 3))
    multiplier_adjacent = box_labels(range(1, 4), range(0, 3))
    jet_adjacent = box_labels(range(0, 3), range(1, 4))

    all_labels = sorted(set(base) | set(multiplier_adjacent) | set(jet_adjacent))
    all_polys: list[sp.Expr] = []
    for label in all_labels:
        shifted, static, defect = labelled_parts(*label)
        all_polys.extend((shifted, static, defect))
    basis = monomial_basis(all_polys)

    # Ambient Roy shift is exact before quotient: delta r_(m,k)=r_(m,k+1).
    for m in range(4):
        for k in range(3):
            current = delta(Y**m * F, k)
            following = delta(Y**m * F, k + 1)
            assert sp.expand(delta(current) - following) == 0

    # The first returned face is precisely the conormal map.  It is nonzero.
    first_defects = []
    for m in range(4):
        shifted, static, defect = labelled_parts(m, 1)
        expected = sp.expand(Y**m * (A - 1))
        assert defect == expected
        assert quotient_normal_form(static) == 0
        assert quotient_normal_form(shifted) == quotient_normal_form(defect)
        first_defects.append(quotient_normal_form(defect))
    assert first_defects[0] == Y - 1
    assert first_defects[0] != 0

    # At the relation point, shifted relation jets need not vanish.  Their
    # values are exactly those of the returned conormal faces, with the
    # static relation term evaluating to zero.
    for m, k in all_labels:
        shifted, static, defect = labelled_parts(m, k)
        assert evaluation(static) == 0
        assert evaluation(shifted) == evaluation(defect)

    multiplier_result = check_adjacent_pair(base, multiplier_adjacent, basis)
    jet_result = check_adjacent_pair(base, jet_adjacent, basis)

    # Displayable representative blocks.  The first one is kappa([f])=A-1;
    # the second tests a nonconstant multiplier and a second jet.
    representative = {}
    for label in ((0, 1), (2, 2)):
        shifted, static, defect = labelled_parts(*label)
        block = sp.Matrix.hstack(
            coefficient_vector(shifted, basis),
            coefficient_vector(-static, basis),
            coefficient_vector(-defect, basis),
        )
        assert block * sp.ones(3, 1) == sp.zeros(len(basis), 1)
        representative[str(label)] = {
            "shifted": str(shifted),
            "static": str(static),
            "defect": str(defect),
            "evaluation": evaluation(shifted),
        }

    print(
        {
            "prime": "(A-Y)",
            "roy_derivation": "d/dY + A d/dA",
            "prime_tangent": False,
            "ambient_labelled_shift_exact": True,
            "basis": basis,
            "conormal_first_face": "h*(A-1) mod (A-Y)",
            "conormal_nonzero": True,
            "cone_identity": "shifted-static-returned=0",
            "toy_multiplier_adjacent": multiplier_result,
            "toy_jet_adjacent": jet_result,
            "actual_production_adjacent_windows_verified": False,
            "principal_leibniz_formula_scope": "formal for principal f; checker finite",
            "multigenerator_syzygy_coherence_verified": False,
            "evaluation_compatible": True,
            "representative_blocks": representative,
            "finite_prototype_only": True,
            "arbitrary_prime_claimed": False,
            "gate_g_closed": False,
        }
    )


if __name__ == "__main__":
    main()

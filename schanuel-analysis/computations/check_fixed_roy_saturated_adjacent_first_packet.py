"""Low-memory exact checks for the first fixed-Roy adjacent endpoint packet."""

from __future__ import annotations

import itertools
import math
from pathlib import Path

import sympy as sp

from common_roy_certificate_prototype import relation_free_system
from check_afrec_hidden_lowering_leading_matrix import packet_rows


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "FIXED-ROY-SATURATED-ADJACENT-FIRST-PACKET.md"


def determinantal_content(matrix: sp.Matrix, size: int) -> int:
    values = [
        int(matrix[:, columns].det())
        for columns in itertools.combinations(range(matrix.cols), size)
    ]
    return math.gcd(*values)


def fixed_endpoint():
    phi_free, ambient_basis, constant_row = relation_free_system()
    assert ambient_basis[constant_row] == (0, 0)
    quotient_basis = [monomial for monomial in ambient_basis if monomial[1] == 0]

    rho_columns = []
    for monomial in ambient_basis:
        column = sp.zeros(len(quotient_basis), 1)
        if monomial[1] == 0:
            column[quotient_basis.index(monomial)] = 1
        rho_columns.append(column)
    rho = sp.Matrix.hstack(*rho_columns)
    matrix = rho * phi_free
    assert quotient_basis == [(0, 0), (1, 0), (2, 0)]
    assert matrix == sp.Matrix([
        [7, 0, 5, 0, 13, 0, 8, 0],
        [0, 0, 0, 0, -4, 0, 12, 0],
        [0, 0, 0, 0, 9, 0, 6, 0],
    ])
    return matrix, ambient_basis, quotient_basis, rho


def check_saturated_quotient(ambient_basis, quotient_basis, rho):
    relation_basis = [
        (u_degree, v_degree - 1)
        for u_degree, v_degree in ambient_basis
        if v_degree > 0
    ]

    def coordinate(monomial, basis):
        vector = sp.zeros(len(basis), 1)
        vector[basis.index(monomial)] = 1
        return vector

    section = sp.Matrix.hstack(*[
        coordinate(monomial, ambient_basis) for monomial in quotient_basis
    ])
    relation = sp.Matrix.hstack(*[
        coordinate((u, v + 1), ambient_basis) for u, v in relation_basis
    ])
    assert rho * relation == sp.zeros(rho.rows, relation.cols)
    assert rho * section == sp.eye(len(quotient_basis))
    assert abs(int(section.row_join(relation).det())) == 1


def check_adjacent_and_ski(matrix):
    boundary = matrix[1:, :]
    assert boundary.rank() == 2
    assert matrix.rank() == 3
    assert determinantal_content(boundary, 2) == 132
    assert determinantal_content(matrix, 3) == 132

    returned = sp.Matrix([-2, 0, 3, 0, 0, 0, 0, 0])
    assert boundary * returned == sp.zeros(2, 1)
    assert (matrix[0, :] * returned)[0] == 1
    assert math.gcd(*[abs(int(value)) for value in returned]) == 1

    v = sp.Matrix([-1, 0, 1, 0, 0, 0, 0, 0])
    complement = [v + 2 * returned]
    for index in (1, 3, 4, 5, 6, 7):
        basis_vector = sp.eye(8)[:, index]
        complement.append(basis_vector - int(matrix[0, index]) * returned)
    change = sp.Matrix.hstack(returned, *complement)
    assert int(change.det()) == -1

    transformed = matrix * change
    expected = sp.Matrix([
        [1, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, -4, 0, 12, 0],
        [0, 0, 0, 0, 9, 0, 6, 0],
    ])
    assert transformed == expected
    assert boundary * change == expected[1:, :]
    return change, expected


def check_exterior_map(change, transformed):
    # J(f_i wedge f_j)=e_* wedge f_i wedge f_j.  The determinant identity
    # is checked on every based pair; triples wholly in S_0 vanish.
    boundary_zero = transformed[1:, 1:]
    for i, j in itertools.combinations(range(7), 2):
        augmented_minor = transformed[:, [0, i + 1, j + 1]].det()
        boundary_minor = boundary_zero[:, [i, j]].det()
        assert augmented_minor == boundary_minor

    for triple in itertools.combinations(range(1, 8), 3):
        assert transformed[:, list(triple)].det() == 0

    assert math.comb(7, 2) == 21  # nonzero-capable charts after SKI splitting
    assert math.comb(8, 3) == 56
    assert change.det() in (-1, 1)


def check_unrelated_packet_is_not_endpoint():
    monomials, rows, _labels, _polynomials = packet_rows()
    active = [
        column for column in range(len(monomials))
        if any(row[column] for row in rows)
    ]
    packet = sp.Matrix([
        [rows[source][target] for source in range(len(rows))]
        for target in active
    ])
    assert packet.shape == (22, 53)
    assert packet.rank() == 18
    for coordinate in range(packet.rows):
        projected = packet.copy()
        projected.row_del(coordinate)
        assert projected.rank() == 18


def check_report_scope():
    text = REPORT.read_text(encoding="utf-8")
    anchors = [
        "M_*=[c_*;B_*]:Z^8 -> Z*1 direct_sum Z<U,U^2>",
        "cont_2(B_*)=132,        cont_3(M_*)=132",
        "J(w)=e_* wedge w",
        "PRODUCTION FIXED-p_N ENDPOINT FAMILY               OPEN",
        "FINITE-CUTOFF FREA                                 OPEN",
        "SCHANUEL                                           NOT CLAIMED",
    ]
    for anchor in anchors:
        assert anchor in text, anchor


def main():
    matrix, ambient_basis, quotient_basis, rho = fixed_endpoint()
    check_saturated_quotient(ambient_basis, quotient_basis, rho)
    change, transformed = check_adjacent_and_ski(matrix)
    check_exterior_map(change, transformed)
    check_unrelated_packet_is_not_endpoint()
    check_report_scope()
    print("PASS: fixed-Roy saturated adjacent first packet")


if __name__ == "__main__":
    main()

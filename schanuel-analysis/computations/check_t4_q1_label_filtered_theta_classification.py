#!/usr/bin/env python3
"""Low-memory classification of label/filtration preserving Theta on C^Gamma(1)."""

from __future__ import annotations

from math import gcd
from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

from check_t4_label_local_gamma_primitive_cone import data


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-Q1-LABEL-FILTERED-THETA-CLASSIFICATION.md"
PACKET = (1, 2, -3, 0, -2, 2)


def theta_system():
    _phi, _gamma, boundary, targets, sources, epicks = data(1)
    variables: list[sp.Symbol] = []
    theta1 = sp.zeros(boundary.cols)
    theta0 = sp.zeros(boundary.rows)

    source_diagonal = []
    for index in range(boundary.cols):
        variable = sp.symbols(f"sd{index}")
        variables.append(variable)
        source_diagonal.append(variable)
        theta1[index, index] = variable

    target_diagonal = []
    for index in range(boundary.rows):
        variable = sp.symbols(f"td{index}")
        variables.append(variable)
        target_diagonal.append(variable)
        theta0[index, index] = variable

    source_lowering = {}
    for index, (degree, mode, order) in enumerate(sources):
        if degree == 1:
            destination = sources.index((0, mode, order))
            variable = sp.symbols(f"sl{mode}{order}")
            variables.append(variable)
            source_lowering[(mode, order)] = variable
            theta1[destination, index] = variable

    target_lowering = {}
    for index, (degree, colour, jet) in enumerate(targets):
        if degree >= 1:
            destination = targets.index((degree - 1, colour, jet))
            variable = sp.symbols(f"tl{degree}{colour}{jet}")
            variables.append(variable)
            target_lowering[(degree, colour, jet)] = variable
            theta0[destination, index] = variable

    # The only same-label lowering arrow among the new Gamma targets.
    e_source = len(targets) + epicks.index((1, 1, 2))
    e_target = len(targets) + epicks.index((0, 1, 2))
    e_lowering = sp.symbols("el112")
    variables.append(e_lowering)
    theta0[e_target, e_source] = e_lowering

    equations = [entry for entry in theta0 * boundary - boundary * theta1 if entry]
    coefficient_matrix, rhs = sp.linear_eq_to_matrix(equations, variables)
    assert rhs == sp.zeros(rhs.rows, 1)
    return {
        "boundary": boundary,
        "targets": targets,
        "sources": sources,
        "epicks": epicks,
        "variables": variables,
        "coefficient_matrix": coefficient_matrix,
        "theta1": theta1,
        "theta0": theta0,
        "source_diagonal": source_diagonal,
        "target_diagonal": target_diagonal,
        "source_lowering": source_lowering,
        "target_lowering": target_lowering,
        "e_lowering": e_lowering,
    }


def expected_basis(system):
    boundary = system["boundary"]
    targets = system["targets"]
    variables = system["variables"]
    vectors = []

    def vector(entries):
        out = sp.zeros(len(variables), 1)
        for variable, value in entries.items():
            out[variables.index(variable), 0] = value
        return out

    top0 = targets.index((2, 0, 0))
    top1 = targets.index((2, 1, 0))
    vectors.append(vector({system["target_diagonal"][top0]: 1}))
    vectors.append(vector({system["target_diagonal"][top1]: 1}))

    active = {}
    for variable in system["source_diagonal"]:
        active[variable] = 1
    for row, variable in enumerate(system["target_diagonal"]):
        if row not in (top0, top1):
            active[variable] = 1
    vectors.append(vector(active))
    vectors.append(vector({system["target_lowering"][(2, 0, 0)]: 1}))
    vectors.append(vector({system["target_lowering"][(2, 1, 0)]: 1}))
    return sp.Matrix.hstack(*vectors)


def check_classification() -> None:
    system = theta_system()
    matrix = system["coefficient_matrix"]
    basis = expected_basis(system)
    assert len(system["variables"]) == 43
    assert matrix.rank() == 38
    assert basis.shape == (43, 5)
    assert basis.rank() == 5
    assert matrix * basis == sp.zeros(matrix.rows, 5)
    assert sp.Matrix.hstack(*matrix.nullspace()).columnspace() == basis.columnspace()

    # Every allowed source-lowering and every active target-lowering arrow is
    # forced to zero.  Only the two arrows out of isolated top rows survive.
    free_names = {
        str(system["target_lowering"][(2, 0, 0)]),
        str(system["target_lowering"][(2, 1, 0)]),
    }
    for variable in system["source_lowering"].values():
        row = system["variables"].index(variable)
        assert basis.row(row) == sp.zeros(1, 5)
    assert basis.row(system["variables"].index(system["e_lowering"])) == sp.zeros(1, 5)
    for label, variable in system["target_lowering"].items():
        row = system["variables"].index(variable)
        if str(variable) not in free_names:
            assert basis.row(row) == sp.zeros(1, 5)


def selected_grade_packet():
    system = theta_system()
    sources = system["sources"]
    z = []
    for degree in (0, 1):
        column = sp.zeros(len(sources) + 1, 1)
        for coefficient, mode, order in zip(
            PACKET,
            (0, 0, 0, 1, 1, 1),
            (0, 1, 2, 0, 1, 2),
        ):
            if coefficient:
                column[sources.index((degree, mode, order)), 0] = coefficient
        z.append(column)
    packet = sp.Matrix.hstack(*z)
    # Disjoint supports and a unit coordinate in each grade make the packet
    # and both prefixes saturated.
    pivot_rows = [sources.index((degree, 0, 0)) for degree in (0, 1)]
    assert packet.extract(pivot_rows, range(2)) == sp.eye(2)
    return packet


def instantiate(a: int, b0: int, b1: int, c0: int, c1: int):
    system = theta_system()
    boundary = system["boundary"]
    targets = system["targets"]
    theta1 = a * sp.eye(boundary.cols)
    theta0 = a * sp.eye(boundary.rows)
    top0 = targets.index((2, 0, 0))
    top1 = targets.index((2, 1, 0))
    theta0[top0, top0] = b0
    theta0[top1, top1] = b1
    theta0[targets.index((1, 0, 0)), top0] = c0
    theta0[targets.index((1, 1, 0)), top1] = c1
    assert theta0 * boundary == boundary * theta1
    return theta1, theta0


def check_relative_smith() -> None:
    packet = selected_grade_packet()
    for a in (-5, -2, -1, 0, 1, 3, 6):
        theta1, _theta0 = instantiate(a, 7, 11, 13, 17)
        assert theta1 * packet == packet * (a * sp.eye(2))
        normal = smith_normal_form(a * sp.eye(2), domain=ZZ)
        factors = [abs(int(normal[i, i])) for i in range(2) if normal[i, i]]
        assert factors == ([] if a == 0 else [abs(a), abs(a)])

    # The two free endpoint channels are colours, not the production grades.
    # Their independent b0,b1 action has the usual rank-two Smith formula.
    for b0, b1 in ((2, 6), (3, 3), (5, 7), (-4, 10)):
        normal = smith_normal_form(sp.diag(b0, b1), domain=ZZ)
        factors = [abs(int(normal[i, i])) for i in range(2)]
        g = gcd(abs(b0), abs(b1))
        assert factors == [g, abs(b0 * b1) // g]

    # Formal minimum candidate: primitive surrounding grade carrier/return,
    # with a separately declared multiplication-by-p theta.
    prime = 3
    carrier = sp.eye(2)
    theta = prime * sp.eye(2)
    return_map = sp.eye(2)
    assert smith_normal_form(carrier, domain=ZZ) == sp.eye(2)
    assert smith_normal_form(return_map, domain=ZZ) == sp.eye(2)
    assert smith_normal_form(return_map * theta * carrier, domain=ZZ) == theta

    # If the ambient source endomorphism itself must be unimodular, then
    # det(a I_13)=+-1 forces a=+-1 and the relative diagonal is unit.
    for a in range(-3, 4):
        determinant = a**13
        if abs(determinant) == 1:
            assert abs(a) == 1


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "Q1_LABEL_FILTERED_THETA_PARAMETER_RANK: 5",
        "PRODUCTION_GRADE_RELATIVE_THETA: a*I_2",
        "UNEQUAL_GRADE_DIAGONAL: IMPOSSIBLE",
        "FORMAL_NONUNIT_RELATIVE_SMITH: (|a|,|a|)",
        "FORMAL_P_IDENTITY_CANDIDATE: EXISTS",
        "AMBIENT_UNIMODULAR_NONUNIT_GRADE: IMPOSSIBLE",
        "MINIMUM_NEW_GRADE_TO_TOP_ARROWS: 2",
        "ARITHMETICALLY_TYPED_THETA_PROVIDER: NOT_CONSTRUCTED",
        "SCHANUEL_PROVED: FALSE",
    ):
        assert token in text, token


def main() -> None:
    check_classification()
    check_relative_smith()
    check_report_contract()
    print("q=1 label/width-one theta system: 43 variables, rank 38, nullity 5")
    print("active complex action: one scalar a; source lowering: zero")
    print("relative production-grade Smith: (|a|,|a|)")
    print("formal p*identity candidate exists; ambient-unimodular nonunit candidate does not")
    print("T4_Q1_LABEL_FILTERED_THETA_CLASSIFICATION: PASS")


if __name__ == "__main__":
    main()

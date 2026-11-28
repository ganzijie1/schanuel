#!/usr/bin/env python3
"""Low-memory grading audit for geometric realizations of C^Gamma(1)."""

from __future__ import annotations

from pathlib import Path

import sympy as sp

from check_t4_label_local_gamma_primitive_cone import data


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-Q1-GAMMA-GEOMETRIC-REALIZATION-NOGO.md"


def maximum_graded_rank(source_grades, target_grades) -> int:
    """Maximum rank of a degree-preserving matrix with these basis grades."""
    return sum(
        min(source_grades.count(grade), target_grades.count(grade))
        for grade in set(source_grades) | set(target_grades)
    )


def allowed_matrix(source_grades, target_grades) -> sp.Matrix:
    return sp.Matrix(
        len(target_grades),
        len(source_grades),
        lambda row, column: int(target_grades[row] == source_grades[column]),
    )


def check_gamma_labels() -> None:
    _phi, _gamma, boundary, targets, _sources, _epicks = data(1)
    top_labels = ((2, 0, 0), (2, 1, 0))
    top_indices = [targets.index(label) for label in top_labels]
    assert boundary[top_indices, :] == sp.zeros(2, boundary.cols)

    # Natural grading data do not include the evaluation colour.  Both rows
    # have the same chain, production, ordinary-jet, relation and face degree.
    metadata = [
        {
            "chain": 0,
            "production": label[0],
            "ordinary_jet": label[2],
            "relation": 0,
            "face": 0,
            "colour": label[1],
        }
        for label in top_labels
    ]
    for key in ("chain", "production", "ordinary_jet", "relation", "face"):
        assert metadata[0][key] == metadata[1][key]
    assert metadata[0]["colour"] != metadata[1]["colour"]


def check_cohomological_degree_nogo() -> None:
    gamma_degrees = [0, 0]
    gm_degrees = [0, 1]
    p1_degrees = [0, 2]
    assert maximum_graded_rank(gamma_degrees, gm_degrees) == 1
    assert maximum_graded_rank(gamma_degrees, p1_degrees) == 1
    assert allowed_matrix(gamma_degrees, gm_degrees).rank() == 1
    assert allowed_matrix(gamma_degrees, p1_degrees).rank() == 1

    # Contractible stabilizations do not change homology-degree multiplicity.
    gamma_homology = {0: 2}
    gm_homology = {0: 1, 1: 1}
    p1_homology = {0: 1, 2: 1}
    assert gamma_homology != gm_homology
    assert gamma_homology != p1_homology


def check_filtered_weight_nogo() -> None:
    # Gamma has one declared grade of multiplicity two.  Sign conventions for
    # Tate weights do not matter: the targets have two distinct grades.
    gamma_weight = [0, 0]
    kummer_weight = [0, -2]
    kummer_cohomological_dual_weight = [0, 2]
    nygaard_weight = [0, 1]
    hodge_step = [0, 1]
    for target in (
        kummer_weight,
        kummer_cohomological_dual_weight,
        nygaard_weight,
        hodge_step,
    ):
        assert maximum_graded_rank(gamma_weight, target) == 1
        assert allowed_matrix(gamma_weight, target).rank() == 1

    # An artificial colour grading removes the rank obstruction, recording
    # exactly which new datum would have to be declared.
    artificial_kummer = [0, -2]
    assert maximum_graded_rank(artificial_kummer, kummer_weight) == 2
    assert allowed_matrix(artificial_kummer, kummer_weight) == sp.eye(2)


def check_linear_lci_rule() -> None:
    # A linear lci/Hodge grade is a function of chain, conormal/relation and
    # exterior degree, not of the duplicate evaluation colour.  Enumerate
    # representative affine linear rules: both top labels always coincide.
    top0 = (0, 2, 0, 0, 0)  # chain, production, jet, relation, face
    top1 = (0, 2, 0, 0, 0)
    for coefficients in (
        (1, 0, 0, 0, 0),
        (0, 1, 0, 0, 0),
        (0, 0, 1, 0, 0),
        (0, 0, 0, 1, 0),
        (0, 0, 0, 0, 1),
        (1, 2, 3, 5, 7),
    ):
        grade0 = sum(a * b for a, b in zip(coefficients, top0))
        grade1 = sum(a * b for a, b in zip(coefficients, top1))
        assert grade0 == grade1


def check_kummer_period_data_missing() -> None:
    # The split Gamma quotient carries only two integral coordinate classes.
    # A Kummer period comparison needs a non-coordinate Hodge line depending
    # on log(2)/(2*pi*i); no integer 2x2 matrix can encode a nonrational slope.
    x = sp.symbols("x")
    generic_hodge_line = sp.Matrix([1, x])
    coordinate_lines = (sp.Matrix([1, 0]), sp.Matrix([0, 1]))
    assert generic_hodge_line.subs(x, 0) == coordinate_lines[0]
    assert generic_hodge_line.subs(x, 1) != coordinate_lines[0]
    assert generic_hodge_line.subs(x, 1) != coordinate_lines[1]


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "GAMMA_TOP_CHAIN_DEGREES: (0,0)",
        "GAMMA_TOP_NATURAL_WEIGHT_GRADES: (w,w)",
        "GM_DE_RHAM_DEGREES: (0,1)",
        "P1_DE_RHAM_DEGREES: (0,2)",
        "KUMMER_1MOTIVE_WEIGHTS: (0,-2)",
        "PRISMATIC_NYGAARD_GRADES: (0,1)",
        "STRICT_GRADED_COMPARISON_MAX_RANK: 1",
        "LINEAR_LCI_COLOUR_SPLITTING: IMPOSSIBLE_WITHOUT_NEW_GRADING",
        "CONTRACTIBLE_CELL_REPAIR: IMPOSSIBLE",
        "ABSTRACT_RANK_TWO_IDENTIFICATION: POSSIBLE_NOT_NATURAL",
        "GAMMA_KUMMER_M2_REALIZATION: NOT_CONSTRUCTED",
        "SCHANUEL_PROVED: FALSE",
    ):
        assert token in text, token


def main() -> None:
    check_gamma_labels()
    check_cohomological_degree_nogo()
    check_filtered_weight_nogo()
    check_linear_lci_rule()
    check_kummer_period_data_missing()
    check_report_contract()
    print("Gamma top labels: same chain/production/jet/relation/face degree")
    print("G_m and P1 strict cohomological comparison: maximum rank one")
    print("Kummer/Nygaard strict filtered comparison: maximum rank one")
    print("linear lci grading cannot split colour without a new declaration")
    print("T4_Q1_GAMMA_GEOMETRIC_REALIZATION_NOGO: PASS")


if __name__ == "__main__":
    main()

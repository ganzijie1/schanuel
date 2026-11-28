"""Exact obstruction audit for the T4 production-Hasse analytic attachment.

The checks distinguish the divided derivative in the production coefficient
variable from both the ordinary-jet target rows and the analytic derivative of
the Waldschmidt auxiliary function.  They also verify the smallest non-tangent
conormal obstruction and show that tensoring with a split face complex does
not remove it.
"""

from math import comb, factorial

import sympy as sp


def falling(value: int, degree: int) -> int:
    if degree < 0 or degree > value:
        return 0
    return factorial(value) // factorial(value - degree)


def phi_entry(target, source) -> int:
    t, colour, ordinary = target
    s, mode, euler = source
    shift = t - s
    if shift < 0 or shift > ordinary:
        return 0
    derivative = ordinary - shift
    if derivative > euler:
        return 0
    colour_power = euler - derivative
    if colour == 0 and colour_power == 0:
        colour_term = 1
    else:
        colour_term = colour**colour_power
    return (
        2 ** (mode * colour)
        * comb(ordinary, shift)
        * mode**shift
        * falling(euler, derivative)
        * colour_term
    )


def production_hasse_row(targets, order: int, node: int = 3) -> sp.Matrix:
    return sp.Matrix(
        [[
            sp.binomial(t, order) * node ** (t - order)
            if colour == 0 and ordinary == 0 and t >= order
            else 0
            for t, colour, ordinary in targets
        ]]
    )


def declared_ordinary_row(targets, order: int, node: int = 3) -> sp.Matrix:
    return sp.Matrix(
        [[
            node**t if colour == 0 and ordinary == order else 0
            for t, colour, ordinary in targets
        ]]
    )


def check_rows() -> None:
    q = 6
    max_ordinary = 4
    targets = [
        (t, colour, ordinary)
        for t in range(q + max_ordinary + 1)
        for colour in range(3)
        for ordinary in range(max_ordinary + 1)
    ]
    sources = [
        (s, mode, euler)
        for s in range(q + 1)
        for mode in range(4)
        for euler in range(5)
    ]
    phi = sp.Matrix(
        [[phi_entry(target, source) for source in sources] for target in targets]
    )

    for order in range(1, max_ordinary + 1):
        hasse = production_hasse_row(targets, order)
        ordinary = declared_ordinary_row(targets, order)
        hasse_support = {i for i, value in enumerate(hasse) if value != 0}
        ordinary_support = {i for i, value in enumerate(ordinary) if value != 0}
        assert hasse_support
        assert ordinary_support
        assert hasse_support.isdisjoint(ordinary_support)
        assert hasse != ordinary

        values = hasse * phi
        for column, (s, _mode, euler) in enumerate(sources):
            expected = (
                comb(s, order) * 3 ** (s - order)
                if s >= order and euler == 0
                else 0
            )
            assert values[0, column] == expected


def check_multiplier_object_mismatch() -> None:
    x = sp.symbols("x")
    # Equality of evaluation at the selected multiplier x and at the integral
    # production node 3 already forces x=3 on the degree-one multiplier.
    selected = sp.Matrix([[1, x, x**2]])
    production = sp.Matrix([[1, 3, 9]])
    assert sp.solve(list(selected - production), [x], dict=True) == [{x: 3}]

    # Divided coefficient differentiation at 3 is not analytic
    # differentiation of f(z)=P(z,exp(z)): even on U^s the former is the
    # following independent functional.
    s, h = 5, 2
    coefficient_hasse = comb(s, h) * 3 ** (s - h)
    analytic_multiplier_hasse = comb(s, h) * x ** (s - h)
    assert sp.expand(
        coefficient_hasse - analytic_multiplier_hasse - 10 * (27 - x**3)
    ) == 0


def check_nontangent_conormal_obstruction() -> None:
    U, V = sp.symbols("U V")
    relation = V - U**2
    point = {U: 3, V: 9}
    assert relation.subs(point) == 0

    d_u_relation = sp.diff(relation, U).subs(point)
    assert d_u_relation == -6

    # The Roy direction used by the finite conormal prototype is also
    # non-tangent; its defect is retained as a conormal face.
    roy_defect = (sp.diff(relation, U) + V * sp.diff(relation, V)).subs(point)
    assert roy_defect == 3

    # First Hasse prolongation of multiplication by the relation, evaluated
    # at the point.  The positive coefficient-Hasse row is not a cocycle.
    jet_relation = sp.Matrix([[0, 0], [d_u_relation, 0]])
    value_row = sp.Matrix([[1, 0]])
    positive_row = sp.Matrix([[0, 1]])
    assert value_row * jet_relation == sp.zeros(1, 2)
    assert positive_row * jet_relation == sp.Matrix([[-6, 0]])

    # A split face factor has a constant cycle and an augmentation.  On that
    # retract, the same nonzero defect survives tensor totalization.
    identity_on_face_degree_zero = sp.eye(2)
    face_augmentation = sp.Matrix([[1, 0]])
    total_relation_block = sp.kronecker_product(
        jet_relation, identity_on_face_degree_zero
    )
    total_positive_row = sp.kronecker_product(positive_row, face_augmentation)
    assert total_positive_row * total_relation_block == sp.Matrix([[-6, 0, 0, 0]])


def check_report_contract() -> None:
    from pathlib import Path

    report = (
        Path(__file__).resolve().parents[1]
        / "T4-PRODUCTION-HASSE-ANALYTIC-ATTACHMENT-AUDIT.md"
    ).read_text(encoding="utf-8")
    required = [
        "PRODUCTION_U_EQUALS_WALDSCHMIDT_DISC_VARIABLE: FALSE",
        "LAMBDA3_PRODUCTION_HASSE_IS_DECLARED_ROY_ROW: FALSE",
        "POSITIVE_HASSE_ROW_DESCENDS_ARBITRARY_RELATION: FALSE",
        "SPLIT_FOUR_FACE_AUTOMATIC_REPAIR: FALSE",
        "SAME_OBJECT_ANALYTIC_ATTACHMENT: OPEN",
        "CAUCHY_CONDITIONAL_IS_NOT_A_PROOF",
        "SCHANUEL_PROVED: FALSE",
    ]
    for anchor in required:
        assert anchor in report


def main() -> None:
    check_rows()
    check_multiplier_object_mismatch()
    check_nontangent_conormal_obstruction()
    check_report_contract()
    print("T4_PRODUCTION_HASSE_ANALYTIC_ATTACHMENT_AUDIT=PASS")
    print("production Hasse rows are not the declared ordinary Roy rows")
    print("non-tangent conormal defect survives the split four-face retract")


if __name__ == "__main__":
    main()

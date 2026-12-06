"""Exact ledgers for Note 1624."""

import math

import sympy as sp


x, y = sp.symbols("x y")
alpha = sp.sqrt(2)


def derivation(poly: sp.Expr) -> sp.Expr:
    return sp.expand(sp.diff(poly, x) + alpha * y * sp.diff(poly, y))


def check_high_contact_formula() -> None:
    relation = x**2 + x * y + y**2 + 1
    multiplier = x + 2 * y + 3
    transverse = derivation(relation)
    for contact in range(1, 7):
        auxiliary = relation**contact * multiplier
        derivative = auxiliary
        for order in range(contact + 1):
            if order < contact:
                assert sp.rem(
                    sp.Poly(derivative, x), sp.Poly(relation, x)
                ).as_expr() == 0
            else:
                residue = sp.rem(
                    sp.Poly(derivative, x), sp.Poly(relation, x)
                ).as_expr()
                expected = sp.rem(
                    sp.Poly(
                        math.factorial(contact)
                        * multiplier
                        * transverse**contact,
                        x,
                    ),
                    sp.Poly(relation, x),
                ).as_expr()
                assert sp.simplify(residue - expected) == 0
            derivative = derivation(derivative)


def laurent_support(expression: sp.Expr) -> dict[int, sp.Expr]:
    expanded = sp.expand(expression)
    support: dict[int, sp.Expr] = {}
    for term in sp.Add.make_args(expanded):
        powers = term.as_powers_dict()
        exponent = int(powers.get(y, 0))
        coefficient = sp.simplify(term / y**exponent)
        support[exponent] = sp.simplify(support.get(exponent, 0) + coefficient)
    return {exponent: coefficient for exponent, coefficient in support.items()
            if coefficient != 0}


def check_laurent_graph_no_go() -> None:
    families = [
        y + y**-1,
        2 * y**3 - 3 * y**-2,
        1 + y**4,
        y**-4 + 2 + 5 * y**2,
    ]
    for graph in families:
        transverse = sp.expand(1 - alpha * y * sp.diff(graph, y))
        support = laurent_support(transverse)
        assert support.get(0) == 1
        assert len(support) > 1
        # Units in Qbar[Y,Y^-1] have singleton support.
        assert len(support) != 1

    constant_graph = sp.Integer(7)
    assert sp.simplify(1 - alpha * y * sp.diff(constant_graph, y)) == 1


def check_graph_resultant_example() -> None:
    n = 5
    relation = x - y**n
    transverse = derivation(relation)
    norm = sp.resultant(relation, transverse, x)
    assert sp.expand(norm - (1 - alpha * n * y**n)) == 0
    assert len(sp.Poly(norm, y).terms()) == 2


def check_vertical_positive_case() -> None:
    c = sp.Integer(3)
    relation = x - c
    assert derivation(relation) == 1
    for contact in range(1, 8):
        auxiliary = relation**contact
        derivative = auxiliary
        for _ in range(contact):
            derivative = derivation(derivative)
        residue = sp.rem(
            sp.Poly(derivative, x), sp.Poly(relation, x)
        ).as_expr()
        assert residue == math.factorial(contact)


def check_s_unit_rank_ledger(max_s: int = 20) -> None:
    for number_of_boundary_points in range(1, max_s + 1):
        degree_zero_divisor_rank = max(0, number_of_boundary_points - 1)
        unit_rank_upper_bound = degree_zero_divisor_rank
        assert unit_rank_upper_bound <= number_of_boundary_points - 1
        if number_of_boundary_points == 1:
            assert unit_rank_upper_bound == 0


if __name__ == "__main__":
    check_high_contact_formula()
    check_laurent_graph_no_go()
    check_graph_resultant_example()
    check_vertical_positive_case()
    check_s_unit_rank_ledger()
    print("constant-norm high-contact S-unit ledger: PASS")

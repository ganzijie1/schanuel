"""Symbolic finite checks for Note 1623; no open theorem is asserted."""

import sympy as sp


x, y, t, c = sp.symbols("x y t c", nonzero=True)


def reciprocal(poly: sp.Expr, degree_y: int) -> sp.Expr:
    return sp.cancel(y**degree_y * poly.subs(y, c / y)).expand()


def check_reciprocal_transport() -> None:
    poly = (x + 2) * y**3 + (x**2 + 1) * y + 3 * x
    degree_y = sp.degree(poly, y)
    transformed = reciprocal(poly, degree_y)
    left = transformed.subs(y, c / t)
    right = (c / t) ** degree_y * poly.subs(y, t)
    assert sp.simplify(left - right) == 0


def check_fixed_field() -> None:
    norm = sp.expand((1 + t) * (1 + c / t))
    assert sp.simplify(norm - (1 + c + t + c / t)) == 0
    assert sp.expand(t**2 - (t + c / t) * t + c) == 0


def support(expr: sp.Expr) -> dict[int, sp.Expr]:
    result: dict[int, sp.Expr] = {}
    for term in sp.Add.make_args(sp.expand(expr)):
        exponent = int(term.as_powers_dict().get(t, 0))
        coefficient = sp.simplify(term / t**exponent)
        result[exponent] = sp.simplify(result.get(exponent, 0) + coefficient)
    return {exponent: value for exponent, value in result.items() if value != 0}


def check_constant_norm_classification() -> None:
    for lowest in range(-3, 3):
        for highest in range(lowest, 4):
            coefficients = sp.symbols(
                f"a0:{highest - lowest + 1}", nonzero=True
            )
            laurent = sum(
                coefficients[index] * t**exponent
                for index, exponent in enumerate(range(lowest, highest + 1))
            )
            norm_support = support(sp.expand(laurent * laurent.subs(t, c / t)))
            if lowest == highest:
                assert set(norm_support) == {0}
                expected = coefficients[0] ** 2 * c**lowest
                assert sp.simplify(norm_support[0] - expected) == 0
            else:
                assert highest - lowest in norm_support
                assert lowest - highest in norm_support


def check_nonpropagation_model() -> None:
    relation = y - x
    assert relation.subs({x: t, y: t}) == 0
    assert sp.simplify(relation.subs({x: t, y: c / t})) != 0
    transformed = reciprocal(relation, 1)
    assert sp.simplify(transformed.subs({x: t, y: c / t})) == 0


def check_strict_threshold() -> None:
    smallness = 151
    other_factor_loss = 27
    field_degree = 3
    norm_height = 40
    assert smallness > other_factor_loss + field_degree * norm_height


if __name__ == "__main__":
    check_reciprocal_transport()
    check_fixed_field()
    check_constant_norm_classification()
    check_nonpropagation_model()
    check_strict_threshold()
    print("Note 1623 conjugate-power descent checks passed.")

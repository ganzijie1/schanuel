"""Exact symbolic and numerical ledgers for Note 1620."""

import math

import sympy as sp


x, y, q = sp.symbols("x y q")
alpha, lam = sp.symbols("alpha lam", nonzero=True)


def derivation(poly: sp.Expr) -> sp.Expr:
    return sp.expand(sp.diff(poly, x) + alpha * y * sp.diff(poly, y))


def check_derivative_formula() -> None:
    auxiliary = 3 + 2 * x + 5 * y + 7 * x**2 * y**3
    for order in range(6):
        repeated = auxiliary
        for _ in range(order):
            repeated = derivation(repeated)

        explicit = 0
        for (i, j), coefficient in sp.Poly(auxiliary, x, y).terms():
            for u in range(min(i, order) + 1):
                falling = sp.factorial(i) / sp.factorial(i - u)
                explicit += (
                    coefficient
                    * sp.binomial(order, u)
                    * falling
                    * (alpha * j) ** (order - u)
                    * x ** (i - u)
                    * y**j
                )
        assert sp.expand(repeated - explicit) == 0


def check_radial_chain_rule() -> None:
    auxiliary = x**2 * y**3 + 2 * x * y + 1
    radial = auxiliary.subs({x: q * lam, y: sp.exp(alpha * lam * q)})
    for order in range(5):
        left = sp.diff(radial, q, order).subs(q, 1)
        derivative = auxiliary
        for _ in range(order):
            derivative = derivation(derivative)
        right = lam**order * derivative.subs(
            {x: lam, y: sp.exp(alpha * lam)}
        )
        assert sp.simplify(left - right) == 0


def l1_norm(poly: sp.Expr, *variables: sp.Symbol) -> int:
    return sum(abs(int(c)) for c in sp.Poly(poly, *variables).coeffs())


def check_resultant_ledgers() -> None:
    examples = [
        (x**2 - y - 1, x + y**3 + 2),
        (x**3 + y**2 * x + 1, 2 * x**2 + y + 1),
        (2 * x**2 + (y + 1) * x + y**2 + 1, x + 3 * y**2),
    ]
    for relation, auxiliary in examples:
        d = sp.degree(relation, x)
        e = sp.degree(relation, y)
        a = sp.degree(auxiliary, x)
        b = sp.degree(auxiliary, y)
        resultant = sp.resultant(relation, auxiliary, x)
        assert resultant != 0
        assert sp.degree(resultant, y) <= d * b + a * e

        resultant_l1 = l1_norm(resultant, y)
        sylvester_bound = (
            math.factorial(d + a)
            * l1_norm(relation, x, y) ** a
            * l1_norm(auxiliary, x, y) ** d
        )
        assert resultant_l1 <= sylvester_bound


def check_norm_factorization() -> None:
    relation = x**2 - (y + 1)
    auxiliary = x + y
    resultant = sp.resultant(relation, auxiliary, x)
    root = sp.sqrt(y + 1)
    branch_product = auxiliary.subs(x, root) * auxiliary.subs(x, -root)
    assert sp.simplify(resultant - branch_product) == 0


def check_thresholds() -> None:
    d, a = 4, 3
    smallness, other_branch, leading = 251, 11, 2
    field_degree, height = 5, 40
    product_formula_loss = (
        (d - 1) * other_branch + a * leading + field_degree * height
    )
    assert product_formula_loss == 239
    assert smallness > product_formula_loss

    measure = 83
    measure_loss = (d - 1) * other_branch + a * leading + measure
    assert measure_loss == 122
    assert smallness > measure_loss


if __name__ == "__main__":
    check_derivative_formula()
    check_radial_chain_rule()
    check_resultant_ledgers()
    check_norm_factorization()
    check_thresholds()
    print("RAI_2 resultant/product-formula ledger: PASS")

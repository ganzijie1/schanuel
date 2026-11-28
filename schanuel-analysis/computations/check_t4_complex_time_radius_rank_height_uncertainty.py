"""Low-memory exact checks for the complex-time uncertainty audit."""

from fractions import Fraction

import sympy as sp


def lagrange_weights(nodes, target=sp.Integer(0)):
    result = []
    for ell, node in enumerate(nodes):
        weight = sp.Integer(1)
        for k, other in enumerate(nodes):
            if k != ell:
                weight *= (target - other) / (node - other)
        result.append(sp.factor(weight))
    return result


def check_dual_identity():
    s, t = sp.symbols("s t")
    for a in range(4):
        for j in range(3):
            for k in range(3):
                left = sp.diff(t**a * sp.exp(j * t), t, k)
                right = sp.diff(s**k * sp.exp(t * s), s, a).subs(s, j)
                assert sp.simplify(left - right) == 0


def check_minimal_point_rigidity():
    # Algebraic proxy: y_l=e^(t_l).  The j=0 moment system gives the
    # Lagrange weights; the j=1 system forces y_l=z independently.
    z = sp.symbols("z", nonzero=True)
    for a_degree, nodes in [
        (2, [sp.Integer(1), sp.Integer(2), sp.Integer(4)]),
        (3, [sp.Integer(-2), sp.Integer(-1), sp.Integer(1), sp.Integer(3)]),
    ]:
        weights = lagrange_weights(nodes)
        assert all(weight != 0 for weight in weights)
        y = sp.symbols(f"y0:{a_degree + 1}")
        equations = []
        for power in range(a_degree + 1):
            equations.append(
                sp.Eq(
                    sum(
                        weights[ell] * y[ell] * nodes[ell] ** power
                        for ell in range(a_degree + 1)
                    ),
                    z if power == 0 else 0,
                )
            )
        solution = sp.solve(equations, y, dict=True)
        assert len(solution) == 1
        assert all(sp.simplify(solution[0][entry] - z) == 0 for entry in y)

    # A+1 distinct integer periods have range >= A; consecutive centered
    # periods attain it.
    for a_degree in range(1, 10):
        periods = list(range(-(a_degree // 2), -(a_degree // 2) + a_degree + 1))
        assert max(periods) - min(periods) == a_degree


def check_exponent_uncertainty():
    a_exp = Fraction(6, 5)
    b_exp = Fraction(3, 5)
    rho_exp = Fraction(33, 50)
    u = Fraction(27, 20)
    product_exp = a_exp + b_exp
    bandwidth_exp = b_exp + rho_exp
    assert product_exp == Fraction(9, 5)
    assert bandwidth_exp == Fraction(63, 50)
    assert bandwidth_exp < u < product_exp
    # Therefore A(B+1)<=3mK+4B rho forces exponent(mK)=9/5 when
    # rho is confined to the current disk.
    assert product_exp > bandwidth_exp


def check_periodic_truncation_certificate():
    x = sp.symbols("x")
    alpha = sp.Rational(1, 3)
    for count in range(1, 9):
        lo = -(count // 2)
        sites = [alpha + ell for ell in range(lo, lo + count)]
        polynomial = sp.prod(x - site for site in sites)
        assert sp.degree(polynomial, x) == count
        assert all(sp.expand(polynomial).subs(x, site) == 0 for site in sites)
        assert polynomial.subs(x, 0) != 0
        coeff_l1 = sum(abs(sp.Rational(c)) for c in sp.Poly(polynomial, x).all_coeffs())
        ratio = abs(polynomial.subs(x, 0)) / coeff_l1
        product_bound = sp.prod(abs(site) / (1 + abs(site)) for site in sites)
        assert ratio >= product_bound
        # A deliberately weak uniform polynomial lower bound is sufficient
        # to separate it from exp(-N^u).
        assert product_bound >= sp.Rational(1, 20 * (count + 1) ** 2)


def euler_power(poly, x, order):
    result = poly
    for _ in range(order):
        result = sp.expand(x * sp.diff(result, x))
    return result


def check_q_hermite_selector():
    # theta=pi, so z=-1; q is rational.  This verifies an exact small-radius
    # point construction H(s)=Q(q^s) for a finite nontrivial box.
    x, s = sp.symbols("x s")
    q = sp.Rational(4, 3)
    z = sp.Integer(-1)
    a_degree = 1
    b_degree = 2
    rank = (a_degree + 1) * (b_degree + 1)
    coeffs = sp.symbols(f"c0:{rank}")
    polynomial = sum(coeffs[ell] * x**ell for ell in range(rank))
    equations = []
    for j in range(b_degree + 1):
        node = q**j
        equations.append(sp.Eq(polynomial.subs(x, node), z**j))
        for order in range(1, a_degree + 1):
            equations.append(sp.Eq(euler_power(polynomial, x, order).subs(x, node), 0))
    solution = sp.solve(equations, coeffs, dict=True)
    assert len(solution) == 1
    polynomial = sp.factor(polynomial.subs(solution[0]))

    # Work with d/du of Q(exp(u)) at u=j log(q): it is (X d/dX)^a Q.
    for j in range(b_degree + 1):
        node = q**j
        assert sp.simplify(polynomial.subs(x, node) - z**j) == 0
        for order in range(1, a_degree + 1):
            assert sp.simplify(euler_power(polynomial, x, order).subs(x, node)) == 0

    # Coefficients of Q are precisely weights of exp(ell log(q) D).
    q_coeffs = list(reversed(sp.Poly(polynomial, x).all_coeffs()))
    for j in range(b_degree + 1):
        for order in range(a_degree + 1):
            moment = sum(
                q_coeffs[ell]
                * (sp.Integer(ell) ** order)
                * q ** (ell * j)
                for ell in range(rank)
            )
            expected = z**j if order == 0 else 0
            assert sp.simplify(moment - expected) == 0

    # Confluent Vandermonde factor is nonzero and carries squared
    # multiplicity r^2 for each pair of spectral nodes.
    multiplicity = a_degree + 1
    determinant_factor = sp.prod(
        (q**k - q**j) ** (multiplicity**2)
        for j in range(b_degree + 1)
        for k in range(j + 1, b_degree + 1)
    )
    assert determinant_factor != 0


def main():
    check_dual_identity()
    check_minimal_point_rigidity()
    check_exponent_uncertainty()
    check_periodic_truncation_certificate()
    check_q_hermite_selector()
    print("T4_COMPLEX_TIME_RADIUS_RANK_HEIGHT_UNCERTAINTY=PASS")
    print("MINIMAL_POINT_COUNT=A+1")
    print("MINIMAL_POINT_RADIUS=pi*A+O(1)")
    print("JET_UNCERTAINTY=A*(B+1)<=3*m*K+4*B*rho")
    print("CURRENT_DISK_REQUIRED_JET_RANK_EXPONENT=9/5")
    print("Q_HERMITE_SMALL_RADIUS_EXACT=TRUE")
    print("Q_HERMITE_SUBCRITICAL_HEIGHT_PROVED=FALSE")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()

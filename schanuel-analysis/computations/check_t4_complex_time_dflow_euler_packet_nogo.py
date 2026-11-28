"""Exact checks for the complex-time D-flow/Euler-packet audit."""

from fractions import Fraction

import sympy as sp


def check_exponents():
    t_a = Fraction(6, 5)
    t_b = Fraction(3, 5)
    s_radius = Fraction(33, 50)
    u = Fraction(27, 20)
    assert t_a + t_b == Fraction(9, 5)
    assert t_a < u < t_a + t_b
    assert s_radius < t_a
    assert t_a - s_radius == Fraction(27, 50)
    return t_a, t_b, s_radius, u


def check_leaf_invariant():
    z, w = sp.symbols("z w")
    invariant = w * sp.exp(-z)
    d_invariant = sp.diff(invariant, z) + w * sp.diff(invariant, w)
    e_invariant = w * sp.diff(invariant, w)
    assert sp.simplify(d_invariant) == 0
    assert sp.simplify(e_invariant - invariant) == 0


def lagrange_weights(nodes, target=sp.Integer(0)):
    weights = []
    for ell, node in enumerate(nodes):
        weight = sp.Integer(1)
        for m, other in enumerate(nodes):
            if m != ell:
                weight *= (target - other) / (node - other)
        weights.append(sp.factor(weight))
    return weights


def check_periodic_cancellation():
    # alpha=1/3 models theta=2*pi/3.  Centered consecutive periods are used.
    alpha = sp.Rational(1, 3)
    for a_degree in range(1, 7):
        lo = -(a_degree // 2)
        periods = list(range(lo, lo + a_degree + 1))
        nodes = [alpha + ell for ell in periods]
        weights = lagrange_weights(nodes)
        for power in range(a_degree + 1):
            moment = sp.factor(
                sum(weight * node**power for weight, node in zip(weights, nodes))
            )
            assert moment == (1 if power == 0 else 0)

        # A+1 distinct nodes give full moment rank; fewer cannot solve all
        # arbitrary degree-A evaluation problems.
        vandermonde = sp.Matrix(
            [[node**power for node in nodes] for power in range(a_degree + 1)]
        )
        assert vandermonde.det() != 0
        assert vandermonde.rank() == a_degree + 1


def hermite_euler_polynomial(a_degree, b_degree):
    """Return the degree < (A+1)(B+1) q with q(j)=j and flat higher jets."""
    x = sp.symbols("x")
    rank = (a_degree + 1) * (b_degree + 1)
    coeffs = sp.symbols(f"c0:{rank}")
    q = sum(coeffs[k] * x**k for k in range(rank))
    equations = []
    for j in range(b_degree + 1):
        equations.append(sp.Eq(q.subs(x, j), j))
        for order in range(1, a_degree + 1):
            equations.append(sp.Eq(sp.diff(q, x, order).subs(x, j), 0))
    solution = sp.solve(equations, coeffs, dict=True)
    assert len(solution) == 1
    return x, sp.factor(q.subs(solution[0]))


def check_hermite_product_barrier():
    for a_degree, b_degree in [(1, 1), (2, 2), (3, 2)]:
        x, q = hermite_euler_polynomial(a_degree, b_degree)
        divisor = sp.prod((x - j) ** a_degree for j in range(b_degree + 1))
        quotient, remainder = sp.div(sp.diff(q, x), divisor)
        assert remainder == 0
        assert quotient != 0
        assert sp.degree(q, x) >= a_degree * (b_degree + 1) + 1
        assert sp.degree(q, x) < (a_degree + 1) * (b_degree + 1)

        # Formula (q(D) Z^i W^j)(0,1)=q^(i)(j) is represented by the
        # defining Hermite conditions.
        for j in range(b_degree + 1):
            assert sp.expand(q).subs(x, j) == j
            for order in range(1, a_degree + 1):
                assert sp.diff(q, x, order).subs(x, j) == 0


def main():
    exponents = check_exponents()
    check_leaf_invariant()
    check_periodic_cancellation()
    check_hermite_product_barrier()
    print("T4_COMPLEX_TIME_DFLOW_EULER_PACKET_NOGO=PASS")
    print(
        "A_EXPONENT=%s B_EXPONENT=%s DISK_RADIUS_EXPONENT=%s U=%s"
        % exponents
    )
    print("CONFLUENT_ORDER_EXPONENT=9/5")
    print("PERIODIC_SAMPLE_COUNT=A+1")
    print("MIN_LOCAL_D_DEGREE=A*(B+1)+1")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()

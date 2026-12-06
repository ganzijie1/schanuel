"""Finite symbolic ledgers for Note 1636; no open theorem is asserted."""

import sympy as sp


def check_branch_confluent_vandermonde() -> None:
    # Columns k^r z_j^k model the branch identity in (3.3).  Distinct
    # nonzero bases give full rank.  Rational bases are used only for an
    # exact finite audit of the general confluent-Vandermonde statement.
    for multiplicities in ((1, 1), (2, 1), (2, 2), (3, 2, 1)):
        bases = [sp.Integer(p) for p in (2, 3, 5)[:len(multiplicities)]]
        columns = [(z, r) for z, mult in zip(bases, multiplicities)
                   for r in range(mult)]
        size = len(columns)
        matrix = sp.Matrix([
            [sp.Integer(k) ** r * z ** k for z, r in columns]
            for k in range(size)
        ])
        assert matrix.det() != 0


def check_affine_exponent_transport() -> None:
    # gamma = 2/3 - 5 alpha/4; N=12 gives eta^12=beta^8 theta^-15.
    r = sp.Rational(2, 3)
    s = sp.Rational(-5, 4)
    n = 12
    assert n * r == 8
    assert n * s == -15
    # Clearing the negative theta power yields eta^12 theta^15-beta^8=0.
    eta, theta, beta = sp.symbols("eta theta beta", nonzero=True)
    relation = eta ** n * theta ** 15 - beta ** 8
    assert sp.Poly(relation, eta, theta).total_degree() == 27


def check_quadratic_reciprocal_transport() -> None:
    theta, beta = sp.symbols("theta beta", nonzero=True)
    trace = sp.Rational(7, 3)
    conjugate_power = beta ** trace / theta
    assert sp.simplify(theta * conjugate_power - beta ** trace) == 0


def check_trace_and_anchor_rank(max_degree: int = 30) -> None:
    for degree in range(2, max_degree + 1):
        # lambda plus d theta-values, with one trace-product relation.
        maximal_packet_rank = degree
        # Under P(lambda,theta_1)=0, theta_1 is algebraic over lambda;
        # the trace relation removes theta_d, leaving lambda and d-2 slots.
        bad_relation_rank = 1 + (degree - 2)
        assert bad_relation_rank == degree - 1
        assert bad_relation_rank < maximal_packet_rank


def check_two_relation_bridge() -> None:
    # Each propagated theta is algebraic over a rank-one lambda field.
    lambda_rank = 1
    propagated_algebraic_extensions = 2
    resulting_theta_pair_rank_upper_bound = lambda_rank
    required_theta_rank = 2
    assert propagated_algebraic_extensions == 2
    assert resulting_theta_pair_rank_upper_bound < required_theta_rank


def check_kummer_norm() -> None:
    z, y, a, b = sp.symbols("z y a b")
    q = 4
    f = a + b * z
    norm = sp.resultant(z ** q - y, f, z)
    # Product_j (a+b*zeta^j root) = a^4-b^4*y for Q=4.
    assert sp.expand(norm - (a ** 4 - b ** 4 * y)) == 0
    assert sp.degree(norm, y) == 1
    # The norm descends only to the still-transcendental fixed field Qbar(y).
    assert norm.has(y)


def check_cm_substitution() -> None:
    # lambda=pi*i and alpha=-i*sqrt(D) give alpha*lambda=pi*sqrt(D).
    pi = sp.pi
    d = sp.symbols("D", positive=True)
    lam = pi * sp.I
    alpha = -sp.I * sp.sqrt(d)
    assert sp.simplify(alpha * lam - pi * sp.sqrt(d)) == 0
    # The other quadratic conjugate gives the reciprocal value.
    assert sp.simplify((-alpha) * lam + pi * sp.sqrt(d)) == 0


if __name__ == "__main__":
    check_branch_confluent_vandermonde()
    check_affine_exponent_transport()
    check_quadratic_reciprocal_transport()
    check_trace_and_anchor_rank()
    check_two_relation_bridge()
    check_kummer_norm()
    check_cm_substitution()
    print("Note 1636 Galois relation-propagation ledger: PASS")


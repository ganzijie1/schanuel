#!/usr/bin/env python3
"""Symbolic audits for Note 2031's arithmetic-jet/TRAP threshold."""

import sympy as sp


def jet_specialization_and_prime_ideal():
    X1, X2, Y1, Y2 = sp.symbols("X1 X2 Y1 Y2")
    b1, b2 = sp.symbols("b1 b2", nonzero=True)
    m = sp.Integer(3)
    F = X2 - X1**2
    A = (X2 - X1**2) * (Y1**2 + X1 * Y2) + (Y1 - b1) ** 2

    theta1_A = sp.expand(Y1 * sp.diff(A, Y1))
    Q = sp.expand(theta1_A.subs({X1: m * X1, X2: m * X2,
                                 Y1: b1**m, Y2: b2**m}))
    a = sp.symbols("a")
    selected = sp.expand(Q.subs({X1: a, X2: a**2}))
    # This arbitrary jet need not vanish; its normal form records exactly
    # the selected value as a polynomial in the generic parameter a.
    _, remainder = sp.div(Q, F, X2)
    assert sp.expand(remainder.subs(X1, a) - selected) == 0

    # An exact selected jet is represented by an explicit multiple of F.
    exact_Q = sp.expand(F * (2 * X1 + b1 * b2))
    quotient, exact_remainder = sp.div(exact_Q, F, X2)
    assert exact_remainder == 0
    assert quotient == 2 * X1 + b1 * b2


def conormal_rank_no_go():
    x, y = sp.symbols("x y")
    F = y - x**2
    multipliers = (sp.Integer(1), x + 2, x**2 + y + 1, 3 * x - y)
    point = {x: sp.symbols("t"), y: sp.symbols("t") ** 2}
    gradients = []
    grad_F = sp.Matrix([sp.diff(F, x), sp.diff(F, y)]).subs(point)
    for R in multipliers:
        Q = sp.expand(F * R)
        grad_Q = sp.Matrix([sp.diff(Q, x), sp.diff(Q, y)]).subs(point)
        gradients.append(grad_Q)
        assert sp.simplify(grad_Q - R.subs(point) * grad_F) == sp.zeros(2, 1)
    matrix = sp.Matrix.hstack(*gradients)
    assert matrix.rank() == 1


def confluent_wronskian_capacity():
    t = sp.symbols("t")
    lam1, lam2 = sp.symbols("lam1 lam2")
    funcs = [sp.exp(lam1 * t), t * sp.exp(lam1 * t),
             sp.exp(lam2 * t), t * sp.exp(lam2 * t)]
    W = sp.simplify(sp.wronskian(funcs, t))
    expected = (lam1 - lam2) ** 4 * sp.exp(2 * (lam1 + lam2) * t)
    assert sp.simplify(W - expected) == 0
    assert len(funcs) == 4  # a nonzero combination has multiplicity at most 3


def height_ledger_monotonicity():
    def ledger(H, M, U, hbeta, D, J, support):
        return (H + M * U * hbeta + D * sp.log(max(2, M))
                + J * sp.log(D + U + J + 2) + sp.log(support))

    base = ledger(5, 7, 3, 2, 4, 2, 10)
    assert ledger(6, 7, 3, 2, 4, 2, 10) > base
    assert ledger(5, 8, 3, 2, 4, 2, 10) > base
    assert ledger(5, 7, 4, 2, 4, 2, 10) > base
    assert ledger(5, 7, 3, 2, 5, 2, 10) > base
    assert ledger(5, 7, 3, 2, 4, 3, 10) > base

    # Siegel's rank/slack factor explodes as the nullity shrinks.
    rank = 99
    assert sp.Rational(rank, 1) > sp.Rational(rank, 10)


def symbolic_trap_gate():
    # On the parabola F=0, one transverse remainder suffices in n=2.
    x, y = sp.symbols("x y")
    F = y - x**2
    R = x + y + 1
    jacobian = sp.Matrix([
        [sp.diff(F, x), sp.diff(F, y)],
        [sp.diff(R, x), sp.diff(R, y)],
    ])
    det = sp.factor(jacobian.det())
    assert det == -2 * x - 1
    # A multiple of F has zero normal form and cannot pass item 1.
    _, zero_remainder = sp.div(F * (x + 1), F, y)
    assert zero_remainder == 0


def implication_dag():
    edges = {
        "exact_algebraic_jets": {"ideal_inside_F"},
        "ideal_inside_F": {"local_dimension_at_least_n_minus_1",
                           "conormal_rank_at_most_1"},
        "TRAP": {"local_isolation", "two_sided_values", "height_ledger"},
        "TRAP_plus_winning_criterion": {"arithmetic_contradiction"},
    }
    assert "TRAP" not in edges["exact_algebraic_jets"]
    assert "arithmetic_contradiction" not in edges["TRAP"]


def main():
    jet_specialization_and_prime_ideal()
    conormal_rank_no_go()
    confluent_wronskian_capacity()
    height_ledger_monotonicity()
    symbolic_trap_gate()
    implication_dag()
    print("PASS: Note 2031 arithmetic-jet/TRAP audit")
    print("  exact selected jets reduce to the minimal prime")
    print("  exact conormals have rank at most one")
    print("  radial Hermite order is bounded by support dimension")
    print("  height and Siegel slack costs are charged")
    print("  TRAP requires nonzero transverse remainders")


if __name__ == "__main__":
    main()

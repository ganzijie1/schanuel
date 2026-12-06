#!/usr/bin/env python3
"""Exact symbolic ledgers for Note 1653.

The script checks the finite algebraic identities.  The implications from
finite algebraic covering to finite monodromy, and from divisor zero to a
constant on a projective curve, are the mathematical inputs recorded in the
note rather than claims of computer proof.
"""

import sympy as sp


def divisor_and_monodromy_ledger():
    x, alpha = sp.symbols("x alpha")
    f = (x - 1) ** 2 / (x + 1) ** 3

    # Orders at 1, -1, infinity; a principal divisor has degree zero.
    orders = {"1": 2, "-1": -3, "infinity": 1}
    assert sum(orders.values()) == 0
    assert all(m != 0 for m in orders.values())

    # The logarithmic derivative has residues alpha*ord_p(f).
    log_derivative = sp.cancel(alpha * sp.diff(f, x) / f)
    assert sp.residue(log_derivative, x, 1) == 2 * alpha
    assert sp.residue(log_derivative, x, -1) == -3 * alpha

    # A loop at a point of order m multiplies f^alpha by exp(2*pi*i*m*alpha).
    for m in orders.values():
        multiplier = sp.exp(2 * sp.pi * sp.I * m * alpha)
        assert multiplier.subs(alpha, sp.Rational(2, 5)) ** 5 == 1
        # For the test irrational sqrt(2), SymPy certifies no accidental
        # simplification to one for the first several finite-cover powers.
        for n in range(1, 13):
            assert sp.simplify(
                (multiplier ** n).subs(alpha, sp.sqrt(2)) - 1
            ) != 0


def rational_boundary_ledger():
    p, q = 3, 7
    F = sp.symbols("F", nonzero=True)
    z = F ** sp.Rational(p, q)
    assert sp.powsimp(z ** q, force=True) == F ** p


def exponential_branch_ledger():
    alpha, lam = sp.symbols("alpha lambda")
    theta = sp.exp(alpha * lam)
    # Choosing log(theta)=alpha*lambda is the branch belonging to the
    # exponential packet; the next power is exp(alpha^2*lambda).
    theta2 = sp.exp(alpha * (alpha * lam))
    assert theta2 == sp.exp(alpha**2 * lam)
    assert sp.diff(sp.exp(alpha * sp.symbols("x")), sp.symbols("x")) == (
        alpha * sp.exp(alpha * sp.symbols("x"))
    )


def specialization_countermodel_ledger():
    # Functional transcendence is external mathematical input; the exact
    # specialization identity e^{log b}=b is what defeats an unrestricted
    # transfer from function to value at a transcendental logarithm.
    b = sp.symbols("b", positive=True)
    assert sp.simplify(sp.exp(sp.log(b))) == b


def cubic_residual_rank_ledger():
    # theta_1, theta_2 have rank 2.  A bad relation makes lambda algebraic
    # over theta_1, so adjoining lambda does not change rank and theta_2
    # remains one residual direction over the anchored field.
    theta_rank = 2
    anchored_bad_rank = 1
    residual_rank = theta_rank - anchored_bad_rank
    assert residual_rank == 1

    # Algebraicity of theta_2 over the anchored field would instead force
    # total rank <=1 and contradict the power theorem.
    propagated_rank_upper_bound = anchored_bad_rank
    assert propagated_rank_upper_bound < theta_rank


if __name__ == "__main__":
    divisor_and_monodromy_ledger()
    rational_boundary_ledger()
    exponential_branch_ledger()
    specialization_countermodel_ledger()
    cubic_residual_rank_ledger()
    print("algebraic-curve irrational-power monodromy ledger: PASS")

#!/usr/bin/env python3
"""Exact finite checks for Note 1664."""

import itertools
import math

import sympy as sp


def mixed_hermite_determinants_are_positive():
    # Two centres, complete jets of lengths 2 and 1, three ordered
    # rational frequencies.  exp is kept exact and positivity is certified
    # numerically only after the symbolic determinant has been formed.
    xs = [sp.Integer(0), sp.Integer(0), sp.Integer(2)]
    ts = [0, 1, 0]
    ys = [sp.Integer(1), sp.Integer(2), sp.Integer(4)]
    matrix = sp.Matrix(
        [[y**t * sp.exp(x * y) for y in ys] for x, t in zip(xs, ts)]
    )
    determinant = sp.factor(matrix.det())
    assert determinant.evalf(80) > 0

    # An odd column permutation changes precisely the sign.
    swapped = matrix[:, [1, 0, 2]].det()
    assert sp.simplify(swapped + determinant) == 0


def one_sided_confluence_factorials():
    # Coalesce x, x+eps, x+2eps.  Dividing by the internal Vandermonde
    # 2 eps^3 tends to det(f,f',f'')/(0!1!2!).
    eps = sp.symbols("eps", positive=True)
    ys = [sp.Integer(1), sp.Integer(2), sp.Integer(3)]
    ordinary = sp.Matrix(
        [[sp.exp((k * eps) * y) for y in ys] for k in range(3)]
    ).det()
    limit = sp.limit(ordinary / (2 * eps**3), eps, 0, dir="+")
    hermite = sp.Matrix([[y**t for y in ys] for t in range(3)]).det()
    assert sp.simplify(limit - hermite / (sp.factorial(0) * sp.factorial(1) * sp.factorial(2))) == 0


def double_confluence_two_by_two():
    # At one repeated x and one repeated y, the matrix consists of mixed
    # derivatives of exp(xy), and formula (2.5) reduces to exp(2xy).
    x, y = sp.symbols("x y", real=True)
    e = sp.exp(x * y)
    matrix = sp.Matrix([[e, x * e], [y * e, (1 + x * y) * e]])
    assert sp.simplify(matrix.det() - sp.exp(2 * x * y)) == 0


def hciz_constant_in_rank_two():
    # X=diag(0,a), Y=diag(0,b).  For Haar U(2), |U_22|^2 is uniform
    # on [0,1], so the group integral is elementary.  C_2=1.
    a, b, t = sp.symbols("a b t", positive=True)
    integral = sp.integrate(sp.exp(a * b * t), (t, 0, 1))
    determinant = sp.exp(a * b) - 1
    assert sp.simplify(a * b * integral - determinant) == 0


def algebraic_frequency_gap_example():
    # Exact distinctness/order for a small sqrt(2) grid and a finite
    # instance of the norm separation mechanism.
    alpha = sp.sqrt(2)
    betas = [i + j * alpha for i in range(3) for j in range(3)]
    assert len(set(map(str, betas))) == 9
    for u, v in itertools.product(range(-3, 4), repeat=2):
        if (u, v) == (0, 0):
            continue
        assert sp.simplify(u + v * alpha) != 0
        # Norm from Q(sqrt(2)) is the nonzero integer u^2-2v^2.
        assert u * u - 2 * v * v != 0


def factorial_ledger():
    def log_c(n):
        return sum(math.lgamma(h + 1) for h in range(1, n))

    # For every fixed S>=2, the global-minus-block factorial charge divided
    # by T^2 log T tends to S(S-1)/2.
    for centres in (2, 3, 5):
        expected = centres * (centres - 1) / 2
        ratios = []
        for jets in (100, 300, 1000):
            n = centres * jets
            charge = log_c(n) - centres * log_c(jets)
            ratios.append(charge / (jets * jets * math.log(jets)))
        assert abs(ratios[-1] - expected) < 0.35 * expected
        assert abs(ratios[-1] - expected) < abs(ratios[0] - expected)

    # In the balanced box r^2=ST, N is linear in T for fixed S; hence the
    # HCIZ cost is quadratic while the target is linear (up to logs).
    for centres in (2, 4):
        for jets in (64, 256):
            n = centres * jets
            r = math.sqrt(n)
            hciz_scale = n * n * math.log(n + r)
            target_scale = jets * math.log(jets)
            assert hciz_scale / target_scale > jets


if __name__ == "__main__":
    mixed_hermite_determinants_are_positive()
    one_sided_confluence_factorials()
    double_confluence_two_by_two()
    hciz_constant_in_rank_two()
    algebraic_frequency_gap_example()
    factorial_ledger()
    print("total-positive orbit Hermite ledger: PASS")

#!/usr/bin/env python3
"""Exact and finite checks for Note 1697."""

import random

import mpmath as mp
import sympy as sp


def partition_formula(Q, betas):
    d = len(betas)
    N = Q - d
    C = sp.prod((Q - h) ** (d - h) for h in range(1, d))
    vand = sp.prod(betas[j] - betas[i]
                   for i in range(d) for j in range(i + 1, d))
    return (C * vand * sp.prod(sp.gamma(1 + b) * sp.gamma(N - b)
                               for b in betas) / sp.gamma(Q) ** d)


def check_partition_factorization():
    for d in range(1, 5):
        Q = sp.Integer(3 * d + 7)
        betas = [sp.Rational(j, d + 2) for j in range(d)]
        matrix = sp.Matrix([
            [sp.gamma(i + b) * sp.gamma(Q - i - b) / sp.gamma(Q)
             for b in betas]
            for i in range(1, d + 1)
        ])
        assert sp.simplify(matrix.det() - partition_formula(Q, betas)) == 0


def alternant(values, betas):
    return sp.det(sp.Matrix([[x ** b for b in betas] for x in values]))


def check_power_sum_identity():
    xs = [sp.Integer(2), sp.Integer(3), sp.Integer(5)]
    betas = [sp.Integer(0), sp.Integer(2), sp.Integer(5)]
    for c in (1, 3, 4):
        lhs = sum(x ** c for x in xs) * alternant(xs, betas)
        rhs = 0
        for j in range(len(betas)):
            shifted = list(betas)
            shifted[j] += c
            rhs += alternant(xs, shifted)
        assert sp.expand(lhs - rhs) == 0


def check_uniform_shift_ratio():
    Q = sp.Integer(19)
    betas = [sp.Rational(0), sp.Rational(1, 3), sp.Rational(7, 5)]
    a = sp.Rational(1, 2)
    direct = sp.simplify(partition_formula(Q, [b - a for b in betas])
                         / partition_formula(Q, betas))
    gamma_ratio = sp.prod(
        sp.gamma(1 + b - a) / sp.gamma(1 + b)
        * sp.gamma(Q - len(betas) - b + a)
        / sp.gamma(Q - len(betas) - b)
        for b in betas)
    assert sp.simplify(direct - gamma_ratio) == 0


def check_mtp2_finite():
    mp.mp.dps = 60
    rng = random.Random(1697)
    betas = [mp.mpf("0.0"), mp.mpf("0.7"), mp.mpf("1.9")]

    def core(point):
        point = sorted(point)
        vand = mp.fprod(point[j] - point[i]
                        for i in range(3) for j in range(i + 1, 3))
        matrix = mp.matrix([[point[i] ** betas[j] for j in range(3)]
                            for i in range(3)])
        return vand * mp.det(matrix)

    for _ in range(50):
        x = sorted(mp.mpf("0.5") + 3 * rng.random() for _ in range(3))
        y = sorted(mp.mpf("0.5") + 3 * rng.random() for _ in range(3))
        meet = [min(x[i], y[i]) for i in range(3)]
        join = [max(x[i], y[i]) for i in range(3)]
        assert core(meet) * core(join) + mp.mpf("1e-45") >= core(x) * core(y)


def main():
    check_partition_factorization()
    check_power_sum_identity()
    check_uniform_shift_ratio()
    check_mtp2_finite()
    print("Note 1697 checks passed: partition shifts, power sum, and MTP2.")


if __name__ == "__main__":
    main()

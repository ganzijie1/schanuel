#!/usr/bin/env python3
"""Exact Q(sqrt(2)) n=2 norm-gate toy certificate."""

from fractions import Fraction


def add(x, y):
    return (x[0]+y[0], x[1]+y[1])


def mul(x, y):
    a, b = x; c, d = y
    return (a*c+2*b*d, a*d+b*c)


def sub(x, y):
    return (x[0]-y[0], x[1]-y[1])


def scale(x, q):
    return (x[0]*q, x[1]*q)


def det2(a, b, c, d):
    return sub(mul(a, d), mul(b, c))


def conjugates(x):
    a, b = x
    return a+b*2**0.5, a-b*2**0.5


def main():
    one = (Fraction(1), Fraction(0))
    zero = (Fraction(0), Fraction(0))
    alpha = (Fraction(0), Fraction(1, 2))
    beta = (Fraction(1), Fraction(1, 3))
    delta = det2(one, alpha, one, beta)
    D = 6
    integral = scale(delta, D**2)
    norm_integral = integral[0]**2-2*integral[1]**2
    norm_delta = delta[0]**2-2*delta[1]**2
    threshold = Fraction(1, D**4)
    assert integral == (Fraction(36), Fraction(-6))
    assert norm_integral == 1224
    assert norm_delta == Fraction(17, 18)
    print({"K": "Q(sqrt(2))", "matrix_size": 2, "D": D, "M": 2,
           "delta": delta, "cleared_integral": integral,
           "norm_integral": norm_integral, "abs_norm_delta": abs(norm_delta),
           "contradiction_threshold": threshold,
           "strict_saving_available": abs(norm_delta) < threshold})


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Verify the banded Hilbert--Burch identities from note 217."""

from __future__ import annotations

import argparse

import sympy as sp


S, R, T = sp.symbols("s r t")


def product(factors):
    result = sp.Integer(1)
    for factor in factors:
        result *= factor
    return sp.expand(result)


def generators(degree: int):
    half = (degree - 1) // 2
    result = [product(R - q * T for q in range(3, 2 * degree, 2))]
    for h in range(1, half + 1):
        radial = product(
            R - q * T for q in range(2 * h + 3, 2 * degree - 2 * h, 2)
        )
        angular = product(
            S - q * T for q in range(-2 * h + 3, 2 * h, 2)
        )
        linear = 2 * h * R + (degree - 2 * h) * S - degree * (2 * h + 1) * T
        result.append(sp.expand(radial * angular * linear))
    return result


def verify(degree: int):
    assert degree >= 3 and degree % 2 == 1
    forms = generators(degree)
    first = sp.expand(
        -(S - T)
        * (2 * R + (degree - 2) * S - 3 * degree * T)
        * forms[0]
        + (R - 3 * T) * (R - (2 * degree - 1) * T) * forms[1]
    )
    assert first == 0
    middle = []
    for h in range(1, (degree - 1) // 2):
        right = (R - (2 * h + 3) * T) * (
            R - (2 * degree - 1 - 2 * h) * T
        )
        if h == 1:
            left = sp.Rational(4 * degree, (degree - 2) ** 2) * (S - T) ** 2
        else:
            left = (
                sp.Rational((2 * h) ** 2, (degree - 2 * h) ** 2)
                * (S - (2 * h - 1) * T)
                * (S + (2 * h - 3) * T)
            )
        quotient = sp.cancel(-(left * forms[h - 1] + right * forms[h + 1]) / forms[h])
        assert sp.denom(quotient) == 1
        assert sp.Poly(quotient, S, R, T).total_degree() == 2
        middle.append(sp.factor(quotient))
    return {"degree": degree, "columns": len(forms) - 1, "middle": middle}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("degrees", nargs="*", type=int, default=[3, 5, 7, 9])
    args = parser.parse_args()
    for degree in args.degrees:
        print(verify(degree))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Check the CRT semisimple/nilpotent factorization from note 69."""

from __future__ import annotations

import argparse

import sympy as sp


def check(block: int, nilpotence: int):
    x = sp.symbols("x")
    roots = list(range(block))
    polynomial = sp.prod(x - root for root in roots)
    modulus = sp.expand(polynomial**nilpotence)
    semisimple = 0
    unit = 0
    for root in roots:
        primary = (x - root) ** nilpotence
        other = sp.cancel(modulus / primary)
        inverse = sp.invert(other, primary)
        idempotent = sp.rem(other * inverse, modulus, domain=sp.QQ)
        semisimple += root * idempotent
        quotient = sp.cancel(polynomial / (x - root))
        unit += idempotent * quotient
    semisimple = sp.rem(semisimple, modulus, domain=sp.QQ)
    unit = sp.rem(unit, modulus, domain=sp.QQ)
    nilpotent = sp.rem(x - semisimple, modulus, domain=sp.QQ)
    residual = sp.rem(
        polynomial - nilpotent * unit, modulus, domain=sp.QQ
    )
    assert residual == 0
    assert sp.rem(nilpotent**nilpotence, modulus, domain=sp.QQ) == 0
    return {
        "B": block,
        "R": nilpotence,
        "modulus_degree": sp.degree(modulus),
        "nilpotent_degree": sp.degree(nilpotent),
        "unit_degree": sp.degree(unit),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-b", type=int, default=5)
    parser.add_argument("--nilpotence", type=int, default=5)
    args = parser.parse_args()
    for block in range(1, args.max_b + 1):
        print(check(block, args.nilpotence))


if __name__ == "__main__":
    main()

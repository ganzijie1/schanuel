#!/usr/bin/env python3
"""Check the exponent ledger in note 182 using exact rational arithmetic."""

from argparse import ArgumentParser
from fractions import Fraction


def rational(value: str) -> Fraction:
    return Fraction(value)


def main() -> None:
    parser = ArgumentParser()
    parser.add_argument("--m", type=int, default=2)
    parser.add_argument("--beta", type=rational, default=Fraction(1, 2))
    parser.add_argument("--ell", type=rational, default=Fraction(2, 1))
    parser.add_argument("--a", type=int)
    parser.add_argument("--envelope-dim", type=int)
    args = parser.parse_args()

    if args.m < 2:
        raise SystemExit("m must be at least 2")
    if not 0 < args.beta < 1:
        raise SystemExit("beta must lie strictly between 0 and 1")
    a = args.m - 1 if args.a is None else args.a
    if not 0 <= a <= args.m - 1:
        raise SystemExit("a must satisfy 0 <= a <= m-1")

    print(f"m={args.m}, a={a}, beta={args.beta}, ell={args.ell}")
    print("i  target/source exponent in N")
    exponents = []
    for i in range(a + 1):
        exponent = (
            args.m - i + args.beta * (i + 1) - args.ell * args.m
        )
        exponents.append(exponent)
        print(f"{i:>1}  {exponent}")

    maximum = max(exponents)
    maximizing = [i for i, exponent in enumerate(exponents) if exponent == maximum]
    print(f"maximum={maximum}, attained at i={maximizing}")
    print(f"kernel fixed-margin condition: {maximum} < 0 -> {maximum < 0}")
    print(f"note 182 sufficient condition ell > 1+beta/m -> "
          f"{args.ell > 1 + args.beta / args.m}")

    envelope_dim = (
        args.m + 1 if args.envelope_dim is None else args.envelope_dim
    )
    if envelope_dim < args.m + 1:
        raise SystemExit("Ax--Schanuel requires envelope-dim >= m+1")
    quotient_exponent = (
        args.beta + args.m - args.ell * (envelope_dim - args.m)
    )
    print(
        "envelope-quotient target/source exponent in N: "
        f"{quotient_exponent}"
    )
    print(
        "note 188 quotient fixed-margin condition -> "
        f"{quotient_exponent < 0}"
    )

    # Exponents after division by the analytic scale N*T.
    height_exponents = {
        "NL/(NT)": -args.beta,
        "T/(NT)": Fraction(-1),
        "T log N/(NT)": Fraction(-1),
        "L log N/(NT)": -1 - args.beta,
    }
    print("height power exponents in N (logarithms suppressed):")
    for label, exponent in height_exponents.items():
        print(f"  {label}: {exponent}")


if __name__ == "__main__":
    main()

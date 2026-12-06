"""Check binomial and Hauptmodul transport of the rational anchor."""

from __future__ import annotations

from fractions import Fraction
from math import comb


def check_anchor(alpha: Fraction, maximum: int = 20):
    rho = 1 + alpha
    for u in range(maximum + 1):
        transported = sum(
            Fraction((-1) ** (u - v) * comb(u, v)) * rho**v
            for v in range(u + 1)
        )
        assert transported == alpha**u

    for b in range(1, maximum + 1):
        for v in range(b):
            # Lambda_rho(Delta^B J^(B-v))=rho^B(rho^-1)^(B-v).
            transported = rho**b * (rho**-1) ** (b - v)
            assert transported == rho**v
    return {
        "alpha": str(alpha),
        "rho": str(rho),
        "hauptmodul_point": str(rho**-1),
        "checked_degree": maximum,
    }


def main():
    print(check_anchor(Fraction(-1, 2)), flush=True)
    print(check_anchor(Fraction(-2, 3)), flush=True)
    print("modular anchor transport checks passed")


if __name__ == "__main__":
    main()

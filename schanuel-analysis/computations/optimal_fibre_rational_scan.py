"""Search rational two-root families attaining the Riemann--Hurwitz bound."""

from __future__ import annotations

import argparse

import sympy as sp


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-degree", type=int, default=30)
    args = parser.parse_args()
    variable = sp.symbols("t")
    candidates: list[tuple[int, int, str, sp.Rational]] = []

    for degree in range(2, args.max_degree + 1):
        for multiplicity in range(1, degree):
            base = (
                multiplicity**multiplicity
                * (degree - multiplicity) ** (degree - multiplicity)
                * (variable - 1) ** degree
            )
            for label, factor in (("A-z^d", 1), ("A-2z^d", 2)):
                polynomial = sp.Poly(
                    sp.expand(
                        factor
                        * (-1) ** multiplicity
                        * degree**degree
                        * variable ** (degree - multiplicity)
                        - 3 * base
                    ),
                    variable,
                )
                for irreducible, exponent in sp.factor_list(
                    polynomial.as_expr()
                )[1]:
                    if sp.degree(irreducible, variable) != 1:
                        continue
                    root = sp.solve(irreducible, variable)[0]
                    candidates.extend(
                        (degree, multiplicity, label, root)
                        for _ in range(exponent)
                    )

    print("degrees checked:", f"2..{args.max_degree}")
    print("rational candidates:", len(candidates))
    for candidate in candidates:
        print(candidate)


if __name__ == "__main__":
    main()

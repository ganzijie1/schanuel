"""Certified positive-real root diagnostic for the complete cusp triangles."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from flint import ctx, fmpz_poly

sys.path.insert(0, str(Path(__file__).resolve().parent))
from compute_triangle_cusp_cumulants_exact import determinant_polynomial  # noqa: E402


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--maximum-degree", type=int, default=5)
    args = parser.parse_args()
    ctx.dps = 80
    for degree in range(2, args.maximum_degree + 1):
        polynomial, within, _cross, _size = determinant_polynomial(degree)
        r = polynomial.gens[0]
        quotient = polynomial.exquo(type(polynomial)(r ** (2 * within), r))
        flint_polynomial = fmpz_poly(
            [int(quotient.nth(index)) for index in range(quotient.degree() + 1)]
        )
        positive = []
        for root, multiplicity in flint_polynomial.complex_roots():
            if root.imag == 0 and root.real > 0:
                positive.append((float(root.real.mid()), multiplicity))
        assert positive
        minimum = min(value for value, _multiplicity in positive)
        print(
            f"d={degree} degree(Q)={quotient.degree()} "
            f"min-positive-root={minimum:.12f} roots={positive}"
        )
    print("triangle cusp positive-real roots: accepted")


if __name__ == "__main__":
    main()

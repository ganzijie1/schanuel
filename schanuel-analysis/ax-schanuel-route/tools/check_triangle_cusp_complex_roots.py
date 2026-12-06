"""Exact-polynomial complex-root diagnostic for Note 753."""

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
    previous = None
    for degree in range(2, args.maximum_degree + 1):
        polynomial, within, cross, _size = determinant_polynomial(degree)
        r = polynomial.gens[0]
        quotient = polynomial.exquo(type(polynomial)(r ** (2 * within), r))
        flint_polynomial = fmpz_poly(
            [int(quotient.nth(index)) for index in range(quotient.degree() + 1)]
        )
        roots = flint_polynomial.complex_roots()
        minimum = min(
            abs(complex(float(root.real.mid()), float(root.imag.mid())))
            for root, _multiplicity in roots
        )
        assert previous is None or minimum < previous
        assert cross * minimum > 3
        previous = minimum
        print(
            f"d={degree} degree(Q)={quotient.degree()} "
            f"min|root|={minimum:.10f} T*min|root|={cross*minimum:.9f}"
        )
    print("triangle cusp complex-root diagnostic: accepted")


if __name__ == "__main__":
    main()


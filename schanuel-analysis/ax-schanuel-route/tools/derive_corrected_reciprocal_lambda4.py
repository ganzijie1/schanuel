"""Compute and cache corrected-kernel reciprocal prefixes 11 through 15."""

from __future__ import annotations

import sympy as sp

try:
    from .derive_reciprocal_ferrers_lambda5_prefix18 import load_or_compute
    from .explore_reciprocal_ferrers_lambda3 import PAIRS, x, y
except ImportError:
    from derive_reciprocal_ferrers_lambda5_prefix18 import load_or_compute
    from explore_reciprocal_ferrers_lambda3 import PAIRS, x, y


def main() -> None:
    for size in range(11, 16):
        pairs = tuple(PAIRS[:size])
        determinant = load_or_compute(f"corrected_prefix{size}", pairs)
        coefficient, factors = sp.factor_list(determinant.as_expr())
        print(f"prefix{size} coefficient={coefficient}", flush=True)
        for factor, multiplicity in factors:
            polynomial = sp.Poly(factor, x, y)
            print(
                "factor",
                f"multiplicity={multiplicity}",
                f"degree={polynomial.total_degree()}",
                f"bidegree=({polynomial.degree(x)},{polynomial.degree(y)})",
                f"terms={len(polynomial.terms())}",
                flush=True,
            )


if __name__ == "__main__":
    main()

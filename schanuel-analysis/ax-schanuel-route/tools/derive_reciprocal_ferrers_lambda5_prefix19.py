"""Derive the Lambda_5 prefix-19 Wronskian by two covariant Sylvester steps.

The only new direct determinant is the 17-column minor F16+(0,5).  First use
it with prefix 17 to derive F17+(0,5), then combine that adjacent extension
with prefix 18 to derive the true prefix 19.  Every normalized step includes
the exponential-gauge correction.
"""

from __future__ import annotations

import time

import sympy as sp

try:
    from .derive_reciprocal_ferrers_lambda5_prefix18 import (
        delta,
        exponent_weight,
        load_or_compute,
        load_polynomial,
        save_polynomial,
    )
    from .explore_reciprocal_ferrers_lambda3 import PAIRS, x, y
except ImportError:
    from derive_reciprocal_ferrers_lambda5_prefix18 import (
        delta,
        exponent_weight,
        load_or_compute,
        load_polynomial,
        save_polynomial,
    )
    from explore_reciprocal_ferrers_lambda3 import PAIRS, x, y


def sylvester_extension(
    base_pairs: tuple[tuple[int, int], ...],
    g: tuple[int, int],
    h: tuple[int, int],
    a: sp.Poly,
    b: sp.Poly,
    c: sp.Poly,
) -> sp.Poly:
    """Return the normalized determinant for base_pairs+(g,h)."""
    b_pairs = base_pairs + (g,)
    c_pairs = base_pairs + (h,)
    correction = sp.Poly(
        exponent_weight(c_pairs) - exponent_weight(b_pairs),
        x,
        y,
        domain=sp.ZZ,
    )
    numerator = b * delta(c) - c * delta(b) + correction * b * c
    quotient, remainder = sp.div(numerator, a, domain=sp.ZZ)
    assert remainder.is_zero
    print(
        "covariant Sylvester division: exact,",
        f"correction={correction.as_expr()},",
        f"numerator_terms={len(numerator.terms())},",
        f"quotient_terms={len(quotient.terms())}",
        flush=True,
    )
    return quotient


def main() -> None:
    prefix16 = tuple(PAIRS[:16])
    prefix17 = tuple(PAIRS[:17])
    prefix18 = tuple(PAIRS[:18])
    prefix19 = tuple(PAIRS[:19])
    alternate17_pairs = prefix16 + ((0, 5),)
    alternate18_pairs = prefix17 + ((0, 5),)

    a16 = load_or_compute("lambda5_prefix16", prefix16)
    b17 = load_or_compute("lambda5_prefix17", prefix17)
    c17 = load_or_compute("lambda5_alternate17_0_5", alternate17_pairs)

    started = time.perf_counter()
    alternate18 = sylvester_extension(
        prefix16, (5, 0), (0, 5), a16, b17, c17
    )
    save_polynomial("lambda5_alternate18_0_5", alternate18_pairs, alternate18)
    print(
        f"alternate 18 derived in {time.perf_counter() - started:.1f}s",
        flush=True,
    )

    prefix18_polynomial = load_polynomial("lambda5_prefix18_sylvester", prefix18)
    assert prefix18_polynomial is not None
    started = time.perf_counter()
    prefix19_polynomial = sylvester_extension(
        prefix17,
        (1, 4),
        (0, 5),
        b17,
        prefix18_polynomial,
        alternate18,
    )
    save_polynomial("lambda5_prefix19_sylvester", prefix19, prefix19_polynomial)
    print(
        f"prefix 19 derived in {time.perf_counter() - started:.1f}s",
        flush=True,
    )

    coefficient, factors = sp.factor_list(prefix19_polynomial.as_expr())
    print(f"prefix19 coefficient={coefficient}", flush=True)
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

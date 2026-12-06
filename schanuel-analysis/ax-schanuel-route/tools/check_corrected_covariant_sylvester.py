"""Direct regression for the corrected covariant Sylvester identity."""

from __future__ import annotations

import sympy as sp

try:
    from .derive_reciprocal_ferrers_lambda5_prefix18 import delta, exponent_weight
    from .explore_reciprocal_ferrers_lambda3 import (
        PAIRS,
        log_wronskian_for_pairs,
        x,
        y,
    )
except ImportError:
    from derive_reciprocal_ferrers_lambda5_prefix18 import delta, exponent_weight
    from explore_reciprocal_ferrers_lambda3 import (
        PAIRS,
        log_wronskian_for_pairs,
        x,
        y,
    )


def main() -> None:
    base = tuple(PAIRS[:6])
    g = (1, 2)
    h = (2, 1)
    a = sp.Poly(log_wronskian_for_pairs(base), x, y, domain=sp.ZZ)
    b_pairs = base + (g,)
    c_pairs = base + (h,)
    d_pairs = base + (g, h)
    b = sp.Poly(log_wronskian_for_pairs(b_pairs), x, y, domain=sp.ZZ)
    c = sp.Poly(log_wronskian_for_pairs(c_pairs), x, y, domain=sp.ZZ)
    direct_d = sp.Poly(log_wronskian_for_pairs(d_pairs), x, y, domain=sp.ZZ)

    correction = sp.Poly(
        exponent_weight(c_pairs) - exponent_weight(b_pairs),
        x,
        y,
        domain=sp.ZZ,
    )
    assert correction.as_expr() == x + y
    numerator = b * delta(c) - c * delta(b) + correction * b * c
    quotient, remainder = sp.div(numerator, a, domain=sp.ZZ)
    assert remainder.is_zero
    assert quotient == direct_d
    print(
        "corrected covariant Sylvester regression: accepted,",
        f"correction={correction.as_expr()},",
        f"target_terms={len(direct_d.terms())}",
        flush=True,
    )


if __name__ == "__main__":
    main()

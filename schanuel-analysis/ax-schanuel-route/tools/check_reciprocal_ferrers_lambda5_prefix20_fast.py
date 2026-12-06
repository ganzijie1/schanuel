"""FLINT-backed exact one-box certificate for prefix 20."""

from __future__ import annotations

try:
    import sympy as sp

    from .check_reciprocal_ferrers_lambda3 import X_INTERVAL
    from .check_reciprocal_ferrers_lambda5_prefix16 import (
        C_INTERVAL,
        invariant_strip_polynomial,
    )
    from .check_reciprocal_ferrers_lambda5_prefix20 import (
        NARROW_C_INTERVAL,
        NARROW_X_INTERVAL,
        mixed_factor,
    )
    from .fast_exact_bernstein import certify_tensor_bernstein_sign
except ImportError:
    import sympy as sp

    from check_reciprocal_ferrers_lambda3 import X_INTERVAL
    from check_reciprocal_ferrers_lambda5_prefix16 import (
        C_INTERVAL,
        invariant_strip_polynomial,
    )
    from check_reciprocal_ferrers_lambda5_prefix20 import (
        NARROW_C_INTERVAL,
        NARROW_X_INTERVAL,
        mixed_factor,
    )
    from fast_exact_bernstein import certify_tensor_bernstein_sign


def main() -> None:
    invariant = invariant_strip_polynomial(mixed_factor())
    assert (invariant.degree(0), invariant.degree(1)) == (248, 124)
    assert len(invariant.terms()) == 5715
    certificate = certify_tensor_bernstein_sign(
        invariant, X_INTERVAL, C_INTERVAL, 1
    )
    assert (certificate.rows, certificate.columns) == (249, 125)
    print(certificate, flush=True)
    print(
        "reciprocal Ferrers Lambda_5 prefix 20 fast exact certificate: accepted",
        flush=True,
    )


def narrow_main() -> None:
    invariant = invariant_strip_polynomial(mixed_factor())
    certificate = certify_tensor_bernstein_sign(
        invariant, NARROW_X_INTERVAL, NARROW_C_INTERVAL, 1
    )
    print("narrow intervals:", NARROW_X_INTERVAL, NARROW_C_INTERVAL, flush=True)
    print(certificate, flush=True)
    print(
        "reciprocal Ferrers Lambda_5 prefix 20 narrow exact certificate: accepted",
        flush=True,
    )


if __name__ == "__main__":
    narrow_main()

"""Exact Smith-Gram experiments for fixed-node differential certificates."""

from __future__ import annotations

from functools import reduce
from math import gcd
from math import log

import sympy as sp

from two_flow_curve_quotient import (
    W,
    Z,
    invariant_derivatives,
    origin_vanishing_polynomial,
    quotient_data,
)


def macaulay(polynomials: list[sp.Poly], multiplier_degree: int) -> tuple[sp.Matrix, int]:
    max_degree = max(poly.degree() for poly in polynomials) + multiplier_degree
    columns = []
    for poly in polynomials:
        for exponent in range(multiplier_degree + 1):
            product = sp.Poly(Z**exponent * poly.as_expr(), Z)
            columns.append(
                [int(product.coeff_monomial(Z**degree)) for degree in range(max_degree + 1)]
            )
    return sp.Matrix.hstack(*(sp.Matrix(column) for column in columns)), 0


def fixed_node_data(poly: sp.Expr, K: int, multiplier_degree: int) -> dict[str, object]:
    derivatives = invariant_derivatives(poly, K - 1)
    specialized = [sp.Poly(item.subs(W, 2), Z) for item in derivatives]
    common = specialized[0]
    for item in specialized[1:]:
        common = sp.gcd(common, item)
    matrix, constant_row = macaulay(specialized, multiplier_degree)
    data = quotient_data(matrix, constant_row)
    return {"gcd_degree": common.degree(), "gcd": common.as_expr(), "quotient": data}


def origin_cases() -> None:
    for A, B, T in ((2, 2, 5), (3, 2, 7), (3, 3, 10), (4, 3, 12)):
        poly = origin_vanishing_polynomial(A, B, T, method="lll")
        height = max(abs(int(coefficient)) for _, coefficient in sp.Poly(poly, Z, W).terms())
        result = fixed_node_data(poly, T, A)
        quotient = result["quotient"]
        assert quotient is not None
        print(
            f"origin A={A} B={B} T={T} H={height} gcd={result['gcd_degree']} "
            f"index={quotient['constant_index']} logcovol={quotient['log_covolume']:.6f}"
        )


def scaling_scan() -> None:
    A, B, K = 3, 2, 4
    base = {
        (i, j): 1 + ((7 + 11 * i + 5 * j) % 17)
        for j in range(B + 1)
        for i in range(A + 1)
    }

    def value(scaled: tuple[int, int], magnitude: int) -> tuple[int, float]:
        poly = sum(
            (magnitude if (i, j) == scaled else coefficient) * Z**i * W**j
            for (i, j), coefficient in base.items()
        )
        result = fixed_node_data(poly, K, A)
        quotient = result["quotient"]
        assert quotient is not None and result["gcd_degree"] == 0
        return quotient["constant_index"], quotient["log_covolume"]

    for scaled in base:
        index4, log4 = value(scaled, 10**4)
        index6, log6 = value(scaled, 10**6)
        slope = (log6 - log4) / (2 * log(10))
        assert -1.02 < slope < -0.98
        print(
            f"scaled={scaled} index={index4}/{index6} slope={slope:.4f} "
            f"logcovol={log4:.3f}/{log6:.3f}"
        )


def nested_gcd_scan() -> None:
    A, B, K = 4, 3, 5
    roots = (0, 1, 2)
    monomials = [Z**i * W**j for j in range(B + 1) for i in range(A + 1)]

    def D(poly: sp.Expr) -> sp.Expr:
        return sp.expand(sp.diff(poly, Z) + W * sp.diff(poly, W))

    def primitive(vector: sp.Matrix) -> list[int]:
        denominator = sp.ilcm(*(entry.q for entry in vector))
        values = [int(entry * denominator) for entry in vector]
        content = reduce(gcd, (abs(value) for value in values if value))
        return [value // content for value in values]

    def constraints(contact_roots: tuple[int, ...]) -> sp.Matrix:
        rows = []
        for root in contact_roots:
            derivatives = monomials
            for k in range(K):
                if k:
                    derivatives = [D(poly) for poly in derivatives]
                rows.append([poly.subs({Z: root, W: 2}) for poly in derivatives])
        return sp.Matrix(rows) if rows else sp.zeros(0, len(monomials))

    def layer(contact_roots: tuple[int, ...], broken_root: int | None) -> sp.Expr:
        for vector in constraints(contact_roots).nullspace():
            poly = sp.expand(
                sum(value * monomial for value, monomial in zip(primitive(vector), monomials))
            )
            if broken_root is None:
                return poly
            derivatives = invariant_derivatives(poly, K - 1)
            if any(item.subs({Z: broken_root, W: 2}) for item in derivatives):
                return poly
        raise AssertionError("No layer breaks the requested contact root")

    layers = (
        layer(roots, None),
        layer((1, 2), 0),
        layer((2,), 1),
        layer((), 2),
    )
    logs = []
    for exponent in range(1, 5):
        magnitude = 10**exponent
        poly = sum(magnitude ** (3 - index) * layer_poly for index, layer_poly in enumerate(layers))
        result = fixed_node_data(poly, K, A)
        quotient = result["quotient"]
        assert quotient is not None and result["gcd_degree"] == 0
        assert quotient["constant_index"] == 2
        logs.append(quotient["log_covolume"])
        print(
            f"nested M=1e{exponent} index={quotient['constant_index']} "
            f"logcovol={quotient['log_covolume']:.6f}"
        )
    slope = (logs[-1] - logs[-2]) / log(10)
    assert abs(slope) < 1e-3
    print(f"nested final slope per log(M)={slope:.8f}")


if __name__ == "__main__":
    origin_cases()
    scaling_scan()
    nested_gcd_scan()

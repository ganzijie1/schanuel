"""Expose arithmetic factors in a two-direction packet by finite differences.

All rational packet polynomials first receive one common denominator.  The
map from grid values to forward differences at (0,0) is integral unipotent,
so it preserves the source lattice and only reveals hidden divisibility.
"""

from functools import reduce
from math import comb, gcd

import sympy as sp

from two_flow_curve_quotient import U, V, W, Z, invariant_derivatives
from two_flow_curve_quotient import origin_vanishing_polynomial


def lcm(left, right):
    return abs(left * right) // gcd(left, right) if left and right else 0


def rational_grid(poly, first, second, radius, jet_order):
    derivative = invariant_derivatives(poly, jet_order)[jet_order]
    grid = {}
    denominators = []
    for a in range(radius + 1):
        for b in range(radius + 1):
            m = a * first[0] + b * second[0]
            n = a * first[1] + b * second[1]
            expression = sp.expand(
                derivative.subs(
                    {
                        Z: m * U + n * V,
                        W: sp.Integer(2) ** m * sp.Integer(3) ** n,
                    }
                )
            )
            polynomial = sp.Poly(expression, U, V, domain=sp.QQ)
            grid[a, b] = polynomial
            denominators.extend(sp.denom(c) for c in polynomial.coeffs())
    common_denominator = reduce(lcm, (int(d) for d in denominators), 1)
    integral_grid = {
        key: sp.Poly(value.as_expr() * common_denominator, U, V, domain=sp.ZZ)
        for key, value in grid.items()
    }
    return integral_grid, common_denominator


def forward_difference(grid, r, s):
    expression = 0
    for a in range(r + 1):
        for b in range(s + 1):
            coefficient = (-1) ** (r - a + s - b) * comb(r, a) * comb(s, b)
            expression += coefficient * grid[a, b].as_expr()
    return sp.Poly(sp.expand(expression), U, V, domain=sp.ZZ)


def polynomial_content(polynomial):
    if polynomial.is_zero:
        return 0
    return reduce(gcd, (abs(int(c)) for c in polynomial.coeffs()), 0)


def audit(poly, first, second, radius, jet_orders):
    print(f"directions={first},{second} radius={radius}")
    for jet_order in jet_orders:
        grid, denominator = rational_grid(
            poly, first, second, radius, jet_order
        )
        print(f"  k={jet_order} common_denominator={denominator}")
        content_product = 1
        for total in range(2 * radius + 1):
            row = []
            for r in range(radius + 1):
                s = total - r
                if not 0 <= s <= radius:
                    continue
                difference = forward_difference(grid, r, s)
                content = polynomial_content(difference)
                if content:
                    content_product *= content
                row.append(
                    f"({r},{s}):deg={difference.total_degree()},content={content}"
                )
            if row:
                print("    " + "  ".join(row))
        print(f"    product_nonzero_contents={content_product}")


def main():
    first = (8, -5)
    second = (3, -2)
    poly = origin_vanishing_polynomial(3, 2, 7, method="lll")
    audit(poly, first, second, radius=3, jet_orders=(0, 1, 3, 6))


if __name__ == "__main__":
    main()

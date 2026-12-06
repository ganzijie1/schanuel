"""Check the integral power-Legendre polynomials and four-level symbols."""

import math

import sympy as sp


x = sp.symbols("x")


def U(k):
    return sp.Poly(sum(sp.binomial(k, j) ** 2 * x**j for j in range(k + 1)), x)


def V(k):
    return sp.Poly(
        (x - 1)
        * sum(sp.Rational(1, r) * U(r - 1).as_expr() * U(k - r).as_expr() for r in range(1, k + 1)),
        x,
    )


def main():
    parameter = (x + 1) / (x - 1)
    for k in range(1, 13):
        legendre_side = sp.cancel((x - 1) ** k * sp.legendre(k, parameter))
        assert sp.expand(legendre_side - U(k).as_expr()) == 0

    for k in range(1, 31):
        harmonic = sum(sp.Rational(1, r) for r in range(1, k + 1))
        residual = sp.Poly(V(k).as_expr() - harmonic * U(k).as_expr(), x)
        assert residual.degree() == k - 1
        assert residual.LC() == -k * (k + 1)

        denominator = 1
        for r in range(1, k + 1):
            denominator = math.lcm(denominator, r)
        integral = sp.Poly(denominator * residual.as_expr(), x)
        assert all(coefficient.q == 1 for coefficient in integral.all_coeffs())
        assert integral.LC() == -denominator * k * (k + 1)

    # The monic U-basis is integrally unitriangular.
    size = 12
    change = sp.zeros(size)
    for k in range(size):
        for j in range(k + 1):
            change[j, k] = U(k).nth(j)
    assert change.det() == 1

    # The total comparison height is subcubic.
    records = []
    for size in (20, 40, 80, 120):
        denominator = 1
        log_cost = 0.0
        for k in range(1, size + 1):
            denominator = math.lcm(denominator, k)
            log_cost += math.log(denominator * k * (k + 1))
        records.append((size, log_cost / size**3))
    assert records[-1][1] < records[0][1]

    print("M, normalized comparison log-height:", records)
    print("PASS: the power-Legendre packet has the Newton four-level initial symbol")


if __name__ == "__main__":
    main()

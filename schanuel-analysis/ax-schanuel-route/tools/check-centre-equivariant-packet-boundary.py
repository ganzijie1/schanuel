"""Audit the exact finite centre transport and the Ferrers high-window obstruction.

The first part is an identity over a polynomial ring (sampled symbolically here).
The second part is an exact rational calculation, not a modular rank test.
"""

from __future__ import annotations

from math import ceil, comb, factorial

import sympy as sp


def hasse_exponential_jet(order: int, degree: int, point, spectral):
    """e^(-spectral*t) [D^order/order!] t^degree e^(spectral*t)."""
    return sum(
        sp.Rational(comb(degree, j), factorial(order - j))
        * point ** (degree - j)
        * spectral ** (order - j)
        for j in range(min(order, degree) + 1)
    )


def check_shift_packet(max_degree: int = 6, max_order: int = 7) -> None:
    z, lam = sp.symbols("z lam", nonzero=True)
    for centre in (1, 2, 4):
        shift = centre - 1
        for order in range(max_order + 1):
            for degree in range(max_degree + 1):
                direct = lam**centre * hasse_exponential_jet(
                    order, degree, centre, z
                )
                transported = lam * lam**shift * sum(
                    comb(degree, e)
                    * shift ** (degree - e)
                    * hasse_exponential_jet(order, e, 1, z)
                    for e in range(degree + 1)
                )
                assert sp.expand(direct - transported) == 0


def stirling_second(n: int, k: int) -> int:
    return int(sp.functions.combinatorial.numbers.stirling(n, k, kind=2))


def check_radial_frame(max_order: int = 8) -> None:
    """Check (tD)^q=sum_l S(q,l)t^l D^l on monomial-exponentials."""
    t, z = sp.symbols("t z")
    for degree in range(5):
        f = t**degree * sp.exp(z * t)
        radial = f
        for q in range(max_order + 1):
            if q:
                radial = sp.expand(t * sp.diff(radial, t))
            rhs = sum(
                stirling_second(q, ell) * t**ell * sp.diff(f, t, ell)
                for ell in range(q + 1)
            )
            assert sp.simplify(radial - rhs) == 0


def central_order(degree: int) -> list[int]:
    d = degree // 2
    if degree % 2 == 0:
        return [d] + [x for j in range(1, d + 1) for x in (d - j, d + j)]
    return [x for j in range(d + 1) for x in (d - j, d + 1 + j)]


def ferrers_transport(degree: int, additive_shift=1, x_scale=1, y_scale=1):
    sigma = central_order(degree)
    rows = [
        (q, v)
        for v, s in enumerate(sigma)
        for q in range((s + 1) * (degree - s + 1))
    ]
    columns = [
        (s, k, i)
        for s in range(degree + 1)
        for k in range(s + 1)
        for i in range(degree - s + 1)
    ]
    index = {column: j for j, column in enumerate(columns)}
    size = len(rows)
    evaluation = sp.zeros(size)
    action = sp.zeros(size)
    for row, (q, v) in enumerate(rows):
        for column, (s, k, i) in enumerate(columns):
            if q >= i:
                evaluation[row, column] = (
                    s**v * factorial(q) // factorial(q - i) * k ** (q - i)
                )
    for column, (s, k, i) in enumerate(columns):
        character = x_scale ** (s - k) * y_scale**k
        for j in range(i + 1):
            action[index[(s, k, j)], column] = (
                character * comb(i, j) * additive_shift ** (i - j)
            )
    return rows, evaluation * action * evaluation.inv()


def check_high_window_obstruction() -> None:
    # D=1 has T=0, so D=2 is the first nonvacuous prescribed high window.
    rows, transport = ferrers_transport(2)
    h = ceil(2 ** (2 / 3)) + 1
    threshold = (2 + 2) ** 2 // 4 - h
    assert threshold == 1
    low = [j for j, (q, v) in enumerate(rows) if q + v < threshold]
    high = [j for j, (q, v) in enumerate(rows) if q + v >= threshold]
    assert [rows[j] for j in low] == [(0, 0)]
    escaping = [(rows[i], rows[j], transport[i, j]) for i in low for j in high
                if transport[i, j] != 0]
    assert escaping
    assert escaping[0] == ((0, 0), (1, 0), sp.Integer(1))

    # The obstruction is not an artefact of the tiny capacity range.
    rows5, transport5 = ferrers_transport(5)
    h5 = ceil(5 ** (2 / 3)) + 1
    threshold5 = (5 + 2) ** 2 // 4 - h5
    low5 = [j for j, x in enumerate(rows5) if sum(x) < threshold5]
    high5 = [j for j, x in enumerate(rows5) if sum(x) >= threshold5]
    assert any(transport5[i, j] != 0 for i in low5 for j in high5)


def main() -> None:
    check_shift_packet()
    check_radial_frame()
    check_high_window_obstruction()
    print("PASS: finite centre transport is exact; Ferrers high-window descent fails at D=2")


if __name__ == "__main__":
    main()

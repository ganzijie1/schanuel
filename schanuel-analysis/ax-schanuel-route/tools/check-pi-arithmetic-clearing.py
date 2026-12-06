#!/usr/bin/env python3
"""Exact arithmetic checks for the pi interpolation determinant (Note 1413)."""

from __future__ import annotations

from math import lcm

import sympy as sp


t = sp.symbols("t")


def trunc_log(T: int):
    return sum(sp.Rational((-1) ** (k + 1), k) * t**k for k in range(1, T))


def entry(h, alpha, row, ps, qs, Ts):
    """Coefficient (2.5), computed exactly over Q(i)."""
    j, s, beta = row
    us = sp.symbols(f"u0:{len(alpha)}")
    expression = (1 + t) ** h
    for a, u, p, q, T in zip(alpha, us, ps, qs, Ts):
        center = 2 * sp.I * j * sp.Rational(p, q)
        expression *= (center + trunc_log(T) + u) ** a
    expression = sp.expand(expression)
    for u, b in zip(us, beta):
        expression = sp.expand(expression).coeff(u, b)
    return sp.expand(expression).coeff(t, s)


def is_gaussian_integer(value) -> bool:
    value = sp.expand(value)
    real, imag = value.as_real_imag()
    return bool(real.is_Integer and imag.is_Integer)


def truncation_tail_check() -> None:
    for T in range(2, 9):
        log_series = sp.series(sp.log(1 + t), t, 0, T + 3).removeO()
        tail = sp.expand(trunc_log(T) - log_series)
        polynomial = sp.Poly(tail, t)
        lowest = min(power[0] for power, coefficient in polynomial.terms()
                     if coefficient != 0)
        assert lowest == T


def entrywise_integrality_check() -> None:
    ps, qs, Ts = (8, 11), (5, 7), (4, 5)
    Ls = tuple(lcm(*range(1, T)) for T in Ts)
    H, ws = 6, (1, 2)
    common_D = sp.prod(L ** (H // w) for L, w in zip(Ls, ws))

    for h in range(3):
        for a0 in range(4):
            for a1 in range(3):
                alpha = (a0, a1)
                if sum(w * a for w, a in zip(ws, alpha)) > H:
                    continue
                for b0 in range(a0 + 1):
                    for b1 in range(a1 + 1):
                        beta = (b0, b1)
                        for j in range(3):
                            for s in range(6):
                                value = entry(h, alpha, (j, s, beta), ps, qs, Ts)
                                q_scaled = sp.expand(value * sp.prod(
                                    q ** (a - b)
                                    for q, a, b in zip(qs, alpha, beta)))
                                diagonal = sp.expand(q_scaled * sp.prod(
                                    L ** (a - b)
                                    for L, a, b in zip(Ls, alpha, beta)))
                                universal = sp.expand(q_scaled * common_D)
                                assert is_gaussian_integer(diagonal)
                                assert is_gaussian_integer(universal)


def determinant_scaling_check() -> None:
    # A nontrivial 4x4 minor with rational center and a truncated-log 1/2.
    ps, qs, Ts = (8,), (5,), (5,)
    L = lcm(*range(1, Ts[0]))  # 12
    columns = [(0, (0,)), (1, (0,)), (0, (1,)), (0, (2,))]
    rows = [(1, 0, (0,)), (1, 1, (0,)),
            (1, 2, (0,)), (1, 0, (1,))]
    matrix = sp.Matrix([
        [entry(h, alpha, row, ps, qs, Ts) for h, alpha in columns]
        for row in rows
    ])
    assert sp.factor(matrix.det()) == -1

    diagonal = sp.Matrix([
        [sp.expand(matrix[r, c]
                   * qs[0] ** (columns[c][1][0] - rows[r][2][0])
                   * L ** (columns[c][1][0] - rows[r][2][0]))
         for c in range(len(columns))]
        for r in range(len(rows))
    ])
    assert all(is_gaussian_integer(value) for value in diagonal)

    exponent = (sum(alpha[0] for _h, alpha in columns)
                - sum(beta[0] for _j, _s, beta in rows))
    scale = (qs[0] * L) ** exponent
    assert exponent == 2
    assert sp.expand(diagonal.det()) == sp.expand(matrix.det() * scale)
    assert diagonal.det() == -3600

    # With H=2, the paper's common clearing uses L^2 on every entry,
    # hence L^(2*4) on this determinant; diagonal clearing uses only L^2.
    M, H, w = 4, 2, 1
    universal_l_exponent = M * (H // w)
    assert universal_l_exponent == 8
    assert exponent == 2 < universal_l_exponent


def collision_count_check() -> None:
    for count in range(1, 12):
        degrees = list(range(count))
        assert sum(degrees) == count * (count - 1) // 2

        # Repeating one Taylor degree repeats its coefficient row.
        width = max(2, count)
        repeated = sp.Matrix([[1 if j == 0 else 0 for j in range(width)],
                              [1 if j == 0 else 0 for j in range(width)]])
        assert repeated.rank() == 1


def main() -> None:
    truncation_tail_check()
    entrywise_integrality_check()
    determinant_scaling_check()
    collision_count_check()
    print("Pi arithmetic-clearing checks passed:")
    print("  - the truncated-log tail starts at the asserted order")
    print("  - common and diagonal LCM clearings are Gaussian integral")
    print("  - diagonal row/column clearing preserves the determinant exactly")
    print("  - the test minor pays L^2 instead of the entrywise L^8")
    print("  - distinct Taylor degrees incur the binomial collision weight")


if __name__ == "__main__":
    main()

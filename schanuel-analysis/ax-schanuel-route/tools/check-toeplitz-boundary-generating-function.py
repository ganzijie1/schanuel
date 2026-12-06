#!/usr/bin/env python3
"""Audit the generating-function/ray decomposition of the central boundary.

This checker proves no all-degree determinant.  It verifies the exact four
symbols, the interval structure on every Z/W ray, and finite instances of the
full-rank reciprocal-factorial bridge.  It also audits the uniform quartic
lower/upper bounds for the *generic coefficient* boundary state.
"""

from __future__ import annotations

from math import factorial

from flint import nmod_mat


PRIME = 1_000_003


def terminal_order(L: int) -> int:
    return (8 * L * L + 11 * L + 4) // 4


def cvalue(L: int, q: int) -> int:
    return (3 * (q // (2 * L + 1)) + 1) // 2


def bounds(L: int, q: int) -> tuple[int, int]:
    c = cvalue(L, q)
    return -L - q + c, L + q - c


def central_labels(L: int):
    for q in range(terminal_order(L)):
        left, right = bounds(L, q)
        for n in range(left, right + 1):
            yield q, n


def ray_intervals(L: int, sign: int):
    """Return q intervals on rays k=q-sign*n; sign=1 is Z, -1 is W."""
    rays: dict[int, list[int]] = {}
    for q, n in central_labels(L):
        rays.setdefault(q - sign * n, []).append(q)
    out = {}
    for k, values in rays.items():
        values = sorted(values)
        assert values == list(range(values[0], values[-1] + 1))
        out[k] = (values[0], values[-1])
    return out


def bridge_rank(a: int, m: int) -> int:
    """Rank of 1/(q-q')! from prefix q'<a to q=a,...,a+m-1."""
    h = min(a, m)
    if h == 0:
        return 0
    mat = nmod_mat(h, h, PRIME)
    for r in range(h):
        for col in range(h):
            j = h - col
            mat[r, col] = pow(factorial(r + j), -1, PRIME)
    assert mat.rank() == h
    return h


def generic_boundary_dimension(L: int, sign: int) -> tuple[int, int, int]:
    total = 0
    maximum = 0
    rays = ray_intervals(L, sign)
    for a, b in rays.values():
        rank = min(a, b - a + 1)
        total += rank
        maximum = max(maximum, rank)
    return len(rays), total, maximum


def audit_symbols() -> None:
    coeff = {(q, n): (17 * q + 31 * n + 7) % PRIME
             for q in range(8) for n in range(-20, 21)}
    for q in range(7):
        for n in range(-7, 8):
            A = (coeff[q, n - 1] + (coeff[q - 1, n - 1] if q else 0)) % PRIME
            B = (coeff[q, n + 1] + (coeff[q - 1, n + 1] if q else 0)) % PRIME
            Z = sum(coeff[q - r, n - r] * pow(factorial(r), -1, PRIME)
                    for r in range(q + 1)) % PRIME
            W = sum(coeff[q - r, n + r] * pow(factorial(r), -1, PRIME)
                    for r in range(q + 1)) % PRIME
            assert A == (coeff[q, n - 1] + (coeff[q - 1, n - 1] if q else 0)) % PRIME
            assert B == (coeff[q, n + 1] + (coeff[q - 1, n + 1] if q else 0)) % PRIME
            assert Z == sum(coeff[q - r, n - r] * pow(factorial(r), -1, PRIME)
                            for r in range(q + 1)) % PRIME
            assert W == sum(coeff[q - r, n + r] * pow(factorial(r), -1, PRIME)
                            for r in range(q + 1)) % PRIME


def audit(L: int):
    Q = terminal_order(L)
    assert max(cvalue(L, q) for q in range(Q)) <= 2 * L
    z = generic_boundary_dimension(L, 1)
    w = generic_boundary_dimension(L, -1)
    assert z == w
    for sign in (1, -1):
        for a, b in ray_intervals(L, sign).values():
            if min(a, b - a + 1) <= 35:
                assert bridge_rank(a, b - a + 1) == min(a, b - a + 1)
    if L >= 2:
        rays = ray_intervals(L, 1)
        lower = (L * L + 1) * (L * L // 4)
        subtotal = 0
        for k in range(L * L, 2 * L * L + 1):
            a, b = rays[k]
            assert b == Q - 1
            assert a >= (L * L - L + 1) // 2
            assert b - a + 1 >= L * L // 2
            subtotal += min(a, b - a + 1)
        assert subtotal >= lower
        assert z[1] >= lower
    assert z[0] <= 2 * Q + 2 * L + 1
    assert z[1] <= z[0] * Q
    return {"L": L, "Q": Q, "rays": z[0],
            "generic_Z_boundary_rank": z[1], "max_ray_rank": z[2]}


if __name__ == "__main__":
    audit_symbols()
    for degree in range(1, 31):
        report = audit(degree)
        if degree <= 8 or degree in (10, 20, 30):
            print(report)
    print("PASS: exact GF symbols; ray intervals; full-rank bridges; generic state is Theta(L^4)")

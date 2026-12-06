#!/usr/bin/env python3
"""Exact checks for Note 1959's hard-wall Pearson and ladder equations."""

from fractions import Fraction
from math import factorial


def add(p, q):
    out = [Fraction(0)] * max(len(p), len(q))
    for i, x in enumerate(p): out[i] += x
    for i, x in enumerate(q): out[i] += x
    while len(out) > 1 and out[-1] == 0: out.pop()
    return out


def scale(p, a): return [a * x for x in p]


def mul(p, q):
    out = [Fraction(0)] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q): out[i + j] += x * y
    return out


def shift(p, a):
    out = [Fraction(0)]
    for c in reversed(p):
        out = mul(out, [a, 1]); out[0] += c
    while len(out) > 1 and out[-1] == 0: out.pop()
    return out


def evaluate(p, x):
    out = Fraction(0)
    for c in reversed(p): out = out * x + c
    return out


def rho(L, s, k):
    A = L + s + 1
    return Fraction(factorial(A - k - 1), factorial(A - 1)) * Fraction(2 * L, 2 * L - k)


def inner(weights, p, q):
    return sum(weights[k] * evaluate(p, k) * evaluate(q, k) for k in range(len(weights)))


def formal_ops(L, s, degree):
    weights = [Fraction((-1) ** k) * rho(L, s, k) for k in range(L)]
    polys, norms = [], []
    for n in range(degree + 1):
        p = [Fraction(0)] * n + [Fraction(1)]
        for q, h in zip(polys, norms):
            p = add(p, scale(q, -inner(weights, p, q) / h))
        h = inner(weights, p, p)
        assert p[-1] == 1 and h
        polys.append(p); norms.append(h)
    alpha, beta = [], [Fraction(0)]
    for n, p in enumerate(polys):
        alpha.append(inner(weights, mul([0, 1], p), p) / norms[n])
        if n: beta.append(norms[n] / norms[n - 1])
    return weights, polys, norms, alpha, beta


def check_case(N):
    L, s, M, degree = 59 * N, 7 * N, 59 * N - 1, 4 * N
    weights, P, h, alpha, beta = formal_ops(L, s, degree)
    sigma = [Fraction(0), 2 * L * (L + s + 1), -(3 * L + s + 1), 1]
    eta = [-2 * L, 1 - 2 * L, 1]
    delta = evaluate(eta, M) * weights[M]

    for k in range(M):
        assert evaluate(sigma, k + 1) * weights[k + 1] == evaluate(eta, k) * weights[k]
    for d in range(2 * degree + 2):
        f = [Fraction(0)] * d + [Fraction(1)]
        assert inner(weights, eta, f) == inner(weights, sigma, shift(f, -1)) + delta * M**d

    for i in range(degree):
        for j in range(degree):
            lhs = inner(weights, eta, mul(P[i], P[j]))
            rhs = inner(weights, sigma, mul(shift(P[i], -1), shift(P[j], -1)))
            rhs += delta * evaluate(P[i], M) * evaluate(P[j], M)
            assert lhs == rhs

    for n in range(1, degree):
        residual = add(mul([0, 1], P[n]), scale(P[n + 1], -1))
        residual = add(residual, scale(P[n], -alpha[n]))
        residual = add(residual, scale(P[n - 1], -beta[n]))
        assert all(x == 0 for x in residual)
        pn, pnm1, pnp1 = evaluate(P[n], M), evaluate(P[n - 1], M), evaluate(P[n + 1], M)
        if pn and pnm1:
            r_n, r_next = pn / pnm1, pnp1 / pn
            assert r_next == M - alpha[n] - beta[n] / r_n
            q_n, q_prev = delta * pn * pn / h[n], delta * pnm1 * pnm1 / h[n - 1]
            assert q_n == q_prev * r_n * r_n / beta[n]

    assert h[0] > 0
    for n in range(1, degree + 1):
        assert beta[n] < 0
        assert (h[n] > 0) == (n % 2 == 0)
        pn = evaluate(P[n], M)
        if pn:
            qn = delta * pn * pn / h[n]
            assert (qn > 0) == ((N + n) % 2 == 0)
    print(f"N={N}: exact checks passed through n={degree}")


def main():
    for N in (1, 2): check_case(N)
    print("all exact hard-wall Laguerre--Freud checks passed")


if __name__ == "__main__": main()


#!/usr/bin/env python3
"""Exact checks for Note 1964's endpoint cone and CD/Uvarov identities."""

from fractions import Fraction
from math import factorial


def add(p, q):
    out = [Fraction(0)] * max(len(p), len(q))
    for i, value in enumerate(p):
        out[i] += value
    for i, value in enumerate(q):
        out[i] += value
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def scalar_mul(p, value):
    return [value * coefficient for coefficient in p]


def mul(p, q):
    out = [Fraction(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] += a * b
    return out


def derivative(p):
    return [Fraction(i) * p[i] for i in range(1, len(p))] or [Fraction(0)]


def evaluate(p, x):
    out = Fraction(0)
    for coefficient in reversed(p):
        out = out * x + coefficient
    return out


def rho(L, s, k):
    A = L + s + 1
    return (Fraction(factorial(A - k - 1), factorial(A - 1))
            * Fraction(2 * L, 2 * L - k))


def inner(weights, p, q):
    return sum(weights[k] * evaluate(p, k) * evaluate(q, k)
               for k in range(len(weights)))


def formal_ops(L, s, degree):
    weights = [Fraction((-1) ** k) * rho(L, s, k) for k in range(L)]
    polys, norms = [], []
    for n in range(degree + 1):
        p = [Fraction(0)] * n + [Fraction(1)]
        for old, norm in zip(polys, norms):
            p = add(p, scalar_mul(old, -inner(weights, p, old) / norm))
        norm = inner(weights, p, p)
        assert norm
        polys.append(p)
        norms.append(norm)
    alpha = [inner(weights, mul([0, 1], p), p) / norms[n]
             for n, p in enumerate(polys)]
    beta = [Fraction(0)] + [norms[n] / norms[n - 1]
                            for n in range(1, len(norms))]
    return weights, polys, norms, alpha, beta


def determinant(matrix):
    a = [row[:] for row in matrix]
    answer = Fraction(1)
    for column in range(len(a)):
        pivot = next(row for row in range(column, len(a)) if a[row][column])
        if pivot != column:
            a[column], a[pivot] = a[pivot], a[column]
            answer = -answer
        value = a[column][column]
        answer *= value
        for row in range(column + 1, len(a)):
            factor = a[row][column] / value
            for j in range(column + 1, len(a)):
                a[row][j] -= factor * a[column][j]
    return answer


def hankel(weights, order, terminal=True):
    stop = len(weights) if terminal else len(weights) - 1
    moments = [sum(weights[k] * k ** d for k in range(stop))
               for d in range(2 * order - 1)]
    return determinant([[moments[i + j] for j in range(order)]
                        for i in range(order)])


def check_case(N):
    L, s, M, degree = 59 * N, 7 * N, 59 * N - 1, 4 * N
    weights, polys, norms, alpha, beta = formal_ops(L, s, degree)
    delta = Fraction(-L * (L + 1)) * weights[M]

    # Reflection converts Note 1961's diagonal wall into alpha_k < n.
    for n in range(degree):
        alpha_y = M - alpha[n]
        assert alpha_y > M - n
        assert alpha[n] < n

    endpoint = [evaluate(p, M) for p in polys]
    r = [None] + [endpoint[n] / endpoint[n - 1]
                  for n in range(1, degree + 1)]
    q = [delta * endpoint[n] ** 2 / norms[n]
         for n in range(degree + 1)]

    for n in range(1, degree + 1):
        assert beta[n] < 0
        assert r[n] > M - n + 1
        assert (q[n] > 0) == ((N + n) % 2 == 0)
        assert beta[n] == r[n] ** 2 * q[n - 1] / q[n]

    # Kappa increments and the diagonal Christoffel--Darboux identity.
    kappa = []
    total = Fraction(0)
    for n in range(degree + 1):
        total += q[n]
        kappa.append(total)
        previous = kappa[n - 1] if n else Fraction(0)
        assert kappa[n] - previous == q[n]
    for n in range(1, degree + 1):
        cd = (evaluate(derivative(polys[n]), M) * endpoint[n - 1]
              - evaluate(derivative(polys[n - 1]), M) * endpoint[n]) / norms[n - 1]
        direct = sum(endpoint[j] ** 2 / norms[j] for j in range(n))
        assert cd == direct

    # The distinguished Uvarov mass deletes the terminal node exactly.
    t_star = Fraction(1, L * (L + 1))
    deletion_ratios = [Fraction(1)]
    for order in range(1, min(degree + 1, 5)):
        full = hankel(weights, order, terminal=True)
        deleted = hankel(weights, order, terminal=False)
        T = 1 + t_star * kappa[order - 1]
        assert T == deleted / full
        deletion_ratios.append(T)
        assert deletion_ratios[-1] - deletion_ratios[-2] == t_star * q[order - 1]

    print("N=%d: exact endpoint/CD checks passed through n=%d" % (N, degree))


if __name__ == "__main__":
    for scale_value in (1, 2):
        check_case(scale_value)
    print("Note 1964 endpoint cone and CD/Uvarov checks: PASS")

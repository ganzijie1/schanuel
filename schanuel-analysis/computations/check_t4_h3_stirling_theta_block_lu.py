from math import comb, factorial, prod

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def poly_mul(a, b):
    out = {}
    for (r, k), x in a.items():
        for (u, v), y in b.items():
            out[r + u, k + v] = out.get((r + u, k + v), 0) + x * y
    return {q: x for q, x in out.items() if x}


def poly_pow(a, n):
    out = {(0, 0): 1}
    for _ in range(n):
        out = poly_mul(out, a)
    return out


def theta(m):
    out = {(0, 1): factorial(m - 1)}
    for q in range(1, m):
        out[q, 0] = -factorial(m - 1) // factorial(q)
    return out


def scale(a, c):
    return {q: c * x for q, x in a.items() if c * x}


def add(a, b):
    out = dict(a)
    for q, x in b.items():
        out[q] = out.get(q, 0) + x
    return {q: x for q, x in out.items() if x}


def deriv_exp(h, j, r):
    if h < r:
        return 0
    return factorial(h) // factorial(h - r) * j ** (h - r)


def rank_mod(a, p):
    a = [[x % p for x in row] for row in a]
    n, m, rank = len(a), len(a[0]), 0
    for col in range(m):
        pivot = next((i for i in range(rank, n) if a[i][col]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        inv = pow(a[rank][col], -1, p)
        a[rank] = [(x * inv) % p for x in a[rank]]
        for i in range(n):
            if i != rank and a[i][col]:
                q = a[i][col]
                a[i] = [(a[i][j] - q * a[rank][j]) % p for j in range(m)]
        rank += 1
        if rank == n:
            break
    return rank


# Primitive theta recurrence.
for m in range(1, 11):
    rhs = add(scale(theta(m), m), {(m, 0): -1})
    assert rhs == theta(m + 1)
    assert theta(m).get((m - 1, 0), 0) == -1 if m > 1 else True


# Fixed-total-degree unimodular blocks, contact order, and anchor identity.
z = sp.symbols("z")
for s in range(2, 11):
    for d in range(2 * s - 1):
        lo, hi = max(0, d - s + 1), min(d, s - 1)
        w = hi - lo + 1
        transform = sp.zeros(w)
        for a in range(w):
            for q in range(a + 1):
                transform[lo + q - lo, a] = (-1) ** (a - q) * comb(a, q)
            assert factorial(d + a) % (2**a) == 0
        assert transform.det() == 1
    # y^s=sum binomial(s-1,a) W_(s,a): coefficient comparison.
    lhs = {(0, s): 1}
    rhs = {}
    for a in range(s):
        w = poly_mul({(s - 1 - a, 1): 1}, poly_pow(theta(2), a))
        rhs = add(rhs, scale(w, comb(s - 1, a)))
    assert lhs == rhs


full_snf = {}
for s in range(2, 7):
    labels = [(j, r) for j in range(s) for r in range(s - j)]
    lambdas = [j for j in range(s) for _ in range(s - j)]
    qdim = len(labels)
    A = sp.Matrix(qdim, qdim, lambda h, c: deriv_exp(h, *labels[c]))

    # Coefficients of p_h(X), low degree first: integral unit-lower row map.
    T = sp.zeros(qdim)
    coeff = [1]
    deltas = []
    for h, (j, r) in enumerate(labels):
        for u, x in enumerate(coeff):
            T[h, u] = x
        delta = factorial(r) * prod((j - i) ** (s - i) for i in range(j))
        deltas.append(delta)
        lam = lambdas[h]
        nxt = [0] * (len(coeff) + 1)
        for u, x in enumerate(coeff):
            nxt[u] -= lam * x
            nxt[u + 1] += x
        coeff = nxt
    assert T.det() == 1
    U = T * A
    assert all(U[i, j] == 0 for i in range(qdim) for j in range(i))
    assert [U[i, i] for i in range(qdim)] == deltas

    determinant_formula = prod(factorial(r) for _, r in labels)
    determinant_formula *= prod(
        (j - i) ** ((s - i) * (s - j))
        for i in range(s)
        for j in range(i + 1, s)
    )
    assert abs(int(A.det())) == determinant_formula == prod(deltas)

    D = smith_normal_form(A, domain=ZZ)
    full_snf[s] = [abs(int(D[i, i])) for i in range(qdim)]
    target = s * s // 2
    R = A[:target, :]
    DR = smith_normal_form(R, domain=ZZ)
    prefix = [abs(int(DR[i, i])) for i in range(target)]
    assert prefix == full_snf[s][:target]


# Prefix full rank at the active target, independently checked modulo primes.
for s in range(2, 16):
    labels = [(j, r) for j in range(s) for r in range(s - j)]
    target = s * s // 2
    rows = [[deriv_exp(h, j, r) for j, r in labels] for h in range(target)]
    assert rank_mod(rows, 1_000_003) == target
    assert rank_mod(rows, 1_000_033) == target
    assert len(labels) - target == (s + 1) // 2


# Fixed-level staircase closure and determinant/index formula.
for s in range(3, 10):
    for m in range(2, min(s + 1, 7)):
        cap = (s - 1) // (m - 1)
        labels = [(a, b) for a in range(cap + 1) for b in range(s - (m - 1) * a)]
        index = {lab: i for i, lab in enumerate(labels)}
        C = sp.zeros(len(labels))
        for col, (a, b) in enumerate(labels):
            p = {(b, 0): 1}
            for _ in range(a):
                p = poly_mul(p, theta(m))
            for (r, k), x in p.items():
                assert (k, r) in index
                C[index[k, r], col] = x
        exponent = sum(a * (s - (m - 1) * a) for a in range(cap + 1))
        assert abs(int(C.det())) == factorial(m - 1) ** exponent


print("STIRLING_THETA_BLOCK_LU_CHECK: PASS")
print("SMITH_PREFIX_EXACT_RANGE: s=2..6")
print("TARGET_PREFIX_MODULAR_RANK_RANGE: s=2..15")

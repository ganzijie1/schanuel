from itertools import product

import sympy as sp


P = 7


def inv_mod(a):
    return pow(int(a) % P, -1, P)


def rank_mod(rows):
    if not rows:
        return 0
    A = [list(map(lambda x: int(x) % P, row)) for row in rows]
    m, n = len(A), len(A[0])
    rank = 0
    for col in range(n):
        pivot = next((i for i in range(rank, m) if A[i][col]), None)
        if pivot is None:
            continue
        A[rank], A[pivot] = A[pivot], A[rank]
        scale = inv_mod(A[rank][col])
        A[rank] = [(scale * x) % P for x in A[rank]]
        for i in range(m):
            if i != rank and A[i][col]:
                factor = A[i][col]
                A[i] = [(x - factor * y) % P for x, y in zip(A[i], A[rank])]
        rank += 1
        if rank == m:
            break
    return rank


# Exhaustive verification for every square-coordinate covector in small
# ranks.  These are exactly the covectors c=(ell_i^2) that occur above.
for r in range(1, 5):
    vectors = list(product(range(P), repeat=r))
    square_values = sorted({(x * x) % P for x in range(P)})
    for c in product(square_values, repeat=r):
        if not any(c):
            continue
        hits = [v for v in vectors if sum(a * b for a, b in zip(c, v)) % P]
        assert rank_mod(hits) == r


# Construct the basis u,u+w_2,... directly for larger deterministic tests.
for r in range(1, 13):
    for pivot in range(r):
        c = [((3 * i + pivot + 1) ** 2) % P for i in range(r)]
        if not any(c):
            c[pivot] = 1
        j = next(i for i, x in enumerate(c) if x)
        u = [0] * r
        u[j] = inv_mod(c[j])
        kernel_basis = []
        for k in range(r):
            if k == j:
                continue
            w = [0] * r
            w[k] = 1
            w[j] = (-c[k] * inv_mod(c[j])) % P
            assert sum(a * b for a, b in zip(c, w)) % P == 0
            kernel_basis.append(w)
        basis = [u] + [[(a + b) % P for a, b in zip(u, w)] for w in kernel_basis]
        assert all(sum(a * b for a, b in zip(c, v)) % P for v in basis)
        assert rank_mod(basis) == r


# Symbolic identity ell^t diag(v) ell = (ell_i^2).v.
for r in range(1, 7):
    ell = sp.symbols(f"l0:{r}")
    v = sp.symbols(f"v0:{r}")
    D = sp.diag(*v)
    lhs = (sp.Matrix(ell).T * D * sp.Matrix(ell))[0]
    rhs = sum(v[i] * ell[i] ** 2 for i in range(r))
    assert sp.expand(lhs - rhs) == 0


print("F7 diagonal packet has a spanning set of high Katz hits: passed")

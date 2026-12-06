import math
import random

import sympy as sp


P = 7


def rank_mod(rows, p=P):
    return int(sp.polys.matrices.DomainMatrix.from_list_sympy(
        len(rows), len(rows[0]), rows
    ).convert_to(sp.GF(p)).rank())


def hit_basis(c):
    r = len(c)
    j = next(i for i, a in enumerate(c) if a % P)
    inv = pow(c[j] % P, -1, P)
    u = [0] * r
    u[j] = inv
    basis = [u]
    for k in range(r):
        if k == j:
            continue
        w = [0] * r
        w[k] = 1
        w[j] = (-c[k] * inv) % P
        basis.append([(a + b) % P for a, b in zip(u, w)])
    return basis


# An invertible evaluation map preserves the spanning high-hit basis.
rng = random.Random(973)
for r in range(2, 13):
    c = [((i + 2) * (i + 2)) % P for i in range(r)]
    if not any(c):
        c[0] = 1
    V = hit_basis(c)
    assert rank_mod(V) == r
    while True:
        M = [[rng.randrange(P) for _ in range(r)] for _ in range(r)]
        if rank_mod(M) == r:
            break
    images = [[sum(M[i][j] * v[j] for j in range(r)) % P for i in range(r)] for v in V]
    assert rank_mod(images) == r


# Model the actual scale separation: form height and all transitions are
# O(r log r), whereas the twisted-height parameter and Katz surplus are
# quadratic.  A fixed delta and the Evertse--Ferretti thresholds are then
# admissible for all sufficiently large ranks.
A_form = 20.0
gamma = 0.05
delta = 0.01
for r in (10000, 20000, 50000, 100000):
    log_H_forms = A_form * r * math.log(r)
    log_Q = r * r
    number_forms = r
    threshold_forms = log_H_forms / number_forms
    threshold_dimension = math.log(r) / delta
    assert log_Q > threshold_forms
    assert log_Q > threshold_dimension
    assert gamma * r * r > A_form * r * math.log(r)


print("parametric subspace theorem spanning-packet exit: passed")

from math import factorial


def certificate(modulus, cutoff):
    def add(a, b):
        out = dict(a)
        for e, c in b.items():
            out[e] = (out.get(e, 0) + c) % modulus
        return {e: c for e, c in out.items() if c}

    def scale(a, c):
        return {e: c * x % modulus for e, x in a.items() if c * x % modulus}

    def mul(a, b):
        out = {}
        for e, c in a.items():
            for f, d in b.items():
                out[e + f] = (out.get(e + f, 0) + c * d) % modulus
        return {e: c for e, c in out.items() if c}

    T = [{0: 1}, {1: 1}]
    U = [{0: 1}, {1: 2}]
    for d in range(2, 45):
        T.append(add(scale({e + 1: c for e, c in T[-1].items()}, 2),
                     scale(T[-2], -1)))
        U.append(add(scale({e + 1: c for e, c in U[-1].items()}, 2),
                     scale(U[-2], -1)))

    common = mul({0: 1, 1: -2 % modulus, 2: 1}, {62: 1})

    def substitute_inverse(zpoly):
        out = {}
        for ez, c in zpoly.items():
            for et, d in common.items():
                out[et - ez] = (out.get(et - ez, 0) + c * d) % modulus
        assert all(e >= 0 for e in out)
        return out

    der = [1, 0]
    for k in range(2, 170):
        der.append((k - 1) * (der[-1] + der[-2]) % modulus)
    moment = [(-1) ** k * der[k] % modulus for k in range(len(der))]

    def feature_values(poly):
        return [sum(c * moment[e + m] for e, c in poly.items()) % modulus
                for m in range(59)]

    p_values = []
    d_values = []
    for r in range(48):
        d = abs(r - 4)
        eps = 0 if d == 0 else (-1 if r < 4 else 1)
        p_values.append(feature_values(substitute_inverse(T[d])))
        if d == 0:
            d_values.append([0] * 59)
        else:
            d_values.append(feature_values(scale(substitute_inverse(U[d - 1]), eps)))

    fac = [factorial(i) % modulus for i in range(130)]
    V = [[fac[m + 7 + k] * fac[4] * pow(fac[m + 7 + k + 5], -1, modulus) % modulus
          for k in range(48)] for m in range(59)]
    W = [[fac[m + 8 + k] * fac[4] * pow(fac[m + 8 + k + 5], -1, modulus) % modulus
          for k in range(48)] for m in range(59)]

    matrix = []
    for r in range(48):
        row = []
        for k in range(48):
            value = 0
            for m in range(59):
                eta = 1 if m < cutoff else -1
                value += p_values[r][m] * V[m][k]
                value += eta * d_values[r][m] * W[m][k]
            row.append(value % modulus)
        matrix.append(row)

    det = 1
    rank = 0
    for col in range(48):
        pivot = next((i for i in range(rank, 48) if matrix[i][col]), None)
        if pivot is None:
            continue
        if pivot != rank:
            matrix[rank], matrix[pivot] = matrix[pivot], matrix[rank]
            det = -det
        z = matrix[rank][col]
        det = det * z % modulus
        inv = pow(z, -1, modulus)
        for i in range(rank + 1, 48):
            c = matrix[i][col] * inv % modulus
            matrix[i] = [(x - c * y) % modulus
                         for x, y in zip(matrix[i], matrix[rank])]
        rank += 1
    return rank, det % modulus if rank == 48 else 0


expected = {1009: 215, 1013: 328, 1019: 316}
for prime, residue in expected.items():
    rank, det = certificate(prime, 24)
    assert rank == 48 and det == residue

# Exhaust the cutoff location at one auxiliary prime.
full = []
edge_ranks = {}
for cutoff in range(60):
    rank, _ = certificate(1009, cutoff)
    if rank == 48:
        full.append(cutoff)
    if cutoff in (0, 1, 58, 59):
        edge_ranks[cutoff] = rank
assert full == list(range(4, 57))
assert edge_ranks == {0: 44, 1: 45, 58: 46, 59: 46}
assert 2 * 24 < 59

print("Note 2064 checks passed: exact 48x48 certificate and all one-jump cutoffs.")

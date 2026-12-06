from math import comb


# Polynomial dictionaries keyed by exponent tuples.
def derivative(poly, alpha):
    out = {}
    for mon, coeff in poly.items():
        if all(mon[i] >= alpha[i] for i in range(len(mon))):
            factor = 1
            new = []
            for e, a in zip(mon, alpha):
                factor *= comb(e, a)
                # comb gives e!/(a!(e-a)!); multiply by a! below.
                f = 1
                for k in range(a):
                    f *= a-k
                factor *= f
                new.append(e-a)
            key = tuple(new)
            out[key] = out.get(key, 0)+coeff*factor
    return {k: v for k, v in out.items() if v}


def degree(poly):
    return max((sum(k) for k, v in poly.items() if v), default=-1)


examples = [
    {(3, 0): 2, (1, 2): -1, (0, 1): 5, (0, 0): 7},
    {(2, 1, 0): 1, (0, 2, 1): 3, (1, 0, 0): -4, (0, 0, 0): 2},
]
for P in examples:
    d = degree(P)
    n = len(next(iter(P)))
    for i in range(n):
        alpha = tuple(1 if j == i else 0 for j in range(n))
        assert degree(derivative(P, alpha)) < d
    # All nonzero higher derivatives also have lower degree.
    for alpha in ([1]*n, [2]+[0]*(n-1)):
        DP = derivative(P, tuple(alpha))
        if DP:
            assert degree(DP) < d

# A translation symmetry is universal: P(X,Y)=(X-Y)^3.
P = {(3, 0): 1, (2, 1): -3, (1, 2): 3, (0, 3): -1}
dx, dy = derivative(P, (1, 0)), derivative(P, (0, 1))
keys = set(dx) | set(dy)
assert all(dx.get(k, 0)+dy.get(k, 0) == 0 for k in keys)

print("note2254 derivative degree drop and universal translation symmetry verified")

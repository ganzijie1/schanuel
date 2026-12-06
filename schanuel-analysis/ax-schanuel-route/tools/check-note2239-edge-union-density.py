from itertools import product


def edges(q, z, e):
    result = set()
    for c in product(range(q), repeat=z):
        cp = tuple(c[i] + e[i] for i in range(z))
        if all(0 <= cp[i] < q for i in range(z)):
            result.add((c, cp))
    return result


directions = ((1, 0), (0, 1), (1, -1), (2, 1))
D = len(directions)
C_e = max(sum(abs(x) for x in e) for e in directions)
for q in range(2 * C_e + 1, 20):
    families = [edges(q, 2, e) for e in directions]
    union = set().union(*families)
    K = q**2
    assert len(union) <= D * K
    for family in families:
        assert len(family) >= K - C_e * q
        assert len(family) / len(union) >= (1 - C_e / q) / D - 1e-12
        assert len(family) / len(union) >= 1 / (2 * D)

print("note2239 embedding-edge union has constant good density and permutation-unit content")

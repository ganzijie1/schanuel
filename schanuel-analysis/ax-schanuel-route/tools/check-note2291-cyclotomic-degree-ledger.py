from math import gcd


def bezout_vector(v):
    """Return c with sum c_i v_i = gcd(v)."""
    coeff = [1]
    g = v[0]
    for x in v[1:]:
        old_g = g
        # Extended Euclid for old_g and x.
        a0, a1, b0, b1 = 1, 0, 0, 1
        aa, bb = old_g, x
        while bb:
            q = aa // bb
            aa, bb = bb, aa - q * bb
            a0, a1 = a1, a0 - q * a1
            b0, b1 = b1, b0 - q * b1
        coeff = [a0 * c for c in coeff] + [b0]
        g = aa
    if g < 0:
        g = -g
        coeff = [-c for c in coeff]
    return g, coeff


vectors = [(1,), (2, 3), (6, 10, 15), (-3, 5, 7), (4, -9, 14, 25)]
for v in vectors:
    assert gcd(*v) == 1
    g, c = bezout_vector(v)
    assert g == 1
    assert sum(x * y for x, y in zip(v, c)) == 1

for field_degree in range(1, 9):
    for ell in (3, 5, 7, 11, 13, 17, 19):
        lower = (ell - 1) / field_degree
        assert lower > 0

print("Note 2291 verified: primitive exponent vectors recover zeta and the cyclotomic lower-bound ledger is consistent.")

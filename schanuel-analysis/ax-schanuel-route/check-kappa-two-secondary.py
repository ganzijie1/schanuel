from math import comb


def residue_pair_count(n: int, t: int) -> int:
    counts = [0] * t
    for i in range(n):
        counts[i % t] += 1
    return sum(comb(value, 2) for value in counts)


def closed_pair_count(n: int, t: int) -> int:
    # The convention 1 <= r <= t avoids a separate divisible case.
    q, r0 = divmod(n - 1, t)
    r = r0 + 1
    return q * n - t * q * (q + 1) // 2


def doubled_expanded_numerator(n: int, t: int) -> int:
    """Return 2*t*E using the expanded formula from Note 463."""
    _, r0 = divmod(n - 1, t)
    r = r0 + 1
    return n * n - n * t + r * (t - r)


for n in range(1, 101):
    for t in range(1, 101):
        direct = residue_pair_count(n, t)
        closed = closed_pair_count(n, t)
        assert direct == closed, (n, t, direct, closed)
        assert 2 * t * direct == doubled_expanded_numerator(n, t)

print("verified Note 463 pair-count identities for 1 <= n,t <= 100")

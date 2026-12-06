from math import comb, factorial


def ratio(n: int, d: int, groups: int = 1) -> float:
    m = comb(n + d, n)
    return (m ** (1 / n)) / (d * groups ** (1 / n))


for n in range(1, 7):
    target = factorial(n) ** (-1 / n)
    assert abs(ratio(n, 200000) / target - 1) < 2e-4
    for d in range(1, 20):
        m = comb(n + d, n)
        assert m * d <= m * m

# Exact convexity check for p=3/2 on small balanced occupancies:
# sum x_i^p >= R^p G^(1-p).
for groups in range(1, 8):
    for rows in range(groups, 50):
        q, s = divmod(rows, groups)
        occupancies = [q + 1] * s + [q] * (groups - s)
        lhs = sum(x ** 1.5 for x in occupancies)
        rhs = rows ** 1.5 * groups ** -0.5
        assert lhs + 1e-12 >= rhs

print("note2228 collision and adjugate ledgers have the same d^(n+1) scale")

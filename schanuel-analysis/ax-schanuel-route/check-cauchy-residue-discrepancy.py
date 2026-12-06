from itertools import permutations


def vp(value: int, p: int) -> int:
    value = abs(value)
    if value == 0:
        raise ValueError("valuation of zero")
    result = 0
    while value % p == 0:
        value //= p
        result += 1
    return result


def cauchy_valuation(xs, ys, chi, p):
    rows = sum(vp(xs[j] - xs[i], p) for i in range(len(xs)) for j in range(i + 1, len(xs)))
    cols = sum(vp(ys[j] - ys[i], p) for i in range(len(ys)) for j in range(i + 1, len(ys)))
    den = sum(vp(x + y - chi, p) for x in xs for y in ys)
    return rows + cols - den


def layer_sum(xs, ys, chi, p):
    bound = max(
        [vp(x - y, p) for i, x in enumerate(xs) for y in xs[i + 1 :]]
        + [vp(x - y, p) for i, x in enumerate(ys) for y in ys[i + 1 :]]
        + [vp(x + y - chi, p) for x in xs for y in ys]
    )
    total = 0
    n = len(xs)
    for level in range(1, bound + 1):
        modulus = p**level
        rows = [0] * modulus
        cols = [0] * modulus
        for x in xs:
            rows[x % modulus] += 1
        for y in ys:
            cols[y % modulus] += 1
        residue = chi % modulus
        square = sum((rows[u] - cols[(residue - u) % modulus]) ** 2 for u in range(modulus))
        assert square % 2 == 0
        total += square // 2 - n
    return total


def matching_formula(n, q, residue):
    counts = [sum(i % q == u for i in range(n)) for u in range(q)]
    return sum(min(counts[u], counts[(residue - u) % q]) for u in range(q))


for p in (2, 3, 5):
    for n in range(2, 7):
        xs = list(range(n))
        ys = list(range(1, n + 1))
        chi = n - 1 + p ** (n + 2)
        assert cauchy_valuation(xs, ys, chi, p) == layer_sum(xs, ys, chi, p)

        for q in range(2, 2 * n + 2):
            for residue in range(q):
                brute = max(
                    sum((i + perm[i] - residue) % q == 0 for i in range(n))
                    for perm in permutations(range(n))
                )
                assert brute == matching_formula(n, q, residue)

print("verified Cauchy layer identity and congruence matching formula")

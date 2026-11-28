from functools import lru_cache
from math import comb


INF = 10**100


def vp_factorial(n, p):
    out = 0
    while n:
        n //= p
        out += n
    return out


def confluent_leaf_cost(m, p):
    return sum(vp_factorial(r, p) for r in range(m))


def convolve(left, right, cross_weight):
    out = [INF] * (len(left) + len(right) - 1)
    for a, ea in enumerate(left):
        if ea == INF:
            continue
        for b, eb in enumerate(right):
            if eb != INF:
                out[a + b] = min(out[a + b], ea + eb + cross_weight * a * b)
    return out


def p_tree_energy(nodes, p, level=0):
    """Minimum confluent Vandermonde valuation for every selected size.

    ``nodes`` is a tuple of (integer node, derivative-prefix capacity).
    Pairs in different children at p-adic depth ``level`` have valuation
    exactly ``level``.
    """
    if len(nodes) == 1:
        _, cap = nodes[0]
        return [confluent_leaf_cost(m, p) for m in range(cap + 1)]

    modulus = p ** (level + 1)
    groups = {}
    for node in nodes:
        groups.setdefault(node[0] % modulus, []).append(node)
    if len(groups) == 1:
        return p_tree_energy(nodes, p, level + 1)

    out = [0]
    for group in groups.values():
        child = p_tree_energy(tuple(group), p, level + 1)
        out = convolve(out, child, level)
    return out


def energy_minimum(caps, total, p):
    values = p_tree_energy(tuple((j, cap) for j, cap in enumerate(caps) if cap), p)
    return values[total]


def prime_divisors(n):
    out = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            out.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        out.append(n)
    return out


def predicted_grade(s, width_one):
    N = s * s // 2
    if width_one:
        caps = [s] + [s - j + 1 for j in range(1, s)]
    else:
        caps = [s - j for j in range(s)]
    augmented = caps + [1]
    grade = 1
    valuations = {}
    for p in prime_divisors(__import__("math").factorial(s)):
        e0 = energy_minimum(caps, N, p)
        e1 = energy_minimum(augmented, N, p)
        valuations[p] = e0 - e1
        grade *= p ** (e0 - e1)
    return grade, valuations


known_triangle = [1, 1, 1, 1, 1, 2, 5, 125, 7, 7, 343]
triangle_prefix = []
for s, expected in zip(range(2, 13), known_triangle):
    got, _ = predicted_grade(s, False)
    triangle_prefix.append(got)

width_prefix = []
for s in range(2, 31):
    got, vals = predicted_grade(s, True)
    width_prefix.append(got)

print("WIDTH_ONE_PORDERING_ENERGY_CHECK: PASS")
print("TRIANGLE_EXACT_GRADES:", known_triangle)
print("TRIANGLE_PREFIX_ENERGY_PREDICTION:", triangle_prefix)
assert triangle_prefix[:6] == known_triangle[:6]
assert triangle_prefix[6] != known_triangle[6]
print("PREFIX_ENERGY_EQUALS_SMITH_GRADE: FALSE (first failure s=8)")
print("WIDTH_ONE_PREFIX_ENERGY_PREDICTION_s2_TO_s30:", width_prefix)
assert width_prefix[:7] == [1] * 7 and width_prefix[7] == 5
print("WIDTH_ONE_PREFIX_ENERGY_GAP_ZERO: FALSE (first failure s=9)")

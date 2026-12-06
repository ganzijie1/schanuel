from math import log


def valuation(n, p):
    value = 0
    while n % p == 0:
        value += 1
        n //= p
    return value


def primes(limit):
    out = []
    for n in range(2, limit + 1):
        if all(n % d for d in range(2, int(n**0.5) + 1)):
            out.append(n)
    return out


# The normalized formal surplus of (Y^(p-1)-1)^T is maximal at p=5.
ratios = {p: log(p / 2) / (p - 1) for p in primes(1000)}
best = max(ratios, key=ratios.get)
assert best == 5
print(f"best powered-Fermat prime: p={best}, surplus/degree={ratios[best]:.12f}")


# Exact defect-one toy coefficients and the LTE valuation formula.
for p, a in ((3, 2), (5, 2), (5, 3), (7, 2)):
    base_v = valuation(pow(a, p - 1) - 1, p)
    for s in range(1, 4):
        t = p**s
        n = t * (p - 1)
        raw = pow(a, n) - 1
        assert valuation(raw, p) == base_v + s
        coefficient_v = n * valuation(raw, p)
        coefficient_log = n * log(raw)
        assert coefficient_log >= coefficient_v * log(p)

        powered_base = pow(a, p - 1) - 1
        powered_v = n * t * valuation(powered_base, p)
        powered_log = n * t * log(powered_base)
        assert powered_log >= powered_v * log(p)

print("content floor, LTE growth, and powered-Fermat balance: all checks passed")

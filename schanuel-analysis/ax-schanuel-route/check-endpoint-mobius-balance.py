import math
from math import gcd


def agm(a: float, b: float) -> float:
    for _ in range(20):
        a, b = (a + b) / 2, math.sqrt(a * b)
    return a


elliptic_k = math.pi / (2 * agm(1.0, math.sqrt(0.5)))
r_big = 12 * elliptic_k**2 / math.pi

for lam in range(1, 1001):
    denominator_base = 15 // (gcd(3, lam) * gcd(5, lam))
    assert lam * denominator_base >= 15
    assert r_big / lam < denominator_base

assert (15 - 1 + 15 // 3, 15 - 1 - 15 // 3) == (19, 9)
assert (15 - 1 + 15 // 5, 15 - 1 - 15 // 5) == (17, 11)

print(f"R_big = {r_big:.16f}")
print(f"R_big / 15 = {r_big / 15:.16f}")
print(f"15 / R_big = {15 / r_big:.16f}")
print("integer endpoint-fixing normalizations checked through lambda=1000")


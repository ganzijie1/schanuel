import math
import random

import sympy as sp


def vp(n, p=7):
    n = abs(int(n))
    value = 0
    while n and n % p == 0:
        n //= p
        value += 1
    return value


def vp_factorial(n, p=7):
    value = 0
    while n:
        n //= p
        value += n
    return value


rng = random.Random(974)


for r in range(1, 11):
    d = [7**i * math.factorial(i) for i in range(r)]
    D = sp.diag(*d)
    while True:
        G = sp.Matrix([[rng.randrange(-4, 5) for _ in range(r)] for _ in range(r)])
        if G.det() != 0:
            break
    K = D * G * D
    good = []
    for t in range(r * r + r + 1):
        v = sp.Matrix([t**j for j in range(r)])
        linear_values = G * D * v
        if all(value != 0 for value in linear_values):
            good.append(t)
            image = K * v
            for i, value in enumerate(image):
                assert value != 0
                assert vp(value) >= vp(d[i])
            assert sum(vp(value) for value in image) >= sum(vp(x) for x in d)
    assert len(good) >= r
    chosen = good[:r]
    V = sp.Matrix([[t**j for t in chosen] for j in range(r)])
    assert V.det() != 0


for r in range(2, 2000):
    E = sum(i + vp_factorial(i) for i in range(r))
    k = r * (r - 1) + 2 * sum(vp_factorial(i) for i in range(1, r))
    assert 2 * E == k

for r in (1000, 2000, 5000):
    E = sum(i + vp_factorial(i) for i in range(r))
    ratio = E / (r * r)
    assert abs(ratio - 7 / 12) < 0.02


print("Newton-row packet retains quadratic Katz depth on a spanning basis: passed")

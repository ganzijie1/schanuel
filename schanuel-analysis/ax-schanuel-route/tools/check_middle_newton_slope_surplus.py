import math


def vp_factorial(n, p=7):
    value = 0
    while n:
        n //= p
        value += n
    return value


def slopes(r):
    return [i + vp_factorial(i) for i in range(r)]


for r in range(2, 500):
    e = slopes(r)
    total = sum(e)
    surplus = [sum(e[r-k:]) - k * total / r for k in range(1, r + 1)]
    assert surplus[-1] == 0
    assert surplus[0] <= 2 * r
    maximum = max(surplus)
    maximizing_k = 1 + surplus.index(maximum)
    assert abs(maximizing_k - r / 2) <= 2 + math.log(r, 7)


for r in (1000, 2000, 5000, 10000):
    e = slopes(r)
    total = sum(e)
    k = r // 2
    middle = sum(e[r-k:]) - k * total / r
    assert abs(middle / (r * r) - 7 / 48) < 0.01


print("middle Newton slope is the quadratic adelic surplus: passed")

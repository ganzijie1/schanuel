"""Exact complete p=7 ordering depth for the row-and-column moment determinant."""
import math


def vp(n, p):
    result = 0
    while n and n % p == 0:
        result += 1
        n //= p
    return result


for n in range(1, 80):
    by_levels = 0
    step = 1
    while step < n:
        counts = [0] * step
        for j in range(n):
            counts[j % step] += 1
        by_levels += 2 * sum(c * (c - 1) // 2 for c in counts)
        step *= 7

    superfactorial_valuation = sum(vp(math.factorial(j), 7) for j in range(1, n))
    closed = n * (n - 1) + 2 * superfactorial_valuation
    assert by_levels == closed

print("complete p=7 ordering depth equals first page plus twice the superfactorial valuation: passed")

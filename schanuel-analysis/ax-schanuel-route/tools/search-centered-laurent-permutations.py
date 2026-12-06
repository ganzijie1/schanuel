from fractions import Fraction
from math import gcd, lcm, log
import random
import numpy as np


def moment(base, k):
    if k > 0:
        return Fraction(base**k - 1, k * base**k)
    if k < 0:
        return Fraction(base**(-k) - 1, -k)
    raise ValueError("off-diagonal moment expected")


def centered_permutation(n, rng):
    assert n % 2 == 0
    half = n // 2
    pairs = list(range(half))
    rng.shuffle(pairs)
    out = [None] * n
    for i, pair in enumerate(pairs):
        low, high = pair, n - 1 - pair
        if rng.randrange(2):
            low, high = high, low
        out[i] = low
        out[n - 1 - i] = high
    return tuple(out)


def metrics(perm, offdiag):
    n = len(perm)
    matrix = np.empty((n, n), dtype=float)
    column_lcms = [1] * n
    c_value = log(2) * log(3)
    for i in range(n):
        for j in range(n):
            if i == j:
                matrix[i, j] = c_value
            else:
                value = offdiag[(i - j, perm[i] - perm[j])]
                matrix[i, j] = float(value)
                column_lcms[j] = lcm(column_lcms[j], value.denominator)
    sign, logabs = np.linalg.slogdet(matrix)
    if sign == 0:
        return float("inf"), float("inf"), float("inf")
    decay = logabs / (n * n)
    clearing = sum(log(x) for x in column_lcms) / (n * n)
    return decay + clearing, decay, clearing


rng = random.Random(2298)
budgets = {6: 48, 8: 384, 10: 1200, 12: 900, 14: 400}
for n, trials in budgets.items():
    offdiag = {
        (a, b): moment(2, a) * moment(3, b)
        for a in range(-(n - 1), n)
        for b in range(-(n - 1), n)
        if a and b
    }
    candidates = {tuple(range(n)), tuple(reversed(range(n)))}
    while len(candidates) < trials:
        candidates.add(centered_permutation(n, rng))
    scored = sorted((metrics(p, offdiag), p) for p in candidates)
    print(f"n={n} tested={len(candidates)}")
    for score, permutation in scored[:5]:
        net, decay, clearing = score
        print(f"  net={net:+.6f} decay={decay:+.6f} clear={clearing:+.6f} perm={permutation}")

import random

import sympy as sp


rng = random.Random(980)


def vp(n, p):
    n = abs(int(n))
    if n == 0:
        return 10**9
    value = 0
    while n % p == 0:
        n //= p
        value += 1
    return value


for n in range(2, 9):
    for _ in range(20):
        while True:
            L = sp.Matrix([[rng.randrange(-5, 6) for _ in range(n)] for _ in range(n)])
            X = sp.Matrix([[rng.randrange(-5, 6) for _ in range(n)] for _ in range(n)])
            if L.det() and X.det():
                break
        values = L * X
        # Archimedean Hadamard/max-column form.
        column_max_product = 1
        for j in range(n):
            column_max_product *= max(abs(values[i, j]) for i in range(n))
        assert n ** (sp.Rational(n, 2)) * column_max_product >= abs(values.det())
        # Nonarchimedean max norm means the minimum coordinate valuation.
        for p in (2, 3, 5, 7):
            lhs_valuation = sum(min(vp(values[i, j], p) for i in range(n)) for j in range(n))
            rhs_valuation = vp(values.det(), p)
            assert lhs_valuation <= rhs_valuation


print("fixed-form spanning determinant obstruction: passed")

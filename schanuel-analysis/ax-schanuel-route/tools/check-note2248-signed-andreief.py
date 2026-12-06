from fractions import Fraction
from itertools import combinations
from math import factorial


def det(a):
    a = [row[:] for row in a]
    out = Fraction(1)
    for j in range(len(a)):
        p = next((i for i in range(j, len(a)) if a[i][j]), None)
        if p is None:
            return Fraction(0)
        if p != j:
            a[j], a[p] = a[p], a[j]
            out = -out
        pivot = a[j][j]
        out *= pivot
        for k in range(j, len(a)):
            a[j][k] /= pivot
        for i in range(j + 1, len(a)):
            c = a[i][j]
            for k in range(j, len(a)):
                a[i][k] -= c * a[j][k]
    return out


# Finite signed atomic measures test the exact moment determinant and bound.
measures = [
    [(Fraction(1, 5), Fraction(2)), (Fraction(1, 2), Fraction(-1))],
    [(Fraction(1, 4), Fraction(-3)), (Fraction(2, 3), Fraction(2)),
     (Fraction(1, 2), Fraction(1))],
]
for atoms in measures:
    rstar = max(x for x, _ in atoms)
    tv = sum(abs(w) for _, w in atoms)
    moment = lambda q: sum(w * x**q for x, w in atoms)
    for m in range(1, 5):
        for q0 in (0, 2, 5):
            for js in combinations(range(0, m + 3), m):
                H = [[moment(q0 + i + js[j]) for j in range(m)]
                     for i in range(m)]
                exponent = m*q0 + m*(m - 1)//2 + sum(js)
                bound = factorial(m) * tv**m * rstar**exponent
                assert abs(det(H)) <= bound

# Consecutive columns have the claimed exponent m*q0+m(m-1).
for m in range(1, 20):
    js = list(range(m))
    assert m*(m - 1)//2 + sum(js) == m*(m - 1)

print("note2248 signed Andreief every-selection quadratic bound verified")

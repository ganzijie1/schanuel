from fractions import Fraction
from math import comb, factorial


def determinant(a):
    a = [[Fraction(x) for x in row] for row in a]
    out = Fraction(1)
    for i in range(len(a)):
        pivot = next(j for j in range(i, len(a)) if a[j][i])
        if pivot != i:
            a[i], a[pivot] = a[pivot], a[i]
            out = -out
        q = a[i][i]
        out *= q
        for k in range(i, len(a)):
            a[i][k] /= q
        for j in range(i + 1, len(a)):
            q = a[j][i]
            for k in range(i, len(a)):
                a[j][k] -= q * a[i][k]
    return out


def finite_differences(values):
    row = list(values)
    ans = []
    while row:
        ans.append(row[0])
        row = [row[i + 1] - row[i] for i in range(len(row) - 1)]
    return ans


for degree in range(0, 13):
    pascal = [[comb(k, j) if j <= k else 0 for j in range(degree + 1)]
              for k in range(degree + 1)]
    vandermonde = [[k ** j for j in range(degree + 1)]
                   for k in range(degree + 1)]
    assert determinant(pascal) == 1
    assert determinant(vandermonde) == factorial(degree) * (
        1 if degree == 0 else determinant(
            [[k ** j for j in range(degree)] for k in range(degree)]
        )
    )

    # Test Newton reconstruction on several exact integer polynomials.
    for shift in range(-3, 4):
        values = [sum((j + 1) * (k + shift) ** j
                      for j in range(degree + 1))
                  for k in range(degree + 1)]
        delta = finite_differences(values)
        rebuilt = [sum(comb(k, j) * delta[j] for j in range(k + 1))
                   for k in range(degree + 1)]
        assert rebuilt == values

print("Note 2285 verified: Pascal determinant 1 and exact Newton/deck reconstruction through D=12.")

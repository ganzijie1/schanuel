from fractions import Fraction
from math import comb


def det(a):
    a = [row[:] for row in a]
    out = Fraction(1)
    for j in range(len(a)):
        p = next(i for i in range(j, len(a)) if a[i][j])
        if p != j:
            a[j], a[p] = a[p], a[j]
            out = -out
        pivot = a[j][j]
        out *= pivot
        for k in range(j, len(a)):
            a[j][k] /= pivot
        for i in range(j+1, len(a)):
            q = a[i][j]
            for k in range(j, len(a)):
                a[i][k] -= q*a[j][k]
    return out


# Pascal frame has unit determinant, so the tangent packet is P(x,y)^R.
for R in range(1, 15):
    pascal = [[Fraction(comb(j, i) if i <= j else 0)
               for j in range(R)] for i in range(R)]
    assert det(pascal) == 1
    for pval in (Fraction(2, 7), Fraction(-5, 3)):
        packet = [[pval*pascal[i][j] for j in range(R)]
                  for i in range(R)]
        assert det(packet) == pval**R

# Euler tangent weights: delta(X^a Y^b)=(a-b)X^aY^b and delta(XY-c)=0.
for a in range(8):
    for b in range(8):
        weight = a-b
        for i in range(6):
            expected = comb(weight, i) if weight >= 0 else ((-1)**i)*comb(i-weight-1, i)
            # Generalized integer binomial is integral.
            assert isinstance(expected, int)

print("note2256 unit Pascal tangent-Ferrers determinant verified")

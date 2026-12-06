from itertools import combinations
from math import comb, gcd


def det_int(a):
    # Bareiss exact determinant.
    a = [row[:] for row in a]
    n = len(a)
    sign, prev = 1, 1
    for k in range(n-1):
        p = next((i for i in range(k, n) if a[i][k]), None)
        if p is None:
            return 0
        if p != k:
            a[k], a[p] = a[p], a[k]
            sign = -sign
        pivot = a[k][k]
        for i in range(k+1, n):
            for j in range(k+1, n):
                a[i][j] = (a[i][j]*pivot-a[i][k]*a[k][j])//prev
        prev = pivot
    return sign*(a[0][0] if n == 1 else a[-1][-1])


def conv(m, s, a, b):
    C = [[0]*m for _ in range(m+s)]
    for j in range(m):
        for l in range(s+1):
            C[j+l][j] = (-1)**l * comb(s, l) * a**(s-l) * b**l
    return C


for m in range(1, 6):
    for s in range(0, 5):
        for a, b in ((2, 3), (4, 6), (6, 15), (0, 5), (7, 0)):
            if a == b == 0:
                continue
            C = conv(m, s, a, b)
            content = 0
            for rows in combinations(range(m+s), m):
                minor = [[C[i][j] for j in range(m)] for i in rows]
                content = gcd(content, abs(det_int(minor)))
            assert content == gcd(abs(a), abs(b))**(s*m)

print("note2251 endpoint convolution maximal-minor Smith content verified")

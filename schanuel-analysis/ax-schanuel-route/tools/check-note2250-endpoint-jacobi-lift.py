from fractions import Fraction
from math import factorial, lgamma, log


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
        for i in range(j + 1, len(a)):
            c0 = a[i][j]
            for k in range(j, len(a)):
                a[i][k] -= c0 * a[j][k]
    return out


def closed(m, n, s, R):
    ans = R ** (m * (n + s + m))
    for j in range(m):
        ans *= Fraction(factorial(j) * factorial(n+j) * factorial(s+j),
                        factorial(n+s+m+j))
    return ans


# Exact beta moments and Selberg determinant formula.
for R in (Fraction(1, 2), Fraction(2, 3)):
    for m in range(1, 6):
        for n in (0, 2, 5):
            for s in (0, 1, 3):
                H = []
                for i in range(m):
                    row = []
                    for j in range(m):
                        q = n+i+j
                        row.append(R ** (q+s+1)
                                   * Fraction(factorial(q)*factorial(s),
                                              factorial(q+s+1)))
                    H.append(row)
                assert det(H) == closed(m, n, s, R)

# (R-E)^s identity on the Hilbert moments.
for R in (Fraction(1, 3), Fraction(3, 4)):
    for q in range(8):
        for s in range(6):
            lhs = sum((-1)**l * Fraction(factorial(s), factorial(l)*factorial(s-l))
                      * R**(s-l) * (R**(q+l+1) / (q+l+1))
                      for l in range(s+1))
            rhs = R**(q+s+1) * Fraction(factorial(q)*factorial(s),
                                         factorial(q+s+1))
            assert lhs == rhs

# Exact factorial ratio converges to the double-integral constant.
lam, c, R = 0.7, 0.6, 0.55
grid = 1200
integral = 0.0
for ix in range(grid):
    x = (ix + 0.5) / grid
    for iy in range(int(c*grid)):
        y = (iy + 0.5) / grid
        integral += log((x+y)/(lam+1+x+y)) / (grid*grid)
limit = c*log(R) + integral
for m in (100, 300, 1000):
    n, s = int(lam*m), int(c*m)
    lr = m*s*log(R)
    for j in range(m):
        lr += (lgamma(s+j+1)-lgamma(j+1)
               +lgamma(n+m+j+1)-lgamma(n+s+m+j+1))
    if m == 1000:
        assert abs(lr/m**2 - limit) < 0.01
assert limit < 0

print("note2250 endpoint difference identity and Jacobi-Selberg gain verified")

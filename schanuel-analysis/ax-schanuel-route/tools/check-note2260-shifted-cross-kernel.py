from fractions import Fraction


RS = (Fraction(1, 3), Fraction(2, 3), Fraction(1, 2))


def harmonic(r, m):
    return sum(r**ell/Fraction(ell) for ell in range(1, m+1))


def jrat(r, i, j):
    if i == j:
        return -sum(r**ell/Fraction(ell**2) for ell in range(1, i+1))
    d = j-i
    return (-harmonic(r, i)+r**(-d)*harmonic(r, j))/d


def q(r, d):
    return 1-r**(-d)


def kernel(i, j):
    if i == j:
        return Fraction(0)
    d = j-i
    r1, r2, r4 = RS
    return (q(r2, d)*q(r4, d)*jrat(r1, i, j)
            -q(r1, d)*q(r4, d)*jrat(r2, i, j)
            +q(r1, d)*q(r2, d)*jrat(r4, i, j))


def det(a):
    a = [row[:] for row in a]
    out = Fraction(1)
    for col in range(len(a)):
        pivot_row = next((row for row in range(col, len(a))
                          if a[row][col]), None)
        if pivot_row is None:
            return Fraction(0)
        if pivot_row != col:
            a[col], a[pivot_row] = a[pivot_row], a[col]
            out = -out
        pivot = a[col][col]
        out *= pivot
        for k in range(col, len(a)):
            a[col][k] /= pivot
        for row in range(col+1, len(a)):
            c = a[row][col]
            for k in range(col, len(a)):
                a[row][k] -= c*a[col][k]
    return out


zero_blocks = []
tested = 0
for n in range(2, 9):
    for a in range(9):
        for b in range(9):
            value = det([[kernel(a+i, b+j) for j in range(n)]
                         for i in range(n)])
            tested += 1
            if value == 0:
                zero_blocks.append((n, a, b))

print(f"tested={tested}; zero_blocks={len(zero_blocks)}")
print("zeros:", zero_blocks[:40])

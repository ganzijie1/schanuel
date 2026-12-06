from fractions import Fraction


rs = [Fraction(1, 3), Fraction(2, 3), Fraction(-1, 2), Fraction(1, 2)]


def harmonic(r, m, power=1):
    return sum(r**l/Fraction(l**power) for l in range(1, m+1))


def jrat(r, i, j):
    if i == j:
        return -harmonic(r, i, 2)
    d = j-i
    return (-harmonic(r, i)+r**(-d)*harmonic(r, j))/d


def q(r, d):
    return 1-r**(-d)


def kernel(i, j):
    if i == j:
        return Fraction(0)
    d = j-i
    r1, r2, _, r4 = rs
    return (q(r2, d)*q(r4, d)*jrat(r1, i, j)
            -q(r1, d)*q(r4, d)*jrat(r2, i, j)
            +q(r1, d)*q(r2, d)*jrat(r4, i, j))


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
        for i in range(j+1, len(a)):
            c = a[i][j]
            for k in range(j, len(a)):
                a[i][k] -= c*a[j][k]
    return out


# Exact reversal/symmetrization and nonvanishing through order 18.
for i in range(18):
    for j in range(18):
        assert kernel(i, j) == Fraction(9)**(j-i)*kernel(j, i)

for n in range(2, 19):
    K = [[kernel(i, j) for j in range(n)] for i in range(n)]
    assert det(K) != 0

print("note2259 rational cross-kernel symmetry and exact nonvanishing through 18 verified")

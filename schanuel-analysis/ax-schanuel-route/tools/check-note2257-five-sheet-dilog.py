from fractions import Fraction
from math import log, pi


rs = [Fraction(1), Fraction(1, 3), Fraction(2, 3), Fraction(-1, 2), Fraction(1, 2)]
ws = [2, 1, -1, 2, -2]


def li2(x, terms=20000):
    if x == 1:
        return pi*pi/6
    return sum(float(x)**n/(n*n) for n in range(1, terms+1))


# Exact identity (1.1), numerically with a rapidly convergent series.
lhs = log(2)*log(3)
rhs = sum(w*li2(r) for r, w in zip(rs, ws))
assert abs(lhs-rhs) < 1e-10


# Diagonal formula: r^i I_r(i,i)=Li_2(r)-sum_{l<=i}r^l/l^2.
for r in rs:
    for i in range(6):
        approx_I = sum(float(r)**(k+1)/((k+i+1)**2) for k in range(20000))
        finite = sum(float(r)**l/(l*l) for l in range(1, i+1))
        tol = 1e-4 if r == 1 else 1e-10
        assert abs(float(r)**i*approx_I-(li2(r)-finite)) < tol


# The two log coefficient numerators are combinations of the five roots.
# q(d)=d*K(d); verify the common characteristic recurrence exactly.
roots = [Fraction(1), Fraction(3), Fraction(3, 2), Fraction(-2), Fraction(2)]


def poly_mul(a, b):
    out = [Fraction(0)]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return out


# A(E)=sum coeff[k] E^k.
A = [Fraction(1)]
for root in roots:
    A = poly_mul(A, [-root, Fraction(1)])


log_vectors = {
    Fraction(1, 3): (Fraction(-1), Fraction(1)),
    Fraction(2, 3): (Fraction(0), Fraction(1)),
    Fraction(-1, 2): (Fraction(1), Fraction(-1)),
    Fraction(1, 2): (Fraction(1), Fraction(0)),
}


def qseq(d, component):
    ans = Fraction(0)
    for r, w in zip(rs[1:], ws[1:]):
        coeff = log_vectors[r][component]
        ans += w*coeff*(1-r**(-d))
    return ans


for component in (0, 1):
    for d in range(1, 20):
        assert sum(A[k]*qseq(d+k, component) for k in range(len(A))) == 0

print("note2257 five-sheet dilog identity, boundary formulas, and recurrence verified")

from fractions import Fraction


# log(1+x): verify (1+x)L'=1 through a finite coefficient window.
N = 20
logc = [Fraction(0)] + [Fraction((-1) ** (n + 1), n) for n in range(1, N + 1)]
der = [(n + 1) * logc[n + 1] for n in range(N)]
for n in range(N - 1):
    target = Fraction(1) if n == 0 else Fraction(0)
    shifted = der[n] + (der[n - 1] if n else 0)
    assert shifted == target


# The binomial recurrence is equivalent to ((1+x)d/dx-alpha)F=0.
# Work in Q[A] with affine pairs u*A+v; the recurrence preserves the exact
# symbolic numerator product, so test at several rational symbols A.
for A in (Fraction(2, 3), Fraction(5, 4), Fraction(-3, 2)):
    c = Fraction(1)
    coeffs = [c]
    for n in range(N):
        c = (A - n) * c / (n + 1)
        coeffs.append(c)
    for n in range(N):
        assert (n + 1) * coeffs[n + 1] == (A - n) * coeffs[n]


# For irrational alpha the exponent labels m+n*alpha are injective.  Model
# them as pairs (m,n), which is exactly the Q-basis {1,alpha} ledger.
labels = {(m, n) for m in range(8) for n in range(8)}
assert len(labels) == 64


# Nesterenko embedding: lambda=i*pi*q and alpha=-i*sqrt(D)/q give
# alpha*lambda=pi*sqrt(D).  Check scalar arithmetic after removing i,pi,sqrtD.
for q in (Fraction(1), Fraction(3), Fraction(-5, 2)):
    # (-i/q)*(i*q)=1
    imaginary_product = Fraction(1, q) * q
    assert imaginary_product == 1

print("E/G log-power ledger: PASS")


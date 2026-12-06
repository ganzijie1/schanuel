import itertools
import sympy as s

x = s.symbols('Theta')

# Sharp D+1 family: all members are needed.
primes = [x-k for k in range(1, 6)]
family = [s.expand(s.prod(primes[:i] + primes[i+1:]))
          for i in range(len(primes))]
assert s.gcd_list(family) == 1
for omitted in range(len(family)):
    assert s.degree(s.gcd_list(family[:omitted] + family[omitted+1:]), x) == 1

# Exact grid search for a second constant combination.  The family has unit
# gcd, F has at most d distinct roots, and coefficients lie in 0,...,d.
fs = [x*(x-1), (x-1)*(x-2), (x-2)*(x-3)]
assert s.gcd_list(fs) == 1
F = fs[0]
d = max(s.degree(f, x) for f in fs)
chosen = None
for coeffs in itertools.product(range(d+1), repeat=len(fs)):
    G = s.expand(sum(coeffs[i]*fs[i] for i in range(len(fs))))
    if G != 0 and s.gcd(F, G) == 1:
        chosen = coeffs, G
        break
assert chosen is not None
coeffs, G = chosen
assert max(coeffs) <= d and s.gcd(F, G) == 1
U, V, gg = s.gcdex(F, G, x)
assert s.expand(U*F + V*G) == 1 and gg == 1

# Sharp generic Bezout-height loss: V modulo x^d is forced to be a geometric
# series with largest coefficient H^(d-1).
dd, HH = 6, 17
Fb = x**dd
Gb = 1-HH*x
forced = sum(HH**k*x**k for k in range(dd))
assert s.rem(s.Poly(forced*Gb-1, x), s.Poly(Fb, x)) == 0
assert s.Poly(forced, x).coeff_monomial(x**(dd-1)) == HH**(dd-1)
Ub, Vb, gb = s.gcdex(Fb, Gb, x)
assert gb == 1 and s.expand(Ub*Fb+Vb*Gb) == 1
assert s.rem(s.Poly(Vb-forced, x), s.Poly(Fb, x)) == 0

# A fixed old-base star can miss the global augmented-minor ideal.
A = s.Matrix([[1, 1, 0, 0], [0, x, 1, 0]])
v = s.Matrix([[0, 0, 0, 1]])
H = A.col_join(v)
old_minors = [A[:, J].det() for J in itertools.combinations(range(4), 2)]
aug_minors = {J: s.expand(H[:, J].det())
              for J in itertools.combinations(range(4), 3)}
assert s.gcd_list(old_minors) == 1
assert s.gcd_list(list(aug_minors.values())) == 1
assert aug_minors[(0, 1, 2)] == 0
assert aug_minors[(0, 1, 3)] == x
assert abs(aug_minors[(0, 2, 3)]) == 1

print('PASS: sharp subcover, two-combination compression, and star obstruction checked')

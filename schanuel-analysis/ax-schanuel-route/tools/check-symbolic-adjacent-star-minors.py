import sympy as s
from itertools import combinations

x, alpha, b = s.symbols('Theta alpha b')


def symbolic_residual(r, T, J):
    cols = [(i, j) for j in range(r) for i in range(r)]
    beta = [i+alpha*j for i, j in cols]

    def vand(S):
        return s.prod(beta[S[q]]-beta[S[p]]
                      for p in range(len(S)) for q in range(p+1, len(S)))

    positions = {c: k for k, c in enumerate(J)}
    row_sign = sum(range(T+2, 2*T+2))
    ans = 0
    for L in combinations(J, T):
        LS = set(L)
        H = tuple(c for c in J if c not in LS)
        sign = -1 if (row_sign+sum(positions[c]+1 for c in L)) % 2 else 1
        ans += sign*vand(L)*vand(H)*s.prod(b**cols[c][0]*x**cols[c][1]
                                          for c in L)
    return s.Poly(s.expand(ans), x)


def coefficient_minor(r, T, base, swaps):
    charts = [base]
    for out, inn in swaps:
        charts.append(tuple(sorted((set(base)-{out})|{inn})))
    polys = [symbolic_residual(r, T, J) for J in charts]
    D = max(p.degree() for p in polys)
    assert len(polys) == D+1
    M = s.Matrix([[p.coeff_monomial(x**d) for p in polys]
                  for d in range(D+1)])
    return s.factor(M.det())


# Numeric RREF pivot patterns from Note 1725.
det21 = coefficient_minor(2, 1, (0, 2, 3), [(0, 1)])
det31 = coefficient_minor(3, 1, (0, 6, 7), [(0, 1), (0, 3)])
det32 = coefficient_minor(3, 2, (0, 1, 6, 7, 8),
                          [(0, 2), (0, 3), (0, 4), (0, 5)])
assert s.factor(det21) == -alpha*(b-1)**2
assert s.factor(det31) == 2*alpha*(b-1)**2
assert s.factor(det32) == (-32*alpha**5*b**5*(2*alpha-1)**2*
                           (2*alpha+1)**2*(b-1)**10)
assert s.expand(det31.subs({alpha: s.Rational(2, 7), b: 3})) != 0
assert s.expand(det32.subs({alpha: s.Rational(2, 7), b: 3})) != 0

print('det(2,1) =', det21)
print('det(3,1) =', det31)
print('det(3,2) =', det32)
print('PASS: symbolic adjacent-star coefficient minors are nonzero')

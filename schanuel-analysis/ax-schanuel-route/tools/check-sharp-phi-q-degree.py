import itertools
import sympy as s

q, z, u = s.symbols('q z u')


def target(m):
    e = [k*(2*m+1-2*k) for k in range(m)]
    assert sum(e) == m*(m-1)*(2*m+5)//6
    return e


def unique_top_b(m, k):
    I = set(range(1, m))
    records = []
    for K in itertools.combinations(sorted(I), k):
        for H in itertools.combinations(range(m+1), k):
            exponent = sum(I-set(K))+sum(H)
            records.append((exponent, K, H))
    best = max(r[0] for r in records)
    winners = [(K, H) for exponent, K, H in records if exponent == best]
    assert winners == [(tuple(range(1, k+1)),
                        tuple(range(m-k+1, m+1)))]


def cardinal_minor_degree(m, k):
    if k == 0:
        return
    K = list(range(1, k+1))
    H = list(range(m-k+1, m+1))
    matrix = s.Matrix([
        [s.prod((a-q-ell)/(h-ell) for ell in range(m+1) if ell != h)
         for h in H] for a in K
    ])
    assert s.degree(s.cancel(matrix.det()), q) == k*(m-k+1)


def row_profile(m, bb=s.Integer(3)):
    def v(value):
        return s.Matrix([value**t for t in range(m)])

    nodes = [q+h for h in range(m+1)]
    lagrange = [
        s.prod((z-nodes[t])/(nodes[h]-nodes[t])
               for t in range(m+1) if t != h)
        for h in range(m+1)
    ]
    R = sum((lagrange[h]*bb**h*v(nodes[h]) for h in range(m+1)),
            s.zeros(m, 1))
    fixed = [bb**a*v(a)-u*R.subs(z, a) for a in range(1, m)]
    A = s.expand(s.Matrix.hstack(*fixed, v(z)).det())
    expected = target(m)
    leading_rows = []
    for k in range(m):
        Ak = s.Poly(A, u).coeff_monomial(u**k)
        coeffs = [s.Poly(Ak, z).coeff_monomial(z**ell)
                  for ell in range(m)]
        degrees = [s.degree(c, q) for c in coeffs]
        assert max(degrees) == expected[k]
        gamma = [s.Poly(c, q).coeff_monomial(q**expected[k])
                 for c in coeffs]
        assert max(ell for ell, value in enumerate(gamma) if value != 0) \
            == m-1-k
        leading_rows.append(gamma)
    assert s.Matrix(leading_rows).det() != 0


for m in range(1, 31):
    target(m)

for m in range(1, 9):
    for k in range(m):
        unique_top_b(m, k)

for m in range(2, 8):
    for k in range(1, m):
        cardinal_minor_degree(m, k)

for m in range(1, 5):
    row_profile(m)

print('PASS: sharp Phi_m q-degree filtration and top-term profile')

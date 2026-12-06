from fractions import Fraction
from functools import lru_cache
from itertools import combinations
import sympy as s

x = s.symbols('Theta')


def qbits(q):
    q = Fraction(q)
    return max(abs(q.numerator).bit_length(), q.denominator.bit_length())


def pbits(p):
    return max(qbits(c) for c in s.Poly(p, x, domain=s.QQ).all_coeffs())


def star_packet(r, T, details=False):
    alpha, b = Fraction(2, 7), 3
    columns = [(i, j) for j in range(r) for i in range(r)]
    beta = [Fraction(i)+alpha*j for i, j in columns]

    @lru_cache(None)
    def vand(S):
        ans = Fraction(1)
        for aa in range(len(S)):
            for bb in range(aa+1, len(S)):
                ans *= beta[S[bb]]-beta[S[aa]]
        return ans

    kappa = sum((ell-1)//r for ell in range(1, T+1))

    def residual(J):
        positions = {c: k for k, c in enumerate(J)}
        fixed_row_sign = sum(range(T+2, 2*T+2))
        coeff = {}
        for L in combinations(J, T):
            LS = set(L)
            H = tuple(c for c in J if c not in LS)
            sign = -1 if (fixed_row_sign+sum(positions[c]+1 for c in L)) % 2 else 1
            val = Fraction(sign)*vand(tuple(L))*vand(H)
            deg = 0
            for c in L:
                i, j = columns[c]
                val *= b**i
                deg += j
            coeff[deg] = coeff.get(deg, Fraction(0))+val
        return s.Poly(sum(s.Rational(v.numerator, v.denominator)*x**(d-kappa)
                          for d, v in coeff.items() if v), x, domain=s.QQ)

    def separated(J):
        levels = sorted(columns[c][1] for c in J)
        return levels[T-1] < levels[T]

    L = list(range(T))
    # Take complete highest layers first, and the lexicographically first
    # columns in the boundary layer.  This reproduces J of Note 1723 at 4,5.
    high_order = sorted((c for c in range(r*r) if c not in L),
                        key=lambda c: (-columns[c][1], columns[c][0]))
    H = high_order[:T+1]
    J = tuple(sorted(L+H))
    assert len(J) == 2*T+1 and separated(J)

    charts = [J]
    labels = [('base',)]
    outside = set(range(r*r))-set(J)
    for out in J:
        for inn in outside:
            K = tuple(sorted((set(J)-{out})|{inn}))
            if separated(K):
                charts.append(K)
                labels.append(('swap', out, inn))
    unique = {}
    for K, label in zip(charts, labels):
        if K not in unique:
            unique[K] = label
    charts = list(unique)
    labels = [unique[K] for K in charts]
    polys = [residual(K) for K in charts]
    D = max(p.degree() for p in polys)
    M = s.Matrix([[p.coeff_monomial(x**d) for p in polys]
                  for d in range(D+1)])
    _, pivots = M.rref()
    rank = len(pivots)
    target = s.zeros(D+1, 1)
    target[0] = 1
    consistent = M.row_join(target).rank() == rank
    cert_bits = support = None
    if consistent:
        sol, params = M.gauss_jordan_solve(target)
        substitutions = {symbol: 0 for symbol in sol.free_symbols}
        sol = sol.subs(substitutions)
        assert M*sol == target
        nonzero = [q for q in sol if q != 0]
        support = len(nonzero)
        cert_bits = max(qbits(q) for q in nonzero) if nonzero else 0

    result = {'r': r, 'T': T, 'kappa': kappa, 'degree': D,
              'shape': (D+1, len(charts)), 'rank': rank,
              'constant_in_span': consistent, 'support': support,
              'input_bits': max(pbits(p) for p in polys),
              'certificate_bits': cert_bits, 'base': J,
              'pivot_labels': tuple(labels[k] for k in pivots)}
    if details:
        result['_matrix'] = M
        result['_polys'] = tuple(polys)
        result['_pivot_indices'] = tuple(pivots)
    return result


if __name__ == '__main__':
    rows = [star_packet(*case) for case in
            [(3, 1), (3, 2), (3, 3), (4, 3), (4, 4), (4, 5)]]
    for row in rows:
        print(row)
    target = rows[-1]
    assert target['base'] == (0, 1, 2, 3, 4, 8, 9, 12, 13, 14, 15)
    assert target['shape'] == (14, 28) and target['rank'] == 14
    assert target['constant_in_span'] and target['support'] == 14
    assert target['certificate_bits'] == 297
    print('PASS: adjacent-star coefficient ranks and constant certificates checked')

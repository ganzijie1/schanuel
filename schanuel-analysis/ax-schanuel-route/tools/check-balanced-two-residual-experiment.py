from fractions import Fraction
from functools import lru_cache
from itertools import combinations
from itertools import product
import sympy as s

x = s.symbols('Theta')


def bits_fraction(q):
    q = Fraction(q)
    return max(abs(q.numerator).bit_length(), q.denominator.bit_length())


def poly_bits(p):
    P = s.Poly(p, x, domain=s.QQ)
    return max(bits_fraction(Fraction(c)) for c in P.all_coeffs()) if P else 0


def experiment(r, T):
    alpha, b = Fraction(2, 7), 3
    columns = [(i, j) for j in range(r) for i in range(r)]
    beta = [Fraction(i) + alpha*j for i, j in columns]

    @lru_cache(None)
    def vand(S):
        ans = Fraction(1)
        for aa in range(len(S)):
            for bb in range(aa+1, len(S)):
                ans *= beta[S[bb]]-beta[S[aa]]
        return ans

    def residual(J):
        # Laplace expansion along the T lower rows.  The omitted global sign
        # is common to every term and irrelevant for gcd/height.
        coeff = {}
        positions = {c: k for k, c in enumerate(J)}
        fixed_row_sign = sum(range(T+2, 2*T+2))
        for L in combinations(J, T):
            Lset = set(L)
            H = tuple(c for c in J if c not in Lset)
            sign = -1 if (fixed_row_sign + sum(positions[c]+1 for c in L)) % 2 else 1
            val = Fraction(sign)*vand(tuple(L))*vand(H)
            degree = 0
            for c in L:
                i, j = columns[c]
                val *= b**i
                degree += j
            coeff[degree] = coeff.get(degree, Fraction(0)) + val
        kappa = sum((ell-1)//r for ell in range(1, T+1))
        assert all(deg >= kappa for deg, val in coeff.items() if val)
        return s.Poly(sum(s.Rational(v.numerator, v.denominator)*x**(deg-kappa)
                          for deg, v in coeff.items() if v), x, domain=s.QQ)

    Js = list(combinations(range(r*r), 2*T+1))
    data = {}
    running = s.Poly(0, x, domain=s.QQ)
    subcover = []
    for J in Js:
        p = residual(J)
        if p.is_zero:
            continue
        data[J] = p
        new = s.gcd(running, p).monic() if not running.is_zero else p.monic()
        if running.is_zero or new.degree() < running.degree():
            subcover.append(J)
        running = new
        if running.degree() == 0:
            # Keep generating data: adjacent searches need the other charts.
            pass
    assert running.degree() == 0

    # Note 1721 compression applied literally to the gcd-decreasing subcover.
    subpolys = [data[J] for J in subcover]
    CF = subpolys[0]
    if CF.degree() == 0:
        comp_coeffs, CG = (1,) + (0,)*(len(subpolys)-1), CF
    else:
        dd = max(p.degree() for p in subpolys)
        comp_coeffs = CG = None
        for cc in product(range(dd+1), repeat=len(subpolys)):
            trial = sum((cc[k]*subpolys[k] for k in range(len(subpolys))),
                        s.Poly(0, x, domain=s.QQ))
            if not trial.is_zero and s.gcd(CF, trial).degree() == 0:
                comp_coeffs, CG = cc, trial
                break
        assert CG is not None
    CU, CV, Cgg = s.gcdex(CF, CG)
    compressed = {
        'size': len(subpolys), 'coeffs': comp_coeffs,
        'input_bits': max(poly_bits(CF), poly_bits(CG)),
        'bezout_bits': max(poly_bits(CU), poly_bits(CV)),
        'degree': max(CF.degree(), CG.degree()),
    }

    def separated(J):
        levels = sorted(columns[c][1] for c in J)
        return levels[T-1] < levels[T]

    sep = [J for J in data if separated(J)]

    def bezout_record(J, K):
        F, G = data[J], data[K]
        if s.gcd(F, G).degree() != 0:
            return None
        U, V, gg = s.gcdex(F, G)
        U, V = s.Poly(U, x, domain=s.QQ), s.Poly(V, x, domain=s.QQ)
        assert (U*F+V*G).degree() == 0
        B = max(poly_bits(F), poly_bits(G))
        EB = max(poly_bits(U), poly_bits(V))
        resultant = s.resultant(F.as_expr(), G.as_expr(), x)
        return {
            'input_bits': B, 'bezout_bits': EB,
            'resultant_bits': bits_fraction(Fraction(resultant)),
            'degree': max(F.degree(), G.degree()),
            'adjacent': len(set(J)^set(K)) == 2,
            'separated': separated(J) and separated(K),
        }

    adjacent = None
    sep_set = set(sep)
    allcols = set(range(r*r))
    for J in sep:
        SJ = set(J)
        for out in J:
            for inn in allcols-SJ:
                K = tuple(sorted((SJ-{out})|{inn}))
                if K not in sep_set or K <= J:
                    continue
                adjacent = bezout_record(J, K)
                if adjacent:
                    break
            if adjacent:
                break
        if adjacent:
            break

    anypair = adjacent
    # A deterministic sparse search is enough for the audited finite table.
    ordered = sep + [J for J in data if J not in sep_set]
    if anypair is None:
        for aa, J in enumerate(ordered):
            for K in ordered[aa+1:]:
                anypair = bezout_record(J, K)
                if anypair:
                    break
            if anypair:
                break

    assert anypair is not None
    return {
        'r': r, 'T': T, 'charts': len(data), 'separated_charts': len(sep),
        'subcover': len(subcover), 'adjacent_pair': adjacent,
        'compressed_pair': compressed, 'any_pair': anypair,
    }


def targeted_positive_torsion():
    """The prescribed r=4,T=5 high/low chart and all separated neighbors."""
    r, T = 4, 5
    alpha, b = Fraction(2, 7), 3
    columns = [(i, j) for j in range(r) for i in range(r)]
    beta = [Fraction(i) + alpha*j for i, j in columns]

    @lru_cache(None)
    def vand(S):
        ans = Fraction(1)
        for aa in range(len(S)):
            for bb in range(aa+1, len(S)):
                ans *= beta[S[bb]]-beta[S[aa]]
        return ans

    kappa = sum((ell-1)//r for ell in range(1, T+1))
    assert kappa == 1

    def residual(J):
        coeff = {}
        positions = {c: k for k, c in enumerate(J)}
        fixed_row_sign = sum(range(T+2, 2*T+2))
        for L in combinations(J, T):
            Lset = set(L)
            H = tuple(c for c in J if c not in Lset)
            sign = -1 if (fixed_row_sign + sum(positions[c]+1 for c in L)) % 2 else 1
            val = Fraction(sign)*vand(tuple(L))*vand(H)
            degree = 0
            for c in L:
                i, j = columns[c]
                val *= b**i
                degree += j
            coeff[degree] = coeff.get(degree, Fraction(0))+val
        assert all(deg >= kappa for deg, val in coeff.items() if val)
        return s.Poly(sum(s.Rational(val.numerator, val.denominator)*x**(deg-kappa)
                          for deg, val in coeff.items() if val), x, domain=s.QQ)

    def separated(J):
        levels = sorted(columns[c][1] for c in J)
        return levels[T-1] < levels[T]

    J = (0, 1, 2, 3, 4, 8, 9, 12, 13, 14, 15)
    assert separated(J)
    F = residual(J)
    assert F.degree() == 13
    outside = set(range(r*r))-set(J)
    neighbors = []
    for out in J:
        for inn in outside:
            K = tuple(sorted((set(J)-{out})|{inn}))
            if separated(K):
                neighbors.append((out, inn, K))
    assert len(neighbors) == 27

    records = []
    for out, inn, K in neighbors:
        G = residual(K)
        assert s.gcd(F, G).degree() == 0
        U, V, gg = s.gcdex(F, G)
        assert s.Poly(U, x)*F+s.Poly(V, x)*G == s.Poly(gg, x)
        resultant = s.resultant(F.as_expr(), G.as_expr(), x)
        records.append({
            'swap': (out, inn),
            'input_bits': max(poly_bits(F), poly_bits(G)),
            'bezout_bits': max(poly_bits(U), poly_bits(V)),
            'resultant_bits': bits_fraction(Fraction(resultant)),
        })
    best = min(records, key=lambda z: (z['bezout_bits'], z['input_bits']))
    assert best == {'swap': (4, 5), 'input_bits': 82,
                    'bezout_bits': 506, 'resultant_bits': 1556}
    return {'r': r, 'T': T, 'kappa': kappa, 'degree': F.degree(),
            'neighbors': len(neighbors), 'all_coprime': True, 'best': best}


if __name__ == '__main__':
    CASES = [(3, 1), (3, 2), (3, 3), (4, 3)]
    rows = [experiment(*case) for case in CASES]
    for row in rows:
        print(row)
    print(targeted_positive_torsion())
    print('PASS: exact balanced full-box residual experiment completed')

#!/usr/bin/env python3
"""Exact principal-part/Toeplitz formula for periodic Hermite top tails."""

from fractions import Fraction
from importlib.util import module_from_spec, spec_from_file_location
from math import comb, factorial
from pathlib import Path

from flint import nmod_mat

HERE = Path(__file__).parent


def load(name, filename):
    spec = spec_from_file_location(name, HERE / filename)
    mod = module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


an = load("periodic_analyzer", "analyze-periodic-hermite-ferrers-minors.py")
bock = load("bockstein", "check-periodic-hermite-first-bockstein-rank.py")
pas = load("pascal_modp", "analyze-bockstein-pascal-tail-frame.py")
pas_exact = load("pascal_exact", "analyze-exact-pascal-boundary-staircase.py")


def mul(a, b):
    out = [Fraction(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def inverse_series(a, length):
    assert a[0]
    out = [Fraction(1, 1) / a[0]]
    for n in range(1, length):
        value = sum(a[j] * out[n - j]
                    for j in range(1, min(n, len(a) - 1) + 1))
        out.append(-value / a[0])
    return out


def Q_polynomial(s, m):
    Q = [Fraction(1)]
    for k in range(s + 1):
        Q = mul(Q, [Fraction(-k), Fraction(1)] * 1)
        # Raise the just-added factor to multiplicity m.
        for _ in range(m - 1):
            Q = mul(Q, [Fraction(-k), Fraction(1)])
    return Q


def local_inverse(s, m, k, length):
    q = [Fraction(1)]
    for u in range(s + 1):
        if u == k:
            continue
        factor = [Fraction(k - u), Fraction(1)]
        for _ in range(m):
            q = mul(q, factor)
    return inverse_series(q, length)


def top_coefficients(s, m, r, h):
    """Return b_j=[K^(n-j)]H_(s,r), 1<=j<=h."""
    n = (s + 1) * m
    if r >= m:
        return [Fraction(0)] * h
    # Principal-part coefficients A_(k,ell).
    A = {}
    length = m - r
    for k in range(s + 1):
        inv = local_inverse(s, m, k, length)
        for ell in range(1, length + 1):
            A[k, ell] = inv[length - ell] / factorial(r)
    # Laurent moments mu_L=[K^(-L)] H/Q.
    mu = [Fraction(0)] * (h + 1)
    for L in range(1, h + 1):
        mu[L] = sum(
            A[k, ell] * comb(L - 1, ell - 1) * (k ** (L - ell))
            for k in range(s + 1)
            for ell in range(1, min(L, length) + 1)
        )
    Q = Q_polynomial(s, m)
    qtop = [Q[n - a] for a in range(h)]
    assert qtop[0] == 1
    return [
        sum(qtop[a] * mu[j - a] for a in range(j))
        for j in range(1, h + 1)
    ]


def pascal_cardinal_coefficients(q0, a, ell):
    """Coefficients in K^(q0+j) of the ell-th Pascal-tail cardinal."""
    answer = [Fraction(0)] * a
    for u in range(a - ell):
        negative_binomial = (
            1 if u == 0 else (0 if q0 == 0 else comb(q0 + u - 1, u))
        )
        scalar = Fraction((-1) ** u * negative_binomial)
        degree = ell + u
        for j in range(degree + 1):
            answer[j] += scalar * ((-1) ** (degree - j)) * comb(degree, j)
    return answer


def pascal_entry_from_top(top, q0, ell):
    # Tail coefficient at K^(q0+j) is b_(a-j).
    a = len(top)
    cardinal = pascal_cardinal_coefficients(q0, a, ell)
    return sum(top[a - j - 1] * cardinal[j] for j in range(a))


def audit_symbolic():
    for D in range(2, 11):
        s = D // 2
        m = D - s + 1
        n = (s + 1) * m
        h = min(7, n)
        x = an.fmpq_poly([0, 1])
        for r in range(1, min(m, 5)):
            H = an.periodic_hermite(
                D, s, r, x, an.fmpq_poly([]), an.fmpq_poly([1]),
                lambda z: an.fmpq(z.numerator, z.denominator), None,
            )
            expected = [
                Fraction(int(H[n - j].numerator), int(H[n - j].denominator))
                if n - j < len(H) else Fraction(0)
                for j in range(1, h + 1)
            ]
            actual = top_coefficients(s, m, r, h)
            assert actual == expected, (D, s, m, r, actual, expected)

        q0 = n - h
        for ell in range(h):
            phi = pascal_cardinal_coefficients(q0, h, ell)
            for derivative in range(h):
                value = sum(phi[j] * comb(q0 + j, derivative)
                            for j in range(h))
                assert value == (1 if derivative == ell else 0)


def audit_D21_resonance():
    """Independent global regression; not derived from top_coefficients()."""
    D, p = 21, 23
    h = pas_exact.deep.scan.ceil_two_thirds(D) + 1
    T = pas_exact.deep.scan.tau(D) - h
    high, rational = pas_exact.deep.an.top_matrix(D, h, None)
    primitive, forced = pas_exact.deep.rees.primitive_matrix(
        rational, D, T
    )
    integral = primitive * pas_exact.pascal_frame(high)
    X = nmod_mat(
        [[int(integral[i, j]) % p for j in range(integral.ncols())]
         for i in range(integral.nrows())],
        p,
    )
    first6 = nmod_mat(
        [[int(X[i, j]) for j in range(6)] for i in range(5)], p
    )
    first7 = nmod_mat(
        [[int(X[i, j]) for j in range(7)] for i in range(5)], p
    )
    assert first6.rank() == 4
    assert first7.rank() == 5
    relation = [14, 10, 13, 1, 0]
    for j in range(6):
        assert sum(relation[i] * int(X[i, j]) for i in range(5)) % p == 0
    assert sum(relation[i] * int(X[i, 6]) for i in range(5)) % p == 7
    print("D=21,p=23 first-six left relation", relation,
          "seventh pairing", 7)


def main():
    audit_symbolic()
    audit_D21_resonance()
    print("PASS: principal-part moments, Toeplitz top recursion,")
    print("      Pascal cardinal frame, plus an independent global D=21 regression")


if __name__ == "__main__":
    main()

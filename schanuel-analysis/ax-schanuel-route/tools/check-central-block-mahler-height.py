#!/usr/bin/env python3
"""Exact height audit for the central exponential Hermite--Pade block.

For Q(t)=prod_{k=0}^s (t-k)^m, expand

    1/Q(t) = sum_{k=0}^s sum_{j=1}^m c[k,j]/(t-k)^j.

The inverse Laplace transform

    R(z)=sum_k exp(k*z) sum_j c[k,j] z^(j-1)/(j-1)!

has R^(n)(0)=0 for n<N-1 and R^(N-1)(0)=1, N=(s+1)m.
The homogeneous polynomial

    H(a,x,y)=sum_k x^(s-k)y^k sum_j c[k,j]a^(j-1)/(j-1)!

therefore has degree s+m-1 and restricts to x^s R(a) on y=x exp(a).
This script expands x=1+b,y=1+c, primitive-normalizes H over Z, and
records both coefficient height and the first raw derivative content.
"""

from fractions import Fraction
from math import comb, factorial, gcd, log
import argparse


def lcm(a, b):
    return a // gcd(a, b) * b


def poly_mul(f, g):
    out = [0] * (len(f) + len(g) - 1)
    for i, x in enumerate(f):
        for j, y in enumerate(g):
            out[i + j] += x * y
    return out


def linear_power(root, exponent):
    ans = [1]
    for _ in range(exponent):
        ans = poly_mul(ans, [-root, 1])
    return ans


def local_inverse_series(s, m, k):
    """Coefficients through u^(m-1) of prod_{ell != k}(k-ell+u)^(-m)."""
    ans = [Fraction(1)] + [Fraction(0)] * (m - 1)
    for ell in range(s + 1):
        if ell == k:
            continue
        d = k - ell
        factor = [Fraction((-1) ** r * comb(m + r - 1, r), d ** (m + r))
                  for r in range(m)]
        nxt = [Fraction(0)] * m
        for i, x in enumerate(ans):
            for j, y in enumerate(factor[:m - i]):
                nxt[i + j] += x * y
        ans = nxt
    return ans


def partial_fractions(s, m):
    # c[k,j] is the coefficient of (t-k)^(-j).
    coeff = {}
    for k in range(s + 1):
        series = local_inverse_series(s, m, k)
        for j in range(1, m + 1):
            coeff[k, j] = series[m - j]

    # Exact polynomial identity after multiplication by Q.
    total = [Fraction(0)] * ((s + 1) * m)
    for k in range(s + 1):
        for j in range(1, m + 1):
            quotient = [1]
            for ell in range(s + 1):
                quotient = poly_mul(quotient,
                                    linear_power(ell, m - j if ell == k else m))
            for degree, value in enumerate(quotient):
                total[degree] += coeff[k, j] * value
    assert total[0] == 1 and all(x == 0 for x in total[1:]), (s, m)
    return coeff


def derivative_moment(coeff, s, m, n):
    value = Fraction(0)
    for k in range(s + 1):
        for j in range(1, min(m, n + 1) + 1):
            i = j - 1
            value += coeff[k, j] * comb(n, i) * k ** (n - i)
    return value


def translated_coefficients(coeff, s, m):
    """Coefficients in a^i b^p c^q after x=1+b,y=1+c."""
    out = {}
    for k in range(s + 1):
        for j in range(1, m + 1):
            i = j - 1
            base = coeff[k, j] / factorial(i)
            for p in range(s - k + 1):
                for q in range(k + 1):
                    key = (i, p, q)
                    out[key] = out.get(key, Fraction(0)) + (
                        base * comb(s - k, p) * comb(k, q))
    return {key: value for key, value in out.items() if value}


def primitive_data(qcoeff):
    denominator = 1
    for value in qcoeff.values():
        denominator = lcm(denominator, value.denominator)
    integers = {key: value.numerator * (denominator // value.denominator)
                for key, value in qcoeff.items()}
    content = 0
    for value in integers.values():
        content = gcd(content, abs(value))
    integers = {key: value // content for key, value in integers.items()}
    scale = denominator // content
    assert gcd_many(integers.values()) == 1
    return scale, max(abs(x) for x in integers.values()), integers


def gcd_many(values):
    ans = 0
    for value in values:
        ans = gcd(ans, abs(int(value)))
    return ans


def lcm_upto(n):
    ans = 1
    for k in range(1, n + 1):
        ans = lcm(ans, k)
    return ans


def assert_prime_support(value, bound):
    remainder = value
    for p in range(2, bound + 1):
        candidate = True
        for d in range(2, int(p ** 0.5) + 1):
            if p % d == 0:
                candidate = False
                break
        if not candidate:
            continue
        while remainder % p == 0:
            remainder //= p
    assert remainder == 1, (value, bound, remainder)


def lcm_factorial_products(T):
    value = 1
    for u in range(T + 1):
        value = lcm(value, factorial(u) * factorial(T - u))
    return value


def balanced_pairs(D):
    values = [(s, D - s + 1, (s + 1) * (D - s + 1))
              for s in range(D + 1)]
    maximum = max(v[2] for v in values)
    return [(s, m) for s, m, n in values if n == maximum]


def audit(D, s, m):
    assert s + m - 1 == D
    coeff = partial_fractions(s, m)
    N = (s + 1) * m
    T = N - 1
    for n in range(T):
        assert derivative_moment(coeff, s, m, n) == 0
    assert derivative_moment(coeff, s, m, T) == 1
    qcoeff = translated_coefficients(coeff, s, m)
    scale, height, integers = primitive_data(qcoeff)

    # A convenient, not generally primitive, integral normalization.  Here
    # q=m-1 and Lambda_s=lcm(1,...,s).  The local-series formula proves that
    # L clears every coefficient denominator.
    q = m - 1
    Lambda = lcm_upto(s)
    L = factorial(s) ** m * Lambda ** q * factorial(q)
    assert all((L * value).denominator == 1 for value in qcoeff.values())
    L_vector = [int(L * value) for value in qcoeff.values()]
    G = gcd_many(L_vector)
    assert L % G == 0 and scale == L // G
    # At k=0,s and a-degree q the pre-primitive coefficients are
    # +/-Lambda_s^q.  Consequently G divides Lambda_s^q, and the primitive
    # raw derivative content has no prime factor above max(s,q).
    left_endpoint = int(L * qcoeff[q, s, 0])
    right_endpoint = int(L * qcoeff[q, 0, s])
    assert abs(left_endpoint) == Lambda ** q
    assert abs(right_endpoint) == Lambda ** q
    assert G != 0 and Lambda ** q % G == 0
    assert_prime_support(scale, max(s, q))

    raw_over_fact = Fraction(scale, factorial(T))
    hasse_lcm = lcm_factorial_products(T)
    hasse_content = Fraction(scale, hasse_lcm)
    # The requested reduced Hasse/Taylor denominator of the diagonal leading
    # scalar scale/T! is exactly T!/gcd(scale,T!).
    diagonal_denominator = factorial(T) // gcd(scale, factorial(T))
    assert raw_over_fact.denominator == diagonal_denominator
    return {
        "D": D, "s": s, "m": m, "N": N, "T": T,
        "terms": len(integers), "scale": scale, "height": height,
        "L": L, "G": G,
        "raw_over_fact": raw_over_fact,
        "hasse_content": hasse_content,
        "diag_den": diagonal_denominator,
    }


def fmt_log(n):
    return f"{log(n):.6f}" if n else "-inf"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-D", type=int, default=20)
    parser.add_argument("--all-maximizers", action="store_true")
    args = parser.parse_args()

    print("D s m N T terms logH logScale logH/D2 "
          "logScale/(D2logD) logNumRatio logDenRatio logDiagDen/D2 G")
    for D in range(1, args.max_D + 1):
        pairs = balanced_pairs(D)
        if not args.all_maximizers:
            pairs = pairs[:1]
        for s, m in pairs:
            row = audit(D, s, m)
            ratio = row["raw_over_fact"]
            d2 = D * D
            d2logd = d2 * log(max(D, 2))
            print(
                D, s, m, row["N"], row["T"], row["terms"],
                fmt_log(row["height"]), fmt_log(row["scale"]),
                f"{log(row['height']) / d2:.6f}",
                f"{log(row['scale']) / d2logd:.6f}",
                fmt_log(ratio.numerator), fmt_log(ratio.denominator),
                f"{log(row['diag_den']) / d2:.6f}", row["G"],
            )
            print("  raw/T! =", ratio,
                  "hasse_content =", row["hasse_content"])


if __name__ == "__main__":
    main()

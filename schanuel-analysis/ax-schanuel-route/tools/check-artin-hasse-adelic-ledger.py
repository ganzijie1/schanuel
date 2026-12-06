#!/usr/bin/env python3
"""Exact finite checks for Note 1475.

Only rational arithmetic is used.  The script checks the Artin--Hasse
recurrence, the first coefficients of the inverse p-typical logarithm, and
the prime-by-prime content of the toy truncated logarithm's first raw jet.
"""

from fractions import Fraction
from math import factorial, gcd, log


def primes_upto(n):
    out = []
    for q in range(2, n + 1):
        if all(q % r for r in range(2, int(q**0.5) + 1)):
            out.append(q)
    return out


def vp_int(n, p):
    n = abs(n)
    ans = 0
    while n and n % p == 0:
        n //= p
        ans += 1
    return ans


def vp(q, p):
    if not q:
        return 10**9
    return vp_int(q.numerator, p) - vp_int(q.denominator, p)


def digit_sum(n, p):
    ans = 0
    while n:
        ans += n % p
        n //= p
    return ans


def prime_powers(p, n):
    out, q = [], 1
    while q <= n:
        out.append(q)
        q *= p
    return out


def ah_coefficients(p, nmax):
    # If E=sum a_n X^n and E'/E=sum_r X^(p^r-1), then
    # n a_n=sum_{p^r<=n} a_{n-p^r}.
    a = [Fraction(0) for _ in range(nmax + 1)]
    a[0] = Fraction(1)
    powers = prime_powers(p, nmax)
    for n in range(1, nmax + 1):
        a[n] = sum((a[n - q] for q in powers if q <= n), Fraction(0)) / n
    return a


def mul(a, b, nmax):
    c = [Fraction(0) for _ in range(nmax + 1)]
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b[: nmax + 1 - i]):
                c[i + j] += x * y
    return c


def power(a, k, nmax):
    ans = [Fraction(0)] * (nmax + 1)
    ans[0] = Fraction(1)
    for _ in range(k):
        ans = mul(ans, a, nmax)
    return ans


def inverse_typical_log(p, nmax):
    # Solve ell_p(u)=t coefficient by coefficient.
    u = [Fraction(0)] * (nmax + 1)
    u[1] = Fraction(1)
    for n in range(2, nmax + 1):
        # q=p^r, and its logarithmic denominator is p^r-index exponent r.
        known = Fraction(0)
        q, r = p, 1
        while q <= n:
            known += power(u, q, nmax)[n] / (p**r)
            q *= p
            r += 1
        u[n] = -known
    return u


def lcm(a, b):
    return a // gcd(a, b) * b


def main():
    print("Artin--Hasse exact coefficient checks")
    for p in (2, 3, 5, 7, 11):
        nmax = 3 * p
        a = ah_coefficients(p, nmax)
        assert all(vp(x, p) >= 0 for x in a)
        for n in range(1, nmax + 1):
            assert vp(Fraction(1, factorial(n)), p) == -((n - digit_sum(n, p)) // (p - 1))
        assert all(a[n] == Fraction(1, factorial(n)) for n in range(p))
        assert a[p] == Fraction(1, factorial(p)) + Fraction(1, p)
        u = inverse_typical_log(p, p + 2)
        assert u[1] == 1
        assert all(u[n] == 0 for n in range(2, p))
        assert u[p] == Fraction(-1, p)
        # max_r r/p^r is 1/p (tie at r=1,2 only for p=2).
        losses = [Fraction(r, p**r) for r in range(1, 8)]
        assert max(losses) == Fraction(1, p)
        print(f"p={p:2d}: a_p={a[p]}, invlog[t^p]={u[p]}, local exponent=1/{p}")

    print("\nToy H_T raw/Hasse content checks")
    for T in range(2, 41):
        raw = factorial(T - 1)
        reconstructed = 1
        for p in primes_upto(T):
            reconstructed *= p ** vp_int(raw, p)
            assert vp_int(raw, p) - vp_int(factorial(T), p) == -vp_int(T, p)
        assert reconstructed == raw
        assert Fraction(raw, factorial(T)) == Fraction(1, T)
    print("T=2..40: raw=(T-1)!, raw/T!=1/T, all prime valuations exact")

    print("\nSimultaneous truncated p-typical logarithm denominators")
    for N in (10, 20, 50, 100):
        q = 1
        for p in primes_upto(N):
            power_p = p
            while power_p * p <= N:
                power_p *= p
            q *= power_p
        lam = 1
        for n in range(1, N + 1):
            lam = lcm(lam, n)
        assert q == lam
        divergent_partial = sum(log(p) / p for p in primes_upto(N))
        print(f"N={N:3d}: product p^floor(log_p N)=lcm(1..N), log={log(q):.6f}, sum log(p)/p={divergent_partial:.6f}")

    print("PASS")


if __name__ == "__main__":
    main()

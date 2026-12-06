"""Numerical/exact ledger for the compact pi-lift candidate.

M(n,q) = E_n + tau_q I, where
 E_ij = e * integral_0^1 exp(-u) L_i(u)L_j(u) du,
 tau_q = 4 * integral_0^1 ((1-y^2)/2)^q/(1+y^2) dy = pi+r_q.

The primitive arithmetic ledger is
 log det(M) + log(prod_{j<n}(j!)^2) + n log den(r_q).
"""

from fractions import Fraction
from math import comb, factorial, gcd
import argparse
import mpmath as mp


def rational_part(q: int) -> Fraction:
    """Return r_q in tau_q=pi+r_q exactly."""
    total = Fraction(0)
    for k in range(1, q + 1):
        poly = sum((Fraction((-1) ** j, 2 * k - 1 - 2 * j)
                    for j in range(k)), Fraction(0))
        total += (-1) ** k * comb(q, k) * poly
    return Fraction(4, 2**q) * total


def laguerre_coeffs(i: int):
    return [mp.mpf((-1) ** k * comb(i, k)) / mp.factorial(k)
            for k in range(i + 1)]


def lower_gamma_integer(m: int):
    # integral_0^1 exp(-u)u^m du, exact expression evaluated at mp precision
    return mp.factorial(m) * (1 - mp.e**(-1) *
                              sum(mp.mpf(1) / mp.factorial(k)
                                  for k in range(m + 1)))


def compact_gram(n: int):
    cs = [laguerre_coeffs(i) for i in range(n)]
    moments = [lower_gamma_integer(m) for m in range(2 * n - 1)]
    E = mp.matrix(n)
    for i in range(n):
        for j in range(i, n):
            v = mp.fsum(cs[i][a] * cs[j][b] * moments[a + b]
                        for a in range(i + 1) for b in range(j + 1))
            E[i, j] = E[j, i] = mp.e * v
    return E


def log_factorial_content(n: int):
    return 2 * mp.fsum(mp.loggamma(j + 1) for j in range(n))


def ledger(n: int, q: int, E):
    r = rational_part(q)
    tau = mp.pi + mp.mpf(r.numerator) / r.denominator
    M = E.copy()
    for i in range(n):
        M[i, i] += tau
    determinant = mp.det(M)
    if determinant <= 0:
        raise ArithmeticError("positive matrix produced nonpositive determinant")
    logdet = mp.log(determinant)
    den = int(r.denominator)
    # In the integral Laguerre basis ell_i=i!L_i, the rational shift occurs
    # only on diagonal entries as i!^2 r_q.  Row i therefore needs only
    # den/gcd(den,i!^2), not a full factor den.
    row_clear = 1
    for i in range(n):
        fi = factorial(i)
        row_clear *= den // gcd(den, fi * fi)
    arithmetic = log_factorial_content(n) + mp.log(row_clear)
    return tau, den, row_clear, logdet, arithmetic, logdet + arithmetic


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--nmax", type=int, default=30)
    ap.add_argument("--precision", type=int, default=180)
    ap.add_argument("--ratios", default="0.5,1,1.5,2,2.5,3,4")
    args = ap.parse_args()
    mp.mp.dps = args.precision
    ratios = [mp.mpf(x) for x in args.ratios.split(",")]
    print("n q logD/q logdet/n^2 arith/n^2 ledger/n^2 tau")
    for n in range(4, args.nmax + 1, 2):
        E = compact_gram(n)
        for ratio in ratios:
            q = max(1, int(mp.nint(ratio * n)))
            tau, den, row_clear, ld, ar, val = ledger(n, q, E)
            print(n, q, mp.nstr(mp.log(den) / q, 7),
                  mp.nstr(ld / n**2, 8), mp.nstr(ar / n**2, 8),
                  mp.nstr(val / n**2, 8), mp.nstr(tau, 5))


if __name__ == "__main__":
    main()

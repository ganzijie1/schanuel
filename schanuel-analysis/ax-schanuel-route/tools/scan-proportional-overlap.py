"""High-precision scan of proportional Laguerre cross-block overlaps."""

from fractions import Fraction
from math import factorial
import argparse
import mpmath as mp


def connection(i, a):
    if a > i:
        return 0
    m = i - a
    if m == 0:
        value = Fraction(1)
    else:
        value = sum((Fraction(factorial(m - 1),
                              factorial(k - 1) * factorial(m - k) * factorial(k))
                     for k in range(1, m + 1)), Fraction(0))
    ans = Fraction(factorial(i), factorial(a)) * value
    assert ans.denominator == 1
    return ans.numerator


def cross_matrix(n, q):
    # A_ij=sum_k C_ik(k!)^2C_jk; B is diagonal overlap.
    C = [[connection(i, k) for k in range(n)] for i in range(q + n)]
    M = mp.matrix(n)
    s = mp.e + mp.pi
    for i in range(n):
        for jj in range(n):
            j = q + jj
            av = sum(C[i][k] * factorial(k)**2 * C[j][k]
                     for k in range(i + 1))
            bv = factorial(i)**2 if i == j else 0
            M[i, jj] = s * av - bv
    return M


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--nmax", type=int, default=32)
    ap.add_argument("--precision", type=int, default=250)
    ap.add_argument("--ratios", default="0.1,0.25,0.5,0.75,0.9,1")
    args = ap.parse_args()
    mp.mp.dps = args.precision
    ratios = [mp.mpf(x) for x in args.ratios.split(",")]
    print("n r rho logabs/n^2 sign")
    for n in range(4, args.nmax + 1, 2):
        for rho in ratios:
            r = min(n, max(1, int(mp.nint(rho * n))))
            q = n - r
            determinant = mp.det(cross_matrix(n, q))
            print(n, r, mp.nstr(mp.mpf(r) / n, 5),
                  mp.nstr(mp.log(abs(determinant)) / n**2, 10),
                  1 if determinant > 0 else -1)


if __name__ == "__main__":
    main()

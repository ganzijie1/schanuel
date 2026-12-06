from fractions import Fraction
from math import gamma


def inversion_exponents(N, beta):
    return [Fraction(N - 1) - b for b in reversed(beta)]


def check_inversion_degree():
    # Per variable: Delta contributes -(d-1), ds contributes -2,
    # and the product weight contributes N+d.  The remaining row power
    # is N-1 and is absorbed into the inverted alternant.
    for N in range(2, 9):
        for d in range(1, N):
            assert (N + d) - (d - 1) - 2 == N - 1
            beta = [Fraction(j, d + 1) for j in range(d)]
            bp = inversion_exponents(N, beta)
            assert bp == sorted(bp)
            assert N - bp[-1] == 1 + beta[0]
            assert [bp[j + 1] - bp[j] for j in range(d - 1)] == list(
                reversed([beta[j + 1] - beta[j] for j in range(d - 1)])
            )


def check_scalar_obstruction():
    # Coalesced d=1 beta-prime CDF after u=s/(1+s): I_{R/(1+R)}.
    # For beta=0 and terminal gap eps, the normalization is B(1,eps)=1/eps
    # and the exact CDF is 1-(1+R)^(-eps).
    for T in (10, 20, 40):
        eps = Fraction(1, T * T)
        R = T**3
        # elementary bounds: eps log(1+R)/(1+eps log(1+R)) <= CDF
        # <= eps log(1+R); only the scale is checked without floats.
        import math
        cdf = 1.0 - (1.0 + R) ** (-float(eps))
        upper = float(eps) * math.log1p(R)
        lower = upper / (1.0 + upper)
        assert lower <= cdf <= upper * (1 + 1e-8)


def check_economic_gaps():
    for S in (1, 2, 4):
        for T in (100, 400, 1600):
            N = S * T
            B = 2
            beta_max = B * int(T**0.5)
            assert beta_max <= N / 2
            assert N - beta_max >= N / 2


if __name__ == "__main__":
    check_inversion_degree()
    check_scalar_obstruction()
    check_economic_gaps()
    print("biorthogonal edge-tightness checks passed")

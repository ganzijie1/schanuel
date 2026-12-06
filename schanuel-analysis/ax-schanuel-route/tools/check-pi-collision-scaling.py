from fractions import Fraction
from math import comb


def rows(m: int, H: int, theta: Fraction) -> int:
    # v0=w_i=1, K=1: s + |beta|/theta < H.
    total = 0
    for b in range(H + 1):
        max_s = H - 1 - (b * theta.denominator) // theta.numerator
        if max_s >= 0:
            total += (max_s + 1) * comb(b + m - 1, m - 1)
    return total


def groups(m: int, H: int, A: Fraction) -> int:
    # |a| <= floor(AH).
    cutoff = (A.numerator * H) // A.denominator
    return comb(cutoff + m, m)


def balanced_square_sum(N: int, G: int) -> int:
    q, r = divmod(N, G)
    return r * (q + 1) ** 2 + (G - r) * q**2


def distinct_degree_cost(n: int) -> int:
    return sum(range(n))


def audit() -> None:
    theta = Fraction(1, 2)
    A = Fraction(3, 4)
    eta = Fraction(2, 3)

    for n in range(1, 30):
        assert distinct_degree_cost(n) == n * (n - 1) // 2

    for N in range(1, 80):
        for G in range(1, 20):
            exact = balanced_square_sum(N, G)
            assert exact * G >= N * N

    for m in range(1, 5):
        limit = eta * eta * theta**m / (Fraction(m + 1) * A**m)
        errors = []
        for H in (40, 80, 160, 320):
            M = rows(m, H, theta)
            G = groups(m, H, A)
            # eta*M need not be integral; floor only changes o(M).
            N = (eta.numerator * M) // eta.denominator
            exact = Fraction(balanced_square_sum(N, G), M * H)
            errors.append(abs(exact - limit))
        assert errors[-1] < errors[0]
        assert errors[-1] < Fraction(1, 50)
        print(f"m={m}: normalized={float(exact):.8f}, limit={float(limit):.8f}")

    print("pi collision scaling audit passed")


if __name__ == "__main__":
    audit()

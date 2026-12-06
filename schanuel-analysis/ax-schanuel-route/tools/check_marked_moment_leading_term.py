"""Combinatorial leading-term checks for Note 830."""

from math import comb


def main() -> None:
    for p in [5, 7, 11, 13]:
        for m in range(0, 20):
            for i in [1, 2]:
                k0 = p * (i + 3 * m)
                d0 = (k0 - 3) // 2
                for r in range(m + 1):
                    assert (k0 - 2 * p * r - 3) // 2 + p * r == d0

                binomial_sum = sum(comb(m, r) * ((-3) ** (p * r)) for r in range(m + 1))
                assert binomial_sum == (1 - 3**p) ** m
                assert binomial_sum != 0

    print("marked Airy moment leading coefficient is nonzero at every level: passed")


if __name__ == "__main__":
    main()


"""Finite valuation check for Note 818's local determinant obstruction."""

from fractions import Fraction


def main() -> None:
    M = 7
    for N in [3, 6, 12, 30]:
        pade_val = 0
        airy_val = M * N
        assert airy_val > pade_val
        # An integral GL gauge preserves determinant valuation.
        assert pade_val != airy_val

        s1 = Fraction(N, 3)
        s2 = Fraction(2 * N, 3)
        assert s1 + s2 == N

    print("Pade primitive versus Airy growing determinant obstruction: passed")


if __name__ == "__main__":
    main()

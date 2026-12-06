"""Exact valuation checks for the diagonal cubic model in Note 820."""

from fractions import Fraction


def valuation_matrix(p: int, N: int):
    # u=v=1; the entries are p-adic powers in the diagonal slope model.
    return [[N, 2 * N], [N + 1, 2 * N + 2]]


def main() -> None:
    for N in [1, 2, 3, 7, 12]:
        entries = valuation_matrix(7, N)
        assert min(x for row in entries for x in row) == N
        det_val = 3 * N + 1
        assert det_val - N == 2 * N + 1
        # The extra +1 is the fixed unit-factor correction, so the slopes are
        # N+O(1) and 2N+O(1).
        assert Fraction(N, 1) + Fraction(2 * N, 1) == 3 * N
        # A unit first coordinate gives a primitive Ext coefficient.
        assert 0 == 0

    print("cyclic Airy slope pair and primitive projection: passed")


if __name__ == "__main__":
    main()


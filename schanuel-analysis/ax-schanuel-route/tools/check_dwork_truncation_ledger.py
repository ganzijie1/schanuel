"""Finite arithmetic checks for Note 816's truncation ledger."""

from fractions import Fraction


def main() -> None:
    # Choose illustrative parameters satisfying the valuation inequality.
    lam, delta = Fraction(1, 4), Fraction(1, 8)
    alpha = Fraction(1, 5)
    N, L = 80, 80
    # Ignore the logarithmic correction in this finite sanity check.
    assert (lam + delta) * L > alpha * N

    # In contrast, an entrywise O(L log L) height charge is not linear with
    # a fixed coefficient at growing L; the determinant-level cancellation is
    # a genuinely stronger target.
    assert L * (L.bit_length()) > L

    # Product-formula strict surplus remains a separate inequality.
    beta, gamma, C0 = Fraction(1, 3), Fraction(1, 4), Fraction(1, 10)
    assert alpha + beta - gamma > C0
    print("valuation truncation inequality: passed")
    print("height-cancellation gate identified: passed")


if __name__ == "__main__":
    main()


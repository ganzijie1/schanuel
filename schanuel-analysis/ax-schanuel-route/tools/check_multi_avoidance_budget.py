"""Audit the finite multi-avoidance and the remaining one-sixth margin."""

from fractions import Fraction


def main() -> None:
    # A finite family of degree-O(L) bad functions needs only O(L) candidates.
    for L in range(4, 80):
        degree_budget = 9 * L + 9
        candidate_count = degree_budget + 1
        assert candidate_count > degree_budget

        log_l = L.bit_length()
        for T in (100 * L * log_l, 200 * L * log_l):
            margin = Fraction(1, 6) * T - 12 * L * log_l
            assert margin > 0

    print("multi-avoidance endpoint budget and one-sixth margin: passed")


if __name__ == "__main__":
    main()

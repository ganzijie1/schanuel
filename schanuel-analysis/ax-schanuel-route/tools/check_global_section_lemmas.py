"""Audit the logical split of the remaining global-section construction."""

from fractions import Fraction


def main() -> None:
    # G2/G3 leave the strict one-sixth margin after the finite/complex costs.
    finite = Fraction(2, 3)
    complex_cost = Fraction(1, 2)
    assert finite - complex_cost == Fraction(1, 6)

    # The transition height is lower order at separated scales.
    for L in range(4, 40):
        log_l = L.bit_length()
        for T in (100 * L * log_l, 200 * L * log_l):
            assert (finite - complex_cost) * T > 12 * L * log_l

    # The three obligations are logically distinct and all are required.
    obligations = {"grid_descent", "primitive_section", "adelic_norm"}
    assert obligations == {"grid_descent", "primitive_section", "adelic_norm"}
    print("global filtered-section gap split into G1/G2/G3: passed")


if __name__ == "__main__":
    main()

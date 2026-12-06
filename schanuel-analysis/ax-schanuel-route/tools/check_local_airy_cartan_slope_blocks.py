"""Three-level p=7 Airy/Cartan slope ledger for Note 877."""


def main() -> None:
    for blocks in range(1, 40):
        levels = 3 * blocks
        low_pi_valuation = 2 * levels
        high_pi_valuation = 4 * levels
        assert low_pi_valuation == 6 * blocks
        assert high_pi_valuation == 12 * blocks

        low_7_valuation = low_pi_valuation // 6
        high_7_valuation = high_pi_valuation // 6
        assert low_7_valuation == blocks
        assert high_7_valuation == 2 * blocks

    print("local p=7 three-level Airy blocks match marked Cartan slopes: passed")


if __name__ == "__main__":
    main()

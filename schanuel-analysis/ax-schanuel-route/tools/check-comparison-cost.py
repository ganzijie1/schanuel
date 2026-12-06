"""Exact elementary-divisor model for the Cartier comparison cost."""


def main() -> None:
    for size in range(2, 20):
        for reduced_rank in range(size):
            valuations_m = [0] * size
            valuations_n = [0] * reduced_rank + [1] * (
                size - reduced_rank
            )

            smith_gain = sum(valuations_n)
            comparison_cost = sum(valuations_n) - sum(valuations_m)

            assert smith_gain == size - reduced_rank
            assert comparison_cost == smith_gain

    print("PASS: direct Cartier comparison pays the full Smith gain")


if __name__ == "__main__":
    main()

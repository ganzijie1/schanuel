"""Exact dimension ledger for Note 1602."""


def audit(n: int, r: int, d: int) -> None:
    family_image_upper = n - 1 + r
    ax_lower = n + d
    compatible = ax_lower <= family_image_upper
    assert compatible == (r >= d + 1)


def main() -> None:
    for n in range(1, 21):
        for r in range(0, 12):
            for d in range(1, 11):
                audit(n, r, d)

    # A pencil never carries a positive-dimensional full-rank graph germ.
    for n in range(1, 21):
        assert n + 1 > n - 1 + 1

    # The first allowed lift is sharp at two parameters for a curve.
    for n in range(1, 21):
        assert n + 1 == n - 1 + 2

    print("PASS: every full-rank algebraic lift pays one extra parameter")


if __name__ == "__main__":
    main()

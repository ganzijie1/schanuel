"""Exact coefficient-height ledger for a lifted Frobenius relation."""

from math import comb, log


PRIMES = (2, 3, 5, 7, 11, 17, 31, 61, 127, 251)


def main() -> None:
    previous_ratio = 0.0
    for p in PRIMES:
        coefficients = [comb(p, j) // p for j in range(1, p)]
        assert all(comb(p, j) % p == 0 for j in range(1, p))

        height = log(max(coefficients)) if max(coefficients) > 1 else 0.0
        finite_gain = log(p)
        ratio = height / finite_gain

        if p >= 5:
            assert ratio > previous_ratio
        previous_ratio = ratio

        print(
            f"p={p}: height={height:.6f}, log(p)={finite_gain:.6f}, "
            f"ratio={ratio:.6f}"
        )

    assert previous_ratio > 20
    print("PASS: Frobenius syzygy height dominates its finite gain")


if __name__ == "__main__":
    main()

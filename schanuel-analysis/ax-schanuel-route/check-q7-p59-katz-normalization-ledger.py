"""Audit the scalar factors in the Q=7, p=59 Katz normalization.

This does not construct the Katz packet matrix.  It only separates factors
which are 59-adic units from the factorial factor appearing in the ordinary
Sym^k presentation of the Bannai--Kings syntomic Eisenstein class.
"""

from math import factorial, gcd


P = 59
N = 14
ROWS = 48


def vp(n: int, p: int = P) -> int:
    value = 0
    while n:
        n //= p
        value += n
    return value


def factorial_profile(start_weight: int, weight_shift: int = 0) -> list[int]:
    # Bannai--Kings use total modular weight w=k+2; Eq. (18) contains k!.
    return [
        vp(start_weight + weight_shift + 6 * row - 2)
        for row in range(ROWS)
    ]


def main() -> None:
    unit_denominators = (2, 4, 6, 7, 14, 48, 64)
    assert all(gcd(d, P) == 1 for d in unit_denominators)
    assert gcd(N, P) == 1

    expected = {
        4: (93, [0] * 10 + [1] * 10 + [2] * 10 + [3] * 9 + [4] * 9),
        32: (115, [0] * 5 + [1] * 10 + [2] * 10 + [3] * 10 + [4] * 10 + [5] * 3),
    }

    for start_weight, (total, profile) in expected.items():
        actual = factorial_profile(start_weight)
        assert actual == profile
        assert sum(actual) == total

        shifted = factorial_profile(start_weight, P - 1)
        assert shifted != actual
        # Multiplication by an Iwasawa-algebra unit cannot change row-wise
        # p-valuations, so the ordinary factorial basis is not the bounded
        # divided-power/Katz measure lattice.
        print(
            f"K0={start_weight}: v_59(product (w_i-2)!)={total}; "
            f"after weight shift 58 the total is {sum(shifted)}"
        )

    assert factorial(P) % P == 0
    print("14^k and denominators 2,4,6,7,14,48,64 are 59-adic units")
    print("factorial normalization is nonunit; divided-power moments are required")
    print("p-depletion (1-Frobenius*) is not tested as a scalar unit here")


if __name__ == "__main__":
    main()

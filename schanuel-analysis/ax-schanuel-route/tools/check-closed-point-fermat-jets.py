"""Exact binomial checks for closed-point Fermat jet collapse."""

from math import comb


def main() -> None:
    for p in (2, 3, 5, 7):
        for residue_degree in (1, 2, 3):
            q = p**residue_degree
            for level in (1, 2, 3):
                jet_order = p**level
                dilation = jet_order * (q - 1)

                assert dilation % p == 0
                assert all(
                    comb(dilation, order) % p == 0
                    for order in range(1, jet_order)
                )

                for torus_value in range(1, p):
                    assert pow(torus_value, dilation, p) == 1

            print(
                f"p={p}, f={residue_degree}: point and jet collapse verified"
            )

    print("PASS: closed-point Fermat neighborhoods collapse through p^s-1")


if __name__ == "__main__":
    main()

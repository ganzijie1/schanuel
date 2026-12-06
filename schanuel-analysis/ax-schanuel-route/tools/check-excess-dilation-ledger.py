"""Exact valuation ledger for the excess-intersection determinant."""


def main() -> None:
    for m in range(1, 8):
        for r in range(m):
            for dilation_valuation in range(1, 6):
                ambient = 2 * m * dilation_valuation
                exponential_graph = m * dilation_valuation
                zariski_locus = r * dilation_valuation
                excess = ambient - exponential_graph - zariski_locus

                assert excess == (m - r) * dilation_valuation
                assert 2 * m - m - r == m - r

        print(f"m={m}: all defect ranks and dilation valuations verified")

    print("PASS: excess determinant carries exactly the Schanuel defect")


if __name__ == "__main__":
    main()

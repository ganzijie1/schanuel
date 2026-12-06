"""Exact finite audit of the rank inequalities in Note 559."""


def check(limit: int = 40) -> None:
    cases = 0
    for n in range(2, limit + 1):
        d = n - 1
        for r in range(1, d + 1):
            q = d - r
            for rho in range(0, n + 1):
                for s in range(0, r + 1):
                    if rho == n:
                        # All toric coordinates are constant on the fibre.
                        if s != 0:
                            continue
                        assert s <= r - 1
                        cases += 1
                        continue

                    for k in range(0, min(r, rho) + 1):
                        rotundity = rho <= q + k
                        ax_upper = n - rho + s <= 2 * r - k
                        if not (rotundity and ax_upper):
                            continue

                        assert s <= r - 1, (n, q, r, rho, s, k)
                        assert r - s >= 1, (n, q, r, rho, s, k)
                        cases += 1

    assert cases > 0
    print(f"note 559 rank ledger passed ({cases} admissible cases)")


if __name__ == "__main__":
    check()

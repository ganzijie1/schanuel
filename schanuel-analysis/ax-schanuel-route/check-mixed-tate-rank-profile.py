"""Check the rational Ext^1 rank profile for MT(Z[1/6])."""


def ext1_rank(weight: int) -> int:
    if weight < 1:
        raise ValueError("weight must be positive")
    if weight == 1:
        # rank Z[1/6]^x = 2, generated rationally by 2 and 3
        return 2
    # Localization at 2 and 3 changes no higher rational K-rank.
    # Borel: rank K_{2n-1}(Z) is 1 for odd n and 0 for even n.
    return int(weight % 2 == 1)


def main() -> None:
    expected = [2, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0]
    actual = [ext1_rank(n) for n in range(1, len(expected) + 1)]
    assert actual == expected
    assert all(min(actual[n - 1], actual[n]) < 2 for n in range(1, len(actual)))
    print("weight :", *range(1, len(actual) + 1))
    print("rank   :", *actual)
    print("No adjacent weights support a rank-two Ext^1 chain.")


if __name__ == "__main__":
    main()

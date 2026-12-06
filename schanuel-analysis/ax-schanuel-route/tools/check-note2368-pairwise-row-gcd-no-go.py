"""Check the full-row and sparse pairwise-GCD lower-bound no-go."""

import math


def rows(size):
    return [
        math.prod(2**m * 3**n - 1 for n in range(1, size + 1))
        for m in range(1, size + 1)
    ]


def pairwise_bound(values, indices):
    gain = sum(math.log(values[i]) for i in indices)
    loss = sum(
        math.log(math.gcd(values[indices[a]], values[indices[b]]))
        for a in range(len(indices))
        for b in range(a)
    )
    return gain - loss


def best_sparse_bound(size):
    values = rows(size)
    gcd_logs = [[0.0] * size for _ in range(size)]
    for i in range(size):
        for j in range(i):
            gcd_logs[i][j] = gcd_logs[j][i] = math.log(math.gcd(values[i], values[j]))

    best = max(
        pairwise_bound(values, list(range(size - count, size)))
        for count in range(1, size + 1)
    )
    chosen = []
    remaining = set(range(size))
    while remaining:
        pick = max(
            remaining,
            key=lambda i: math.log(values[i]) - sum(gcd_logs[i][j] for j in chosen),
        )
        chosen.append(pick)
        remaining.remove(pick)
        best = max(best, pairwise_bound(values, chosen))
    return best


def main():
    full = {}
    for size in (8, 10, 12):
        values = rows(size)
        full[size] = pairwise_bound(values, list(range(size))) / size**3
    assert full[8] > math.log(6) / 6
    assert full[10] < math.log(6) / 6
    assert full[12] < 0

    sparse = {}
    for size in (12, 16, 20, 24, 30, 40):
        sparse[size] = best_sparse_bound(size) / size**3
    assert sparse[20] > math.log(6) / 6
    assert sparse[24] < math.log(6) / 6
    assert sparse[40] < 0.23

    print("full-row pairwise bounds:", full)
    print("best top-interval/greedy sparse bounds:", sparse)
    print("PASS: pairwise row-GCD subtraction falls below the required threshold")


if __name__ == "__main__":
    main()

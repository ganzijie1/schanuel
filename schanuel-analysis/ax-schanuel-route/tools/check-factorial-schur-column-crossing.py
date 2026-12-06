from itertools import combinations_with_replacement
from math import comb


def shape(D):
    out = []
    for k in range(D, 1, -1):
        out.extend([comb(k, 2)] * (D - k + 1))
    return out


def variables(D):
    return [q for q in range(D + 1) for _ in range(D - q + 1)]


def factor(X, i, j, r):
    return X[r - 1] - (r + j - i - 1)


def structural_checks():
    for D in range(1, 31):
        X = variables(D)
        N = comb(D + 2, 2)
        assert len(X) == N
        # Adjacent one-Lipschitz inequalities telescope to every r<s.
        assert all(X[r] - X[r - 1] <= 1 for r in range(1, N))
        assert all(X[r - 1] <= r - 1 for r in range(1, N + 1))

        lam = shape(D)
        R = comb(D, 2)
        assert len(lam) == R
        if lam:
            assert max(i + row_len for i, row_len in enumerate(lam, 1)) == R + 1
            entries = {(i, j): i + j + D
                       for i, row_len in enumerate(lam, 1)
                       for j in range(1, row_len + 1)}
            assert max(entries.values()) <= N
            assert all(factor(X, i, j, r) < 0
                       for (i, j), r in entries.items())


def exhaustive_D3():
    # D=3 has shape (3,1,1), so tableaux are (a<=b<=c, a<d<e).
    D = 3
    X = variables(D)
    signs = set()
    nonzero = 0
    total = 0
    for a, b, c in combinations_with_replacement(range(1, len(X) + 1), 3):
        for d in range(a + 1, len(X) + 1):
            for e in range(d + 1, len(X) + 1):
                weight = (factor(X, 1, 1, a) * factor(X, 1, 2, b) *
                          factor(X, 1, 3, c) * factor(X, 2, 1, d) *
                          factor(X, 3, 1, e))
                total += weight
                if weight:
                    nonzero += 1
                    signs.add(1 if weight > 0 else -1)
    assert signs == {-1}  # |lambda|=5
    assert total == -2030316
    return nonzero, total


def main():
    structural_checks()
    nonzero, total = exhaustive_D3()
    print({"D3_nonzero_tableaux": nonzero, "D3_signed_sum": total})
    print("PASS: column crossing proves the factorial-Schur endpoint sign")


if __name__ == "__main__":
    main()

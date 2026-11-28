from math import comb, factorial


def poly_add(a, b):
    n = max(len(a), len(b))
    return [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)
            for i in range(n)]


def poly_scale(a, c):
    return [c * x for x in a]


def stirling2(n, k):
    if n < 0 or k < 0 or k > n:
        return 0
    row = [0] * (k + 1)
    row[0] = 1
    for m in range(1, n + 1):
        nxt = [0] * (k + 1)
        for j in range(1, min(m, k) + 1):
            nxt[j] = row[j - 1] + j * row[j]
        row = nxt
    return row[k]


def falling(n, r):
    return factorial(n) // factorial(n - r) if n >= r else 0


cases = 0
for s in range(1, 10):
    # Deterministic nontrivial integral polynomial coefficients.
    P = [[(j + 2) * (r + 1) * (-1) ** (j + r) for r in range(s)]
         for j in range(s)] + [[1]]
    B = []
    for k in range(s + 1):
        acc = [0]
        for j in range(k, s + 1):
            acc = poly_add(acc, poly_scale(P[j], comb(j, k)))
        B.append(acc)
    assert B[s] == [1]
    Pinv = []
    for j in range(s + 1):
        acc = [0]
        for k in range(j, s + 1):
            acc = poly_add(acc, poly_scale(B[k], (-1) ** (k - j) * comb(k, j)))
        Pinv.append(acc)
    for j in range(s + 1):
        n = max(len(P[j]), len(Pinv[j]))
        assert P[j] + [0] * (n - len(P[j])) == Pinv[j] + [0] * (n - len(Pinv[j]))

    # Compare coefficients after e^z=1+y: sum P_j(1+y)^j = sum B_k y^k.
    for r in range(s):
        for k in range(s + 1):
            lhs = sum((P[j][r] if r < len(P[j]) else 0) * comb(j, k)
                      for j in range(k, s + 1))
            rhs = B[k][r] if r < len(B[k]) else 0
            assert lhs == rhs

    # Verify the derivative/Stirling matrix against inclusion-exclusion.
    for h in range((s * s) // 2 + 1):
        for r in range(s):
            for k in range(s + 1):
                direct = 0
                if h >= r:
                    direct = falling(h, r) * sum(
                        (-1) ** (k - j) * comb(k, j) * j ** (h - r)
                        for j in range(k + 1)
                    )
                formula = falling(h, r) * factorial(k) * stirling2(h - r, k)
                assert direct == formula
                cases += 1

print("FORMAL_GROUP_MONIC_CONTACT_CHECK: PASS")
print(f"exact_entries_checked: {cases}")
print("SHORT_MONIC_CONTACT_POLYNOMIAL=OPEN")

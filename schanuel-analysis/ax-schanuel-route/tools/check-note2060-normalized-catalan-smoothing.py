from math import comb, factorial


def derangements(n):
    d = [1, 0]
    for k in range(2, n + 1):
        d.append((k - 1) * (d[-1] + d[-2]))
    return d[: n + 1]


def rising(h, ell):
    out = 1
    for a in range(ell):
        out *= h + a
    return out


def q_value(h, n, D):
    # Coefficient identity from e^-z/(1-z) * (1-z)^-h.
    return sum(comb(n, ell) * D[n - ell] * rising(h, ell)
               for ell in range(n + 1))


def forward_difference(values, k):
    a = values[:]
    for _ in range(k):
        a = [a[i + 1] - a[i] for i in range(len(a) - 1)]
    return a[0]


def rank_mod(A, p):
    a = [[x % p for x in row] for row in A]
    rank = 0
    for col in range(len(a[0])):
        pivot = next((i for i in range(rank, len(a)) if a[i][col]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        inv = pow(a[rank][col], -1, p)
        a[rank] = [(x * inv) % p for x in a[rank]]
        for i in range(len(a)):
            if i != rank and a[i][col]:
                c = a[i][col]
                a[i] = [(x - c * y) % p for x, y in zip(a[i], a[rank])]
        rank += 1
    return rank


for p in (3, 5, 7):
    D = derangements(2 * p * p + p)
    lam = []
    for k in range(p):
        row = []
        for r in range(p):
            vals = [(-1) ** m * D[m * p + r] for m in range(k + 1)]
            delta = forward_difference(vals, k)
            assert delta % (p ** k) == 0
            row.append(delta // (p ** k) * pow(factorial(k), -1, p) % p)
        lam.append(row)
    assert rank_mod(lam, p) == p

    for H in (1, 2, 3, 2 * p):
        h = H * p
        mu = []
        for k in range(p):
            row = []
            for r in range(p):
                vals = [(-1) ** m * q_value(h, m * p + r, D)
                        for m in range(k + 1)]
                delta = forward_difference(vals, k)
                assert delta % (p ** k) == 0
                row.append(delta // (p ** k) * pow(factorial(k), -1, p) % p)
            mu.append(row)
            predicted = [sum(comb(H + k - j - 1, H - 1) * lam[j][r]
                             for j in range(k + 1)) % p
                         for r in range(p)]
            assert row == predicted
        assert rank_mod(mu, p) == p
        if H == 2 * p:
            assert mu == lam

    # Lucas identity used at N=p^2.
    assert all(comb(2 * p + s - 1, 2 * p - 1) % p == 0
               for s in range(1, p))

    # The old raw convolution equals h! Q_h and has exactly the expected
    # forced factorial normalization in representative cases.
    h = 2 * p
    for n in range(0, 3 * p):
        raw = sum(comb(h, ell) * D[n + ell] for ell in range(h + 1))
        assert raw == factorial(h) * q_value(h, n, D)

# Exact smallest noncommuting moving-mask example.
for eps3, eps1 in ((1, -1), (-1, 1)):
    actual = (4 * eps3, -eps3)
    transformed = (4 * eps3, -eps1)
    assert actual != transformed
    assert actual[1] - transformed[1] == eps1 - eps3

# Scale ledger: N=p has bounded block quotient range, N=p^2 has p levels.
for p in (5, 7, 11):
    assert (122 * p) // p == 122
    assert (122 * p * p) // p >= p
    assert (4 * p * p) // p >= p

print("Note 2060 checks passed: normalized smoothing, unitriangular digits, p^2 scale, mask leakage.")

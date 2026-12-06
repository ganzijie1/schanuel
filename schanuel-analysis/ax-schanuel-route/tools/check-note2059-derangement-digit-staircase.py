from math import factorial


def derangements(n):
    d = [1, 0]
    for k in range(2, n + 1):
        d.append((k - 1) * (d[-1] + d[-2]))
    return d[: n + 1]


def add(a, b):
    c = [0] * max(len(a), len(b))
    for i, x in enumerate(a):
        c[i] += x
    for i, x in enumerate(b):
        c[i] += x
    while len(c) > 1 and c[-1] == 0:
        c.pop()
    return c


def scale(a, q):
    return [q * x for x in a]


def mul_x(a):
    return [0] + a


def shift_minus_one(a):
    out = [0]
    for i, ai in enumerate(a):
        term = [ai * ((-1) ** (i - k)) * factorial(i) //
                (factorial(k) * factorial(i - k)) for k in range(i + 1)]
        out = add(out, term)
    return out


def peval(a, x):
    out = 0
    for ai in reversed(a):
        out = out * x + ai
    return out


def build_polys(p, depth, D):
    P = [[[D[r]] for r in range(p)]]
    for j in range(1, depth):
        row = [[] for _ in range(p)]
        row[0] = scale(mul_x(shift_minus_one(P[j - 1][p - 1])), -1)
        for r in range(1, p):
            row[r] = add(scale(row[r - 1], r), mul_x(P[j - 1][r - 1]))
        assert all(len(row[r]) - 1 <= j for r in range(p))
        P.append(row)
    return P


def mat_rank_mod(A, p):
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
                q = a[i][col]
                a[i] = [(x - q * y) % p for x, y in zip(a[i], a[rank])]
        rank += 1
    return rank


def det_bareiss(A):
    a = [row[:] for row in A]
    n = len(a)
    sign, prev = 1, 1
    for k in range(n - 1):
        if a[k][k] == 0:
            q = next(i for i in range(k + 1, n) if a[i][k] != 0)
            a[k], a[q] = a[q], a[k]
            sign *= -1
        pivot = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                a[i][j] = (a[i][j] * pivot - a[i][k] * a[k][j]) // prev
        prev = pivot
    return sign * a[-1][-1]


def vp(n, p):
    assert n
    n = abs(n)
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def forward_difference(values, k):
    a = values[:]
    for _ in range(k):
        a = [a[i + 1] - a[i] for i in range(len(a) - 1)]
    return a[0]


for p in (3, 5, 7, 11):
    max_n = (p + 3) * p
    D = derangements(max_n)
    P = build_polys(p, p + 1, D)

    # Digit expansion, including values beyond the interpolation rows.
    for d in range(1, min(p, 5) + 1):
        mod = p ** d
        for m in range(0, p + 2):
            for r in range(p):
                lhs = ((-1) ** m * D[m * p + r]) % mod
                rhs = sum((p ** j) * peval(P[j][r], m) for j in range(d)) % mod
                assert lhs == rhs

    lam = [[(P[j][r][j] if j < len(P[j][r]) else 0) % p
            for r in range(p)] for j in range(p + 1)]
    assert mat_rank_mod(lam[:p], p) == p
    assert all((lam[p][r] - lam[p - 1][r] + lam[0][r]) % p == 0
               for r in range(p))

    # T and its displayed inverse S.
    for j in range(1, p + 1):
        u = lam[j - 1]
        Tu = [(-u[-1]) % p]
        for r in range(1, p):
            Tu.append((r * Tu[-1] + u[r - 1]) % p)
        assert Tu == lam[j]
    for basis in range(p):
        u = [int(i == basis) for i in range(p)]
        Tu = [(-u[-1]) % p]
        for r in range(1, p):
            Tu.append((r * Tu[-1] + u[r - 1]) % p)
        STu = [(Tu[k + 1] - (k + 1) * Tu[k]) % p for k in range(p - 1)]
        STu.append((-Tu[0]) % p)
        assert STu == u

    # Finite differences and one exact-valuation minor for each R.
    for k in range(p):
        for r in range(p):
            vals = [((-1) ** m) * D[m * p + r] for m in range(k + 1)]
            delta = forward_difference(vals, k)
            assert delta % (p ** k) == 0
            assert (delta // (p ** k) - factorial(k) * lam[k][r]) % p == 0
    for R in range(1, p + 1):
        cols = None
        from itertools import combinations
        for candidate in combinations(range(p), R):
            feature = [[lam[k][r] for r in candidate] for k in range(R)]
            if mat_rank_mod(feature, p) == R:
                cols = candidate
                break
        assert cols is not None
        raw = [[((-1) ** m) * D[m * p + r] for r in cols] for m in range(R)]
        assert vp(det_bareiss(raw), p) == R * (R - 1) // 2

    # Factorial support and first nonzero digit.
    for m in range(p):
        for r in range(p):
            nfac = factorial(m * p + r)
            assert vp(nfac, p) == m
            assert (nfac // (p ** m) - ((-1) ** m) * factorial(m) * factorial(r)) % p == 0

print("Note 2059 checks passed: digit expansion, cyclic rank, saturation, exact minors, factorial channel.")

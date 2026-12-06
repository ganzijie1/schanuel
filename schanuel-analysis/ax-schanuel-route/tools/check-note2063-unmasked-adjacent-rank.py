from math import factorial


MOD = 1009


def poly_add(a, b):
    out = dict(a)
    for e, c in b.items():
        out[e] = (out.get(e, 0) + c) % MOD
    return {e: c for e, c in out.items() if c}


def poly_mul(a, b):
    out = {}
    for e, c in a.items():
        for f, d in b.items():
            out[e + f] = (out.get(e + f, 0) + c * d) % MOD
    return {e: c for e, c in out.items() if c}


def poly_scale(a, c):
    return {e: x * c % MOD for e, x in a.items() if x * c % MOD}


def chebyshev_rows(max_d):
    # Polynomials in z.
    T = [{0: 1}, {1: 1}]
    U = [{0: 1}, {1: 2}]
    for d in range(2, max_d + 1):
        T.append(poly_add(poly_scale({e + 1: c for e, c in T[-1].items()}, 2),
                          poly_scale(T[-2], -1)))
        U.append(poly_add(poly_scale({e + 1: c for e, c in U[-1].items()}, 2),
                          poly_scale(U[-2], -1)))
    return T, U


def substitute_inverse_and_shift(zpoly, common):
    out = {}
    for ez, c in zpoly.items():
        for et, d in common.items():
            out[et - ez] = (out.get(et - ez, 0) + c * d) % MOD
    assert all(e >= 0 for e in out)
    return {e: c for e, c in out.items() if c}


def rank_mod(A):
    a = [[x % MOD for x in row] for row in A]
    rank = 0
    for col in range(len(a[0])):
        pivot = next((i for i in range(rank, len(a)) if a[i][col]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        inv = pow(a[rank][col], -1, MOD)
        a[rank] = [(x * inv) % MOD for x in a[rank]]
        for i in range(len(a)):
            if i != rank and a[i][col]:
                c = a[i][col]
                a[i] = [(x - c * y) % MOD for x, y in zip(a[i], a[rank])]
        rank += 1
    return rank


def derangements(n):
    d = [1, 0]
    for k in range(2, n + 1):
        d.append((k - 1) * (d[-1] + d[-2]) % MOD)
    return d[: n + 1]


def beta(m, k, b=3, q=2):
    return (factorial(m + b + k) * factorial(q) *
            pow(factorial(m + b + k + q + 1), -1, MOD)) % MOD


for g in range(3, 9):
    n = 2 * g + 1
    L = 4 * g + 7
    h = 2
    C = 3 * g + 10
    common = poly_mul({0: 1, 1: -2 % MOD, 2: 1}, {C - 1: 1})
    T, U = chebyshev_rows(g)
    moments = derangements(C + L + g + 5)

    rows = []
    rows_jump = []
    jump = L // 2
    for rr in range(n):
        d = abs(rr - g)
        eps = 0 if d == 0 else (-1 if rr < g else 1)
        P = substitute_inverse_and_shift(T[d], common)
        D = {} if d == 0 else poly_scale(substitute_inverse_and_shift(U[d - 1], common), eps)

        def functional(poly, shift):
            return sum(c * moments[e + shift] for e, c in poly.items()) % MOD

        row = []
        row_jump = []
        for k in range(n):
            x = 0
            y = 0
            for m in range(L):
                pv = functional(P, m) * beta(m, k)
                dv = functional(D, m) * beta(m + 1, k)
                x = (x + pv + dv) % MOD
                eta = 1 if m < jump else -1
                y = (y + pv + eta * dv) % MOD
            row.append(x)
            row_jump.append(y)
        rows.append(row)
        rows_jump.append(row_jump)

    assert rank_mod(rows) <= n - g + 2
    assert rank_mod(rows) < n
    assert rank_mod(rows_jump) == n

# Direct polynomial form of the two Chebyshev identities.
T, U = chebyshev_rows(12)
for d in range(1, 12):
    # z-polynomial comparison after multiplying t=1/z is encoded by
    # z*T_d +/- z*U terms with one exponent shift.
    lhs_plus = poly_add(T[d], U[d - 1])
    # Numerical evaluation is enough to guard the recurrence convention.
    for z in (2, 3, 7):
        tv = sum(c * pow(z, e, MOD) for e, c in T[d].items()) % MOD
        uv = sum(c * pow(z, e, MOD) for e, c in U[d - 1].items()) % MOD
        ud = sum(c * pow(z, e, MOD) for e, c in U[d].items()) % MOD
        um2 = 0 if d == 1 else sum(c * pow(z, e, MOD) for e, c in U[d - 2].items()) % MOD
        assert (tv * pow(z, -1, MOD) + uv - ud * pow(z, -1, MOD)) % MOD == 0
        assert (tv * pow(z, -1, MOD) - uv + um2 * pow(z, -1, MOD)) % MOD == 0

print("Note 2063 checks passed: constant-mask rank defect and interior-jump rescue.")

from math import factorial, gcd, lcm

from flint import fmpq, fmpz_mat


def stirling_table(nmax, kmax):
    S = [[0] * (kmax + 1) for _ in range(nmax)]
    S[0][0] = 1
    for n in range(1, nmax):
        for k in range(1, min(n, kmax) + 1):
            S[n][k] = S[n - 1][k - 1] + k * S[n - 1][k]
    return S


def derivative_column(N, k, r, S):
    return [
        0
        if h < r
        else factorial(h) // factorial(h - r) * factorial(k) * S[h - r][k]
        for h in range(N)
    ]


def exp_column(N, j, r):
    return [
        0 if h < r else factorial(h) // factorial(h - r) * j ** (h - r)
        for h in range(N)
    ]


def hnf_basis(rows, N):
    H = fmpz_mat(rows).hnf()
    return fmpz_mat([[H[i, j] for j in range(N)] for i in range(N)])


def endpoint_data(s, bandwidth=0, transform=False):
    N = s * s // 2
    S = stirling_table(N, s)
    labels = [
        (k, r)
        for k in range(s)
        for r in range(s)
        if k + r <= s - 1 + bandwidth
    ]
    rows = [derivative_column(N, k, r, S) for k, r in labels]
    At = fmpz_mat(rows)
    if transform:
        H, T = At.hnf(transform=True)
    else:
        H, T = At.hnf(), None
    H0 = fmpz_mat([[H[i, j] for j in range(N)] for i in range(N)])
    b = fmpz_mat(N, 1, [factorial(s) * S[h][s] for h in range(N)])
    u = H0.transpose().solve(b)
    grade = 1
    for i in range(N):
        grade = lcm(grade, int(u[i, 0].denominator))
    return grade, H0, u, b, T, labels, S


def intersect_congruences(R, M, r, m):
    if m == 1:
        return R, M
    d = gcd(M, m)
    if (r - R) % d:
        return None
    mm = m // d
    q = ((r - R) // d * pow(M // d, -1, mm)) % mm
    modulus = M * mm
    return (R + M * q) % modulus, modulus


def one_column_multiplier(u, v):
    R, M = 0, 1
    for x, y in zip(u, v):
        scale = lcm(int(x.denominator), int(y.denominator))
        a, b = int(y * scale), int(x * scale)
        d = gcd(abs(a), scale)
        if b % d:
            return None
        modulus = scale // d
        if modulus == 1:
            continue
        residue = (b // d * pow((a // d) % modulus, -1, modulus)) % modulus
        out = intersect_congruences(R, M, residue, modulus)
        if out is None:
            return None
        R, M = out
    return R, M


expected_grades = [1, 1, 1, 1, 1, 2, 5, 125, 7, 7, 343]
for s, expected in zip(range(2, 13), expected_grades):
    grade, *_ = endpoint_data(s)
    assert grade == expected
    if s >= 7:
        repaired, *_ = endpoint_data(s, bandwidth=1)
        assert repaired == 1


# Exact dual certificate for the first failure, in the exponential basis.
s, N, modulus = 7, 24, 32768
ell = [
    0, 0, -16384, 0, -4096, 0, 2048, 10208,
    -1904, 15088, 16280, -14762, -8403, 11148,
    -13475, -4780, -11910, -7440, -2838, -1146,
    -279, -124, 1, 0,
]
exp_labels = [(j, r) for j in range(s) for r in range(s - j)]
for j, r in exp_labels:
    c = exp_column(N, j, r)
    assert sum(ell[h] * c[h] for h in range(N)) % modulus == 0
S7 = stirling_table(N, s)
b7 = [factorial(s) * S7[h][s] for h in range(N)]
assert sum(ell[h] * b7[h] for h in range(N)) % modulus == modulus // 2


# Determine all repairing single columns in the first omitted band using
# one HNF quotient per s, rather than recomputing HNF for every candidate.
expected_single = {
    7: {(3, 4)},
    8: {(3, 5)},
    9: {(4, 5)},
    10: {(k, 10 - k) for k in range(1, 10)},
    11: {(4, 7)},
    12: set(),
}
for s in range(7, 13):
    N = s * s // 2
    grade, H0, uM, _, _, _, S = endpoint_data(s)
    u = [uM[i, 0] for i in range(N)]
    good = set()
    for k in range(1, s):
        r = s - k
        c = fmpz_mat(N, 1, derivative_column(N, k, r, S))
        vM = H0.transpose().solve(c)
        v = [vM[i, 0] for i in range(N)]
        if one_column_multiplier(u, v) is not None:
            good.add((k, r))
    assert good == expected_single[s]


def nearest_integer(q):
    n, d = int(q.numerator), int(q.denominator)
    return (n + d // 2) // d if n >= 0 else -((-n + d // 2) // d)


def attainable_height(s):
    grade, H0, u, b, T, labels, _ = endpoint_data(s, transform=True)
    assert grade == 1
    N, Q = s * s // 2, len(labels)
    ui = fmpz_mat(N, 1, [int(u[i, 0]) for i in range(N)])
    T0 = fmpz_mat([[T[i, j] for j in range(Q)] for i in range(N)])
    c = T0.transpose() * ui
    d = Q - N
    if d:
        K = fmpz_mat([[T[N + i, j] for j in range(Q)] for i in range(d)]).lll()
        G = K * K.transpose()
        x = G.solve(-(K * c))
        t = fmpz_mat(d, 1, [nearest_integer(x[i, 0]) for i in range(d)])
        c += K.transpose() * t
        for _ in range(20):
            changed = False
            for i in range(d):
                dot = sum(int(K[i, j]) * int(c[j, 0]) for j in range(Q))
                norm = sum(int(K[i, j]) ** 2 for j in range(Q))
                q = nearest_integer(fmpq(-dot, norm))
                if q:
                    for j in range(Q):
                        c[j, 0] += q * K[i, j]
                    changed = True
            if not changed:
                break
    A = fmpz_mat([derivative_column(N, k, r, stirling_table(N, s)) for k, r in labels]).transpose()
    assert A * c == b
    return max([1] + [abs(int(c[i, 0])) for i in range(Q)])


expected_heights = {2: 1, 3: 2, 4: 153, 5: 8244, 6: 17816605}
for s, expected in expected_heights.items():
    assert attainable_height(s) == expected


print("TRIANGULAR_ENDPOINT_GRADE_BANDWIDTH_CHECK: PASS")
print("GRADE_RANGE: s=2..12")
print("FIRST_FAILURE: s=7, grade=2")
print("MINIMUM_REPAIR_BANDWIDTH_s7_TO_s12: 1")

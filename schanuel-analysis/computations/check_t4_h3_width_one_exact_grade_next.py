import sys
from math import factorial, gcd, lcm

from flint import fmpz_mat


def stirling_table(nmax, kmax):
    table = [[0] * (kmax + 1) for _ in range(nmax)]
    table[0][0] = 1
    for n in range(1, nmax):
        for k in range(1, min(n, kmax) + 1):
            table[n][k] = table[n - 1][k - 1] + k * table[n - 1][k]
    return table


def derivative_column(N, k, r, table):
    return [
        0 if h < r else factorial(h) // factorial(h - r) * factorial(k) * table[h - r][k]
        for h in range(N)
    ]


def exact_grade(s, extra_band=0):
    N = s * s // 2
    table = stirling_table(N, s)
    labels = [
        (k, r)
        for k in range(s)
        for r in range(s)
        if k + r <= s + extra_band
    ]
    hnf = fmpz_mat([derivative_column(N, k, r, table) for k, r in labels]).hnf()
    basis = fmpz_mat([[hnf[i, j] for j in range(N)] for i in range(N)])
    endpoint = fmpz_mat(N, 1, [factorial(s) * table[h][s] for h in range(N)])
    coordinates = basis.transpose().solve(endpoint)
    grade = 1
    for i in range(N):
        grade = lcm(grade, int(coordinates[i, 0].denominator))
    return grade, basis, coordinates, endpoint, labels, table


def vp(n, p):
    out = 0
    while n % p == 0 and n:
        n //= p
        out += 1
    return out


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


def single_next_band_repairs(s, basis, coordinates, table):
    N = s * s // 2
    u = [coordinates[i, 0] for i in range(N)]
    good = {}
    for k in range(2, s):
        r = s + 1 - k
        if not (0 <= r < s):
            continue
        column = fmpz_mat(N, 1, derivative_column(N, k, r, table))
        vM = basis.transpose().solve(column)
        multiplier = one_column_multiplier(u, [vM[i, 0] for i in range(N)])
        if multiplier is not None:
            good[(k, r)] = multiplier
    return good


def local_certificate(basis, coordinates, endpoint, labels, table, s, p):
    N = s * s // 2
    target = max(vp(int(coordinates[i, 0].denominator), p) for i in range(N))
    columns = [derivative_column(N, k, r, table) for k, r in labels]
    b = [int(endpoint[h, 0]) for h in range(N)]
    best = None
    for i in range(N):
        if vp(int(coordinates[i, 0].denominator), p) != target:
            continue
        unit = fmpz_mat(N, 1, [1 if h == i else 0 for h in range(N)])
        dual = basis.solve(unit)
        scale = 1
        for h in range(N):
            scale = lcm(scale, int(dual[h, 0].denominator))
        exponent = vp(scale, p)
        ell = [int(scale * dual[h, 0]) for h in range(N)]
        modulus = p ** exponent
        reduced = [x % modulus for x in ell]
        anchor_pairing = sum(reduced[h] * b[h] for h in range(N)) % modulus
        if vp(anchor_pairing, p) >= exponent:
            continue
        candidate = (exponent, modulus, reduced, anchor_pairing)
        if best is None or candidate[0] < best[0]:
            best = candidate
    assert best is not None
    _, modulus, reduced, anchor_pairing = best
    for col in columns:
        assert sum(reduced[h] * col[h] for h in range(N)) % modulus == 0
    assert vp(anchor_pairing, p) == vp(modulus, p) - target
    return modulus, reduced, anchor_pairing


s = int(sys.argv[1]) if len(sys.argv) > 1 else 13
extra_band = int(sys.argv[2]) if len(sys.argv) > 2 else 0
grade, basis, coordinates, endpoint, labels, table = exact_grade(s, extra_band)
print(f"WIDTH_ONE_EXACT_GRADE_s{s}_EXTRA_BAND_{extra_band}: {grade}")
if s == 13 and extra_band in (0, 1):
    assert grade == (49 if extra_band == 0 else 1)
if s == 13 and extra_band == 0:
    modulus, ell, pairing = local_certificate(
        basis, coordinates, endpoint, labels, table, s, 7
    )
    print(f"LOCAL_CERTIFICATE_MODULUS: {modulus}")
    print(f"LOCAL_CERTIFICATE_ANCHOR_PAIRING: {pairing}")
    exp_pairing = sum(ell[h] * 13**h for h in range(13 * 13 // 2)) % modulus
    print(f"LOCAL_CERTIFICATE_EXPONENTIAL_PAIRING: {exp_pairing}")
    assert vp(exp_pairing, 7) == 8
    print("LOCAL_CERTIFICATE_VECTOR:", ell)
    print("SINGLE_NEXT_BAND_REPAIRS:", single_next_band_repairs(s, basis, coordinates, table))

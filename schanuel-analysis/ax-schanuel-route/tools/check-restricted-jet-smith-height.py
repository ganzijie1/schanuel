#!/usr/bin/env python3
"""Rank and saturated integer-kernel audit for Note 1472.

The target coordinates are b,c rather than z1,z2.  Since
z=log(1+b) is a unitriangular change on every finite jet space, this leaves
the rational rank and coefficient kernel unchanged.
"""

from fractions import Fraction
from math import comb, factorial, gcd, log

from flint import fmpz_mat


def lcm(a, b):
    return a // gcd(a, b) * b


def monomials_abc(D):
    return [(i, j, d - i - j)
            for d in range(D + 1)
            for i in range(d + 1)
            for j in range(d - i + 1)]


def log_powers(D, cutoff):
    """Coefficients of L(x)^i below x^cutoff, L=log(1+x)."""
    L = [Fraction(0) for _ in range(cutoff)]
    for q in range(1, cutoff):
        L[q] = Fraction((-1) ** (q + 1), q)
    powers = [[Fraction(0) for _ in range(cutoff)] for _ in range(D + 1)]
    powers[0][0] = Fraction(1)
    for p in range(1, D + 1):
        for old_degree, old_coeff in enumerate(powers[p - 1]):
            if not old_coeff:
                continue
            for q in range(1, cutoff - old_degree):
                powers[p][old_degree + q] += old_coeff * L[q]
    return powers


def rational_jet_rows(D, cutoff):
    """Matrix of a^i b^j c^k after a=L(c)-L(b), by target total degree."""
    source = monomials_abc(D)
    lp = log_powers(D, cutoff)
    rows = []
    labels = []
    for total in range(cutoff):
        for ub in range(total + 1):
            vc = total - ub
            row = []
            for i, j, k in source:
                value = Fraction(0)
                for r in range(i + 1):
                    db = ub - j
                    dc = vc - k
                    if db < 0 or dc < 0:
                        continue
                    value += (Fraction(comb(i, r) * (-1) ** (i - r))
                              * lp[i - r][db] * lp[r][dc])
                row.append(value)
            rows.append(row)
            labels.append((ub, vc))
    return source, labels, rows


def primitive_integer_rows(qrows):
    """Clear each target row independently and remove its integer content."""
    ans = []
    scales = []
    for row in qrows:
        denominator = 1
        for x in row:
            denominator = lcm(denominator, x.denominator)
        integers = [x.numerator * (denominator // x.denominator) for x in row]
        content = 0
        for x in integers:
            content = gcd(content, abs(x))
        content = max(content, 1)
        integers = [x // content for x in integers]
        ans.append(integers)
        scales.append(Fraction(denominator, content))
    return ans, scales


def matrix_prefix(rows, T):
    return fmpz_mat(rows[: comb(T + 1, 2)])


def saturated_kernel_lll(A):
    """Return a saturated Z-kernel basis and an LLL-reduced basis.

    If H=U*A^t is row HNF, the last rows of the unimodular U are a saturated
    basis of ker_Z(A).  This avoids the generally nonsaturated output of a
    rational-nullspace denominator clearing.
    """
    rank = A.rank()
    H, U = A.transpose().hnf(transform=True)
    assert all(H[i, j] == 0
               for i in range(rank, H.nrows()) for j in range(H.ncols()))
    basis = fmpz_mat([[U[i, j] for j in range(U.ncols())]
                      for i in range(rank, U.nrows())])
    assert basis.nrows() == A.ncols() - rank
    assert A * basis.transpose() == fmpz_mat(A.nrows(), basis.nrows())
    reduced = basis.lll()
    assert A * reduced.transpose() == fmpz_mat(A.nrows(), reduced.nrows())
    return basis, reduced


def row_linf(M, i):
    return max(abs(int(M[i, j])) for j in range(M.ncols()))


def row_gcd(M, i):
    value = 0
    for j in range(M.ncols()):
        value = gcd(value, abs(int(M[i, j])))
    return value


def exact_rank_two_linf(B):
    """Certify the shortest primitive L-infinity vector in a rank-two lattice."""
    assert B.nrows() == 2
    v = [int(B[0, j]) for j in range(B.ncols())]
    w = [int(B[1, j]) for j in range(B.ncols())]
    best_vector = min((v, w), key=lambda q: max(abs(x) for x in q))
    best = max(abs(x) for x in best_vector)

    # Any vector of norm <= best has bounded coefficients (x,y), obtained by
    # inverting any nonsingular two-coordinate projection.  Select the
    # projection giving the smallest certified enumeration box.
    best_box = None
    for i in range(len(v)):
        for j in range(i + 1, len(v)):
            determinant = v[i] * w[j] - v[j] * w[i]
            if determinant == 0:
                continue
            bx = best * (abs(w[i]) + abs(w[j])) // abs(determinant)
            by = best * (abs(v[i]) + abs(v[j])) // abs(determinant)
            size = (2 * bx + 1) * (2 * by + 1)
            if best_box is None or size < best_box[0]:
                best_box = (size, bx, by)
    assert best_box is not None
    size, bx, by = best_box
    assert size <= 2_000_000, ("rank-two enumeration unexpectedly large", size)
    for x in range(-bx, bx + 1):
        for y in range(-by, by + 1):
            if (x == 0 and y == 0) or gcd(abs(x), abs(y)) != 1:
                continue
            vector = [x * vi + y * wi for vi, wi in zip(v, w)]
            height = max(abs(q) for q in vector)
            if height < best:
                best = height
                best_vector = vector
    return best, best_vector, size


def gcd_entries(values):
    value = 0
    for x in values:
        value = gcd(value, abs(int(x)))
    return value


def next_determinantal_divisors(B):
    """Determinantal divisors for a full-column-rank matrix of rank <= 2."""
    delta1 = gcd_entries(B.entries())
    if B.ncols() == 1:
        return [delta1]
    assert B.ncols() == 2
    delta2 = 0
    for i in range(B.nrows()):
        for j in range(i + 1, B.nrows()):
            minor = int(B[i, 0]) * int(B[j, 1]) - int(B[j, 0]) * int(B[i, 1])
            delta2 = gcd(delta2, abs(minor))
    assert delta2
    assert delta2 % delta1 == 0
    return [delta1, delta2]


records = []
for D in range(1, 9):
    N = comb(D + 3, 3)
    T_cross = 1
    while comb(T_cross + 1, 2) < N:
        T_cross += 1
    # The logarithmic Hermite--Pade defect can persist to quadratic order;
    # a merely linear cutoff misses the first full-column-rank level.
    cutoff = (D + 1) ** 2 + 3
    source, labels, qrows = rational_jet_rows(D, cutoff)
    assert len(source) == N
    irows, row_scales = primitive_integer_rows(qrows)

    ranks = {}
    first_full = None
    for T in range(1, cutoff):
        A = matrix_prefix(irows, T)
        rank = A.rank()
        ranks[T] = rank
        assert rank <= min(N, comb(T + 1, 2))
        if rank == N:
            first_full = T
            break
    assert first_full is not None, (D, N, cutoff, ranks)
    tau = first_full - 1
    # Finite-data regression only; Note 1472 does not promote this pattern to
    # an all-D theorem.
    assert tau == ((D + 2) ** 2) // 4
    A = matrix_prefix(irows, tau)
    rank = ranks[tau]
    M = comb(tau + 1, 2)
    generic_rank = min(N, M)
    deficiency = generic_rank - rank
    forced_tau = T_cross - 1
    rank_cross = ranks[T_cross]
    deficit_cross = N - rank_cross

    basis, reduced = saturated_kernel_lll(A)
    nullity = N - rank
    assert reduced.nrows() == nullity
    reduced_heights = [row_linf(reduced, i) for i in range(nullity)]
    best_index = min(range(nullity), key=lambda i: reduced_heights[i])
    best_height = reduced_heights[best_index]
    witness = [int(reduced[best_index, j]) for j in range(N)]
    enum_size = 1
    if nullity == 2:
        best_height, witness, enum_size = exact_rank_two_linf(reduced)
    assert gcd(*[abs(x) for x in witness]) == 1
    hnf_height = max(row_linf(basis, i) for i in range(nullity))

    # At tau+1 the kernel is exactly zero, while at tau every reported LLL
    # witness has exact contact tau (otherwise it would survive one more row).
    assert ranks.get(first_full, matrix_prefix(irows, first_full).rank()) == N
    assert any(witness)
    assert A * fmpz_mat([[x] for x in witness]) == fmpz_mat(A.nrows(), 1)
    next_rows = matrix_prefix(irows, first_full)
    assert next_rows * fmpz_mat([[x] for x in witness]) != fmpz_mat(next_rows.nrows(), 1)

    # The first surviving homogeneous jet.  The log/exponential coordinate
    # change has identity linear part, so its degree-tau leading form is the
    # same in b,c and z1,z2.  Multiplication by u!(tau-u)! converts normalized
    # Taylor coefficients to raw mixed derivatives, which are integral here.
    next_qrows = qrows[M:M + tau + 1]
    raw_next = []
    for u, row in enumerate(next_qrows):
        v = tau - u
        raw_row = [x * factorial(u) * factorial(v) for x in row]
        assert all(x.denominator == 1 for x in raw_row)
        raw_next.append([x.numerator for x in raw_row])
    raw_next_matrix = fmpz_mat(raw_next)
    next_lattice = raw_next_matrix * basis.transpose()
    assert next_lattice.rank() == nullity
    deltas = next_determinantal_divisors(next_lattice)
    smith_invariants = [deltas[0]]
    if nullity == 2:
        smith_invariants.append(deltas[1] // deltas[0])

    witness_raw = raw_next_matrix * fmpz_mat([[x] for x in witness])
    raw_content = gcd_entries(witness_raw.entries())
    assert raw_content
    normalized_values = []
    for u in range(tau + 1):
        normalized_values.append(Fraction(int(witness_raw[u, 0]),
                                          factorial(u) * factorial(tau - u)))
    common_denominator = 1
    for x in normalized_values:
        common_denominator = lcm(common_denominator, x.denominator)
    normalized_integers = [x.numerator * (common_denominator // x.denominator)
                           for x in normalized_values]
    normalized_content = Fraction(gcd_entries(normalized_integers), common_denominator)
    escape_ratio = Fraction(raw_content, factorial(tau))
    top_escape_ratio = Fraction(deltas[-1], factorial(tau) ** nullity)

    records.append({
        "D": D,
        "N": N,
        "T_cross": T_cross,
        "forced_tau": forced_tau,
        "rank_cross": rank_cross,
        "deficit_cross": deficit_cross,
        "tau": tau,
        "rank": rank,
        "M": M,
        "nullity": nullity,
        "deficiency": deficiency,
        "extra": tau - forced_tau,
        "best_height": best_height,
        "best_log_height": log(max(best_height, 1)),
        "hnf_height": hnf_height,
        "hnf_log_height": log(max(hnf_height, 1)),
        "enum_size": enum_size,
        "deltas": deltas,
        "smith_invariants": smith_invariants,
        "raw_content": raw_content,
        "normalized_content": normalized_content,
        "escape_ratio": escape_ratio,
        "top_escape_ratio": top_escape_ratio,
    })


print("restricted logarithmic leaf-jet Smith/HNF audit: passed")
print(" D   N Tcross rankX defX forced tau   M rank null def extra  min_inf logmin logHNF enum")
for r in records:
    print("{D:2d} {N:3d} {T_cross:6d} {rank_cross:5d} {deficit_cross:4d} "
          "{forced_tau:6d} {tau:3d} {M:3d} "
          "{rank:4d} {nullity:4d} {deficiency:3d} {extra:5d} {best_height:8d} "
          "{best_log_height:6.2f} {hnf_log_height:6.2f} {enum_size:5d}".format(**r))
print("first surviving raw-jet lattice")
print(" D tau  determinantal_divisors  smith_invariants  short_raw_content  normalized_content  raw/T!  top_delta/(T!)^k")
for r in records:
    print("{D:2d} {tau:3d}  {deltas!s:24s} {smith_invariants!s:20s} "
          "{raw_content:17d} {normalized_content!s:18s} {escape_ratio!s:16s} "
          "{top_escape_ratio!s}".format(**r))

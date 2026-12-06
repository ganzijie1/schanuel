#!/usr/bin/env python3
"""Exact regression checks for the multivariate Fermat--Jordan theorem.

The general proofs are in Note 1499.  This script checks Ferrers Newton
interpolation, saturated total-contact lattices, joint Smith p-units,
exterior powers, and the separate ambient Koszul torsion phenomenon.
"""

from itertools import combinations, product
from math import comb, prod

from flint import fmpz_mat


def total_indices(d, T):
    return [a for a in product(range(T), repeat=d) if sum(a) < T]


def ferrers_box_leq(mu):
    return list(product(*(range(x + 1) for x in mu)))


def is_ferrers(points):
    points = set(points)
    return all(a in points for mu in points for a in ferrers_box_leq(mu))


def rank_mod_p(M, p):
    a = [[int(M[i, j]) % p for j in range(M.ncols())]
         for i in range(M.nrows())]
    rank = 0
    for col in range(M.ncols()):
        pivot = next((i for i in range(rank, M.nrows()) if a[i][col]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        inv = pow(a[rank][col], -1, p)
        a[rank] = [(x * inv) % p for x in a[rank]]
        for i in range(M.nrows()):
            if i != rank and a[i][col]:
                q = a[i][col]
                a[i] = [(x - q * y) % p
                        for x, y in zip(a[i], a[rank])]
        rank += 1
        if rank == M.nrows():
            break
    return rank


def saturated_kernel(A):
    rank = A.rank()
    _, U = A.transpose().hnf(transform=True)
    rows = fmpz_mat([[U[i, j] for j in range(U.ncols())]
                     for i in range(rank, U.nrows())])
    assert A * rows.transpose() == fmpz_mat(A.nrows(), rows.nrows())
    return rows.transpose()


def vertical_stack(mats):
    cols = mats[0].ncols()
    out = fmpz_mat(sum(M.nrows() for M in mats), cols)
    offset = 0
    for M in mats:
        for i in range(M.nrows()):
            for j in range(cols):
                out[offset + i, j] = M[i, j]
        offset += M.nrows()
    return out


def nonzero_smith(M):
    rank = M.rank()
    S = M.snf()
    return [abs(int(S[i, i])) for i in range(rank)]


def newton_matrix(Lambda):
    ordered = sorted(Lambda, key=lambda x: (sum(x), x))
    return fmpz_mat([[prod(comb(lam[i], a[i]) for i in range(len(a)))
                      for lam in ordered] for a in ordered])


def moment_matrix(Lambda, T):
    d = len(Lambda[0])
    return fmpz_mat([[prod(lam[i] ** beta[i] for i in range(d))
                      for lam in Lambda]
                     for beta in total_indices(d, T)])


def jordan_module(Lambda, m):
    d = len(m)
    amplitudes = list(product(*(range(x) for x in m)))
    basis = [(lam, a) for lam in Lambda for a in amplitudes]
    where = {b: i for i, b in enumerate(basis)}
    Ds, Ns = [], []
    for direction in range(d):
        D = fmpz_mat(len(basis), len(basis))
        N = fmpz_mat(len(basis), len(basis))
        for col, (lam, a) in enumerate(basis):
            D[col, col] = lam[direction]
            if a[direction]:
                lower = list(a)
                lower[direction] -= 1
                row = where[(lam, tuple(lower))]
                D[row, col] = 1
                N[row, col] = 1
        Ds.append(D)
        Ns.append(N)
    return basis, Ds, Ns


def raw_jet_row(basis, beta):
    values = []
    for lam, a in basis:
        value = 1
        for i in range(len(beta)):
            if a[i] > beta[i]:
                value = 0
                break
            value *= comb(beta[i], a[i]) * lam[i] ** (beta[i] - a[i])
        values.append(value)
    return values


def contact_matrix(basis, T):
    d = len(basis[0][0])
    return fmpz_mat([raw_jet_row(basis, beta)
                     for beta in total_indices(d, T)])


def compound_matrix(M, k):
    rows = list(combinations(range(M.nrows()), k))
    cols = list(combinations(range(M.ncols()), k))
    out = fmpz_mat(len(rows), len(cols))
    for i, rr in enumerate(rows):
        for j, cc in enumerate(cols):
            minor = fmpz_mat([[M[r, c] for c in cc] for r in rr])
            out[i, j] = minor.det()
    return out


def koszul_coboundary(operators, k):
    d = len(operators)
    n = operators[0].nrows()
    source_sets = list(combinations(range(d), k))
    target_sets = list(combinations(range(d), k + 1))
    target_pos = {I: j for j, I in enumerate(target_sets)}
    out = fmpz_mat(n * len(target_sets), n * len(source_sets))
    for source_block, I in enumerate(source_sets):
        Iset = set(I)
        for direction in range(d):
            if direction in Iset:
                continue
            J = tuple(sorted(I + (direction,)))
            sign = -1 if sum(x < direction for x in I) % 2 else 1
            target_block = target_pos[J]
            Q = operators[direction]
            for row in range(n):
                for col in range(n):
                    out[target_block * n + row,
                        source_block * n + col] += sign * Q[row, col]
    return out


def check_interpolation(Lambda, p):
    assert is_ferrers(Lambda)
    D = max(max(x) for x in Lambda)
    assert p > D
    r = max(sum(x) for x in Lambda)
    Newton = newton_matrix(Lambda)
    assert abs(int(Newton.det())) == 1
    assert rank_mod_p(moment_matrix(Lambda, r + 1), p) == len(Lambda)
    if r:
        assert rank_mod_p(moment_matrix(Lambda, r), p) < len(Lambda)
    return r + 1


def check_joint_case(Lambda, m, p):
    T = check_interpolation(Lambda, p)
    basis, Ds, Ns = jordan_module(Lambda, m)
    Qs = [D ** p - D for D in Ds]
    for Q, N in zip(Qs, Ns):
        assert all((int(Q[i, j] + N[i, j]) % p) == 0
                   for i in range(Q.nrows()) for j in range(Q.ncols()))
    K = saturated_kernel(contact_matrix(basis, T))
    joint = vertical_stack([Q * K for Q in Qs])
    assert rank_mod_p(joint, p) == K.ncols()
    invariants = nonzero_smith(joint)
    assert len(invariants) == K.ncols()
    assert all(x % p for x in invariants)
    return T, len(basis), K.ncols()


def main():
    ferrers_sets = [
        [(i, j) for i in range(3) for j in range(3 - i)],
        [(0, 0), (1, 0), (2, 0), (0, 1)],
        [(i, j) for i in range(3) for j in range(2)],
        [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1)],
    ]
    interpolation = []
    for Lambda in ferrers_sets:
        p = 5
        interpolation.append((len(Lambda), check_interpolation(Lambda, p)))

    joint_cases = [
        (ferrers_sets[0], (2, 2), 5),
        (ferrers_sets[1], (2, 3), 5),
        (ferrers_sets[3], (2, 2, 2), 5),
    ]
    joint = [check_joint_case(*case) for case in joint_cases]

    # A single Q_i can have kernel on K_T although the joint packet does not.
    Lambda = [(0, 0)]
    basis, Ds, Ns = jordan_module(Lambda, (2, 2))
    p = 5
    K = saturated_kernel(contact_matrix(basis, 1))
    Qs = [D ** p - D for D in Ds]
    F = vertical_stack([Q * K for Q in Qs])
    assert K.ncols() == 3
    assert rank_mod_p(Qs[0] * K, p) == 2
    assert rank_mod_p(Qs[1] * K, p) == 2
    assert rank_mod_p(F, p) == 3

    # Every exterior power of the injective joint map stays injective mod p.
    exterior_ranks = []
    for k in range(1, K.ncols() + 1):
        C = compound_matrix(F, k)
        expected = comb(K.ncols(), k)
        assert rank_mod_p(C, p) == expected
        assert all(x % p for x in nonzero_smith(C))
        exterior_ranks.append(expected)

    # Ambient higher Koszul maps can carry p-content.  On frequency (2,2),
    # the rational Q-complex is acyclic, whereas mod p it is the N-complex
    # with homology dimensions (1,2,1).  This content is outside K_1.
    Lambda = [(2, 2)]
    basis, Ds, Ns = jordan_module(Lambda, (2, 2))
    Qs = [D ** p - D for D in Ds]
    delta0 = koszul_coboundary(Qs, 0)
    delta1 = koszul_coboundary(Qs, 1)
    assert delta1 * delta0 == fmpz_mat(delta1.nrows(), delta0.ncols())
    assert (delta0.rank(), delta1.rank()) == (4, 4)
    assert (rank_mod_p(delta0, p), rank_mod_p(delta1, p)) == (3, 3)
    assert any(x % p == 0 for x in nonzero_smith(delta0))
    assert any(x % p == 0 for x in nonzero_smith(delta1))
    mod_homology = (
        4 - rank_mod_p(delta0, p),
        8 - rank_mod_p(delta0, p) - rank_mod_p(delta1, p),
        4 - rank_mod_p(delta1, p),
    )
    assert mod_homology == (1, 2, 1)
    K = saturated_kernel(contact_matrix(basis, 1))
    assert rank_mod_p(vertical_stack([Q * K for Q in Qs]), p) == K.ncols()

    # Exact general rank-drop formula on representative blocks through d=3:
    # an outlying frequency contributes binom(d-1,k) at differential k,
    # while a {0,1}^d frequency has no rational-to-mod-p rank drop.
    rank_drop_checks = 0
    for d in range(1, 4):
        m = (2,) * d
        for lam, expected_out in [((2,) + (0,) * (d - 1), True),
                                  ((1,) * d, False)]:
            _, Ds, _ = jordan_module([lam], m)
            Qs = [D ** p - D for D in Ds]
            for k in range(d):
                differential = koszul_coboundary(Qs, k)
                drop = differential.rank() - rank_mod_p(differential, p)
                expected = comb(d - 1, k) if expected_out else 0
                assert drop == expected
                rank_drop_checks += 1

    print("PASS: Ferrers interpolation thresholds", interpolation)
    print("PASS: joint contact cases (T, ambient rank, K rank)", joint)
    print("PASS: single kernels disappear jointly; exterior ranks", exterior_ranks)
    print("PASS: ambient Koszul has mod-p homology", mod_homology,
          "but its contact first map is p-injective")
    print("PASS:", rank_drop_checks,
          "ambient Koszul rank-drop formula checks through d=3")


if __name__ == "__main__":
    main()

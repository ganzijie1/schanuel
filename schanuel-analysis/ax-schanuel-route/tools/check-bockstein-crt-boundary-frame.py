#!/usr/bin/env python3
"""Test the k=1 Hermite-CRT boundary frame on saturated Bockstein rows.

For a fibre with (s+1) nodes of multiplicity m and an exposed K-tail of
length n<=m, the boundary coordinates are the top n derivatives at k=1.
All other jets form a confluent-Hermite information set for polynomials of
degree < lambda-n.  The quotient coordinate change is its Schur complement.
"""

from __future__ import annotations

from argparse import ArgumentParser
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations
from math import isqrt
from pathlib import Path

from flint import nmod_mat


HERE = Path(__file__).resolve().parent


def load(name: str, filename: str):
    spec = spec_from_file_location(name, HERE / filename)
    module = module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


analyzer = load("periodic_hermite_analyzer", "analyze-periodic-hermite-ferrers-minors.py")
bockstein = load("periodic_hermite_bockstein", "check-periodic-hermite-first-bockstein-rank.py")


def primes_between(low: int, high: int) -> list[int]:
    answer = []
    for p in range(low + 1, high):
        if p >= 2 and all(p % q for q in range(2, isqrt(p) + 1)):
            answer.append(p)
    return answer


def derivative_monomial(q: int, i: int, k: int, p: int) -> int:
    if i > q:
        return 0
    falling = 1
    for a in range(i):
        falling = falling * (q - a) % p
    exponent = q - i
    if k == 0 and exponent == 0:
        power = 1
    else:
        power = pow(k, exponent, p)
    return falling * power % p


def boundary_coordinates(D: int, s: int, n: int) -> list[tuple[int, int]]:
    """Top derivatives, filling nonzero nodes in the order 1,2,...,s."""
    m = D - s + 1
    assert s >= 1 and n <= s * m
    answer = []
    remaining = n
    for k in range(1, s + 1):
        take = min(m, remaining)
        answer.extend((k, i) for i in range(m - take, m))
        remaining -= take
        if not remaining:
            break
    assert len(answer) == n
    return answer


def boundary_schur(D: int, s: int, n: int, p: int) -> nmod_mat:
    m = D - s + 1
    lam = (s + 1) * m
    assert 0 < n <= s * m and s >= 1
    boundary = boundary_coordinates(D, s, n)
    complement = [
        (k, i)
        for k in range(s + 1)
        for i in range(m)
        if (k, i) not in boundary
    ]
    q0 = lam - n
    assert len(complement) == q0

    def block(rows, columns):
        return nmod_mat(
            [[derivative_monomial(q, i, k, p) for q in columns]
             for k, i in rows],
            p,
        )

    low = range(q0)
    high = range(q0, lam)
    v_cl = block(complement, low)
    v_ch = block(complement, high)
    v_bl = block(boundary, low)
    v_bh = block(boundary, high)
    assert v_cl.det() != 0
    schur = v_bh - v_bl * v_cl.inv() * v_ch
    assert schur.det() != 0
    return schur


def transform(D: int, h: int, p: int):
    high, saturated, forced = bockstein.saturated_matrix(D, h, p)
    sigma = analyzer.central_order(D)
    widths = analyzer.lengths(D)
    blocks = []
    labels = []
    offset = 0
    for v, s in enumerate(sigma):
        indices = [j for j, (_, vv) in enumerate(high) if vv == v]
        n = len(indices)
        if not n:
            continue
        assert indices == list(range(offset, offset + n))
        m = D - s + 1
        if s < 1 or n > s * m:
            return None, ("frame-not-defined", v, s, n, m)
        schur = boundary_schur(D, s, n, p)
        raw = nmod_mat(
            [[saturated[r, j] for j in indices]
             for r in range(saturated.nrows())],
            p,
        )
        blocks.append(raw * schur.transpose())
        labels.extend((v, k, i) for k, i in boundary_coordinates(D, s, n))
        offset += n
    rows = [
        [block[r, j] for block in blocks for j in range(block.ncols())]
        for r in range(saturated.nrows())
    ]
    return (nmod_mat(rows, p), labels, forced), None


def transform_central(D: int, h: int, p: int):
    high, saturated, forced = bockstein.saturated_matrix(D, h, p)
    s = analyzer.central_order(D)[0]
    indices = [j for j, (_, v) in enumerate(high) if v == 0]
    n = len(indices)
    schur = boundary_schur(D, s, n, p)
    raw = nmod_mat(
        [[saturated[r, j] for j in indices]
         for r in range(saturated.nrows())], p
    )
    matrix = raw * schur.transpose()
    labels = [(0, k, i) for k, i in boundary_coordinates(D, s, n)]
    return (matrix, labels, forced), None


def direct_central_bockstein(D: int, h: int, p: int):
    """Construct beta_r=r*C*N^(r-1) directly on the central fibre."""
    s = analyzer.central_order(D)[0]
    m = D - s + 1
    lam = (s + 1) * m
    n = h
    T = analyzer.tau(D) - h
    R = analyzer.target_rank(D, h)
    m_p = min(R, (T - 1) // p)
    jets = [(k, i) for k in range(s + 1) for i in range(m)]
    vandermonde = nmod_mat(
        [[derivative_monomial(q, i, k, p) for q in range(lam)]
         for k, i in jets], p
    )
    inverse = vandermonde.inv()
    schur = boundary_schur(D, s, n, p)
    rows = []
    for r in range(1, m_p + 1):
        data = []
        for k, i in jets:
            j = i - (r - 1)
            if j < 0:
                value = 0
            elif j == 0:
                value = ((pow(k, p) - k) // p) % p
            elif k == 0:
                value = 0
            else:
                value = ((-1) ** (j - 1) * pow(j, -1, p)
                         * pow(k, 1 - j, p)) % p
            data.append(r * value % p)
        coefficients = inverse * nmod_mat([[x] for x in data], p)
        high = nmod_mat([[coefficients[q, 0] for q in range(lam - n, lam)]], p)
        transformed = high * schur.transpose()
        rows.append([transformed[0, j] for j in range(n)])
    labels = [(0, k, i) for k, i in boundary_coordinates(D, s, n)]
    return nmod_mat(rows, p), labels


def canonical_pivots(matrix: nmod_mat) -> list[int]:
    pivots = []
    rank = 0
    for j in range(matrix.ncols()):
        candidate = nmod_mat(
            [[matrix[i, k] for k in pivots + [j]]
             for i in range(matrix.nrows())],
            matrix.modulus(),
        )
        following = candidate.rank()
        if following > rank:
            pivots.append(j)
            rank = following
        if rank == matrix.nrows():
            break
    return pivots


def audit(start_D: int, through_D: int, all_primes: bool, central_only: bool) -> None:
    for D in range(start_D, through_D + 1):
        h = bockstein.ceil_two_thirds(D) + 1
        T = analyzer.tau(D) - h
        primes = primes_between(D, T)
        if not all_primes:
            primes = primes[:1]
        records = []
        grouped = {}
        common_labels = None
        for p in primes:
            transformed, error = (transform_central(D, h, p) if central_only
                                  else transform(D, h, p))
            if error:
                records.append((p, error))
                continue
            matrix, labels, forced = transformed
            common_labels = labels
            m_p = sum(forced)
            block = nmod_mat(
                [[matrix[r, j] for j in range(matrix.ncols())]
                 for r in range(m_p)],
                p,
            )
            pivots = canonical_pivots(block)
            first_minor = nmod_mat(
                [[block[r, j] for j in range(m_p)] for r in range(m_p)], p
            ).det() if m_p else 1
            records.append((p, m_p, block.rank(), int(first_minor),
                            [labels[j] for j in pivots]))
            grouped.setdefault(m_p, []).append((p, block))
        common = []
        if common_labels is not None:
            central = [j for j, label in enumerate(common_labels) if label[0] == 0]
            for m_p, prime_blocks in sorted(grouped.items()):
                winner = None
                for chosen in combinations(central, m_p):
                    if all(nmod_mat(
                        [[block[r, j] for j in chosen] for r in range(m_p)], p
                    ).det() != 0 for p, block in prime_blocks):
                        winner = [common_labels[j] for j in chosen]
                        break
                common.append((m_p, winner))
        print((D, h, records, "common-central", common), flush=True)


def main() -> None:
    parser = ArgumentParser()
    parser.add_argument("--start-D", type=int, default=5)
    parser.add_argument("--through-D", type=int, default=30)
    parser.add_argument("--all-primes", action="store_true")
    parser.add_argument("--central-only", action="store_true")
    args = parser.parse_args()
    audit(args.start_D, args.through_D, args.all_primes, args.central_only)


if __name__ == "__main__":
    main()

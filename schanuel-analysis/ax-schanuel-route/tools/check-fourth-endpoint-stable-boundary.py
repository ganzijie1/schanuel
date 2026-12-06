#!/usr/bin/env python3
"""Boundary certificates for the fourth clean endpoint page (s=4).

The matrix is formed over Q and reduced modulo a good prime.  A modular
pivot minor is therefore a nonzero rational minor; the modular calculation
is used only for the lower bound.  The matching upper bound comes from the
exact Smith length/memory and the 50-dimensional Laurent module.

The default audit is the stable width B=29.  ``--transition`` extracts
explicit maximal minors at the five separated pre-stable widths B=19,...,27.
"""

from __future__ import annotations

from fractions import Fraction
from functools import lru_cache
from math import comb, factorial

from flint import nmod_mat


S, D, R, B, CUTOFF = 4, 9, 50, 29, 74
PRIME = 1_000_003
TYPES = tuple((a, r, v) for a in range(D + 1) for r in range(a + 1)
              for v in range((D - a - r) // 2 + 1))
assert len(TYPES) == 70


@lru_cache(None)
def stirling2(n: int, k: int) -> int:
    if k < 0 or k > n:
        return 0
    return sum((-1) ** (k-j) * comb(k, j) * j**n
               for j in range(k + 1)) // factorial(k)


@lru_cache(None)
def stirling1_signed(n: int, k: int) -> int:
    if k < 0 or k > n:
        return 0
    row = [0] * (n + 1)
    row[0] = 1
    for m in range(n):
        nxt = [0] * (n + 1)
        for j in range(m + 1):
            nxt[j] -= m * row[j]
            nxt[j + 1] += row[j]
        row = nxt
    return row[k]


@lru_cache(None)
def coefficient(kind, deficit: int, t_degree: int) -> Fraction:
    """[t^k w^d] g_(a,r,v) in the normalized endpoint model."""
    a, r, v = kind
    answer = Fraction(0)
    for alpha in range(r + 1):
        for ell in range(v, t_degree + 1):
            beta = t_degree - r - alpha - ell
            if beta < 0 or deficit != a + r + alpha + beta + 2 * ell:
                continue
            if a == 0 and beta:
                continue
            negative_binomial = (1 if beta == 0 else
                                 (-1)**beta * comb(a + beta - 1, beta))
            answer += Fraction(comb(r, alpha) * 2**(r-alpha)
                               * negative_binomial * factorial(v)
                               * stirling2(ell, v), factorial(ell))
    return answer


@lru_cache(None)
def newton_coefficient(kind, deficit: int, q: int) -> Fraction:
    """[T^q w^d] after t=log(1+T)."""
    return sum((coefficient(kind, deficit, k)
                * Fraction(factorial(k) * stirling1_signed(q, k),
                           factorial(q))
                for k in range(q + 1)), Fraction(0))


def modq(value: Fraction, prime: int = PRIME) -> int:
    return value.numerator % prime * pow(value.denominator, -1, prime) % prime


def row(degree: int, deficit: int, prime: int = PRIME, width: int = B):
    out = [0] * (len(TYPES) * width)
    for u in range(min(width - 1, degree) + 1):
        q = degree - u
        offset = u * len(TYPES)
        for j, kind in enumerate(TYPES):
            value = newton_coefficient(kind, deficit, q)
            if value:
                out[offset + j] = modq(value, prime)
    return out


def matrix_rank(rows, prime: int = PRIME) -> int:
    matrix = nmod_mat(len(rows), len(rows[0]), prime)
    for i, values in enumerate(rows):
        for j, value in enumerate(values):
            if value:
                matrix[i, j] = value
    return matrix.rank()


def stable_ranks(prime: int = PRIME):
    layers = [
        [row(q, d, prime) for q in range(B) for d in range(CUTOFF)],
        *[[row(q, d, prime) for d in range(2, CUTOFF)]
          for q in range(B, B + S)],
        [row(B + S, d, prime) for d in range(2, D + 1)],
    ]
    rows = []
    ranks = []
    for layer in layers:
        rows += layer
        ranks.append(matrix_rank(rows, prime))
    expected = [870, 918, 966, 1014, 1062, 1070]
    assert ranks == expected, (ranks, expected)
    # Gauge-dangerous rows vanish entrywise on the honest source truncation.
    assert all(not any(row(q, d, prime))
               for q in range(B, B + S) for d in (0, 1))
    return ranks


def pivot_columns(matrix):
    """Return the deterministic pivot columns of a matrix over F_p."""
    reduced, rank = matrix.rref()
    pivots = []
    for i in range(rank):
        pivot = next(j for j in range(reduced.ncols()) if reduced[i, j])
        pivots.append(pivot)
    return pivots


def transition_certificate(L: int, prime: int = PRIME):
    """Certify the separated pre-stable widths 9<=L<=13.

    The retained rows are the complete finite interface: all deficits below
    74 in the lower strip, deficits 2,...,73 in the four old boundary
    layers, and the eight current deficits 2,...,9.  The d>=74 recurrence
    from the exact memory-29 module sends every omitted row back by t^4.

    Besides ranks, return an explicit square maximal-minor certificate:
    deterministic independent old rows, followed by all eight new rows,
    and deterministic pivot columns.  Its nonzero determinant modulo p is
    a certificate that the corresponding cleared integer minor is nonzero.
    """
    assert 9 <= L <= 13
    width = 2 * L + 1
    old_labels = ([(q, d) for q in range(width)
                   for d in range(CUTOFF)]
                  + [(q, d) for q in range(width, width + S)
                     for d in range(2, CUTOFF)])
    new_labels = [(width + S, d) for d in range(2, D + 1)]
    old_rows = [row(q, d, prime, width) for q, d in old_labels]
    new_rows = [row(q, d, prime, width) for q, d in new_labels]
    old = nmod_mat(old_rows, prime)
    independent_old_indices = pivot_columns(old.transpose())
    independent_rows = [old_rows[i] for i in independent_old_indices]
    certificate = nmod_mat(independent_rows + new_rows, prime)
    old_rank = len(independent_old_indices)
    new_rank = certificate.rank()
    assert new_rank == old_rank + 2 * S
    columns = pivot_columns(certificate)
    assert len(columns) == new_rank
    minor = nmod_mat([[certificate[i, j] for j in columns]
                      for i in range(new_rank)], prime)
    determinant = int(minor.det())
    assert determinant != 0
    return {
        "L": L,
        "B": width,
        "prime": prime,
        "source_columns": len(TYPES) * width,
        "old_interface_rows": len(old_labels),
        "old_rank": old_rank,
        "new_rows": len(new_rows),
        "new_rank": new_rank,
        "rank_jump": new_rank - old_rank,
        "minor_order": new_rank,
        "minor_determinant_mod_p": determinant,
        "minor_column_count": len(columns),
        "minor_column_first_last": (columns[0], columns[-1]),
        "independent_old_row_count": len(independent_old_indices),
    }


def theoretical_upper_bounds():
    # exact Smith length 580 at width B=29
    lower = B * R - 580
    return [lower + j * (R - 2) for j in range(S + 1)] + [
        lower + S * (R - 2) + 2 * S]


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--transition", nargs="*", type=int)
    args = parser.parse_args()
    if args.transition is not None:
        degrees = args.transition or list(range(9, 14))
        for degree in degrees:
            print(transition_certificate(degree), flush=True)
        print("PASS: every separated fourth-page transition gains eight "
              "positive ranks; reflection supplies eight negative ranks")
    else:
        upper = theoretical_upper_bounds()
        ranks = stable_ranks()
        assert ranks == upper
        print({"page": S, "types": len(TYPES), "laurent_rank": R,
               "B": B, "retained_deficits": (0, CUTOFF - 1),
               "ranks_mod_1000003": ranks,
               "exact_structural_upper_bounds": upper})
        print("PASS: the fourth stable positive boundary gains eight ranks")

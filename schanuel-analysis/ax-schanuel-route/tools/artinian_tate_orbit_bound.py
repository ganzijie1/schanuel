"""Exact high-codimension orbit threshold from arXiv:2611.01273.

For an r-dimensional space of degree-d forms in P^m, Lin's theorem gives
the maximal length of a zero-dimensional common zero scheme in the stated
high-r range.  One more distinct Tate point forces positive dimension.
"""

from itertools import product
from math import comb
import argparse


def compositions(total, parts):
    if parts == 1:
        yield (total,)
        return
    for first in range(total + 1):
        for tail in compositions(total - first, parts - 1):
            yield (first,) + tail


def omega_prime(d, m):
    values = []
    for alpha in compositions(d, m + 1):
        # Remove the m-1 pure powers in the middle coordinates.
        if d in alpha[1:m]:
            continue
        values.append(alpha)
    values.sort(reverse=True)  # descending lexicographic order
    assert len(values) == comb(m + d, d) - (m - 1)
    return values


def h_prime(index, d, m):
    """H'_index(d,m), with index starting at one."""
    values = omega_prime(d, m)
    if not 1 <= index <= len(values):
        raise ValueError("H' index outside Omega'(d,m)")
    alpha = values[index - 1]
    return sum(alpha[i] * d ** (m - 1 - i) for i in range(m))


def lin_zero_dimensional_bound(m, d, r):
    ambient = comb(m + d, d)
    if not (m <= r <= ambient):
        raise ValueError("need m <= r <= binom(m+d,d)")
    if not r > ambient - comb(d + 2, 2):
        raise ValueError("outside the range proved in Theorem 1.5")
    return h_prime(r - (m - 1), d, m)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("m", type=int)
    parser.add_argument("d", type=int)
    parser.add_argument("r", type=int)
    args = parser.parse_args()
    bound = lin_zero_dimensional_bound(args.m, args.d, args.r)
    print(f"max_zero_dimensional_length={bound}")
    print(f"distinct_tate_points_sufficient={bound + 1}")


if __name__ == "__main__":
    main()

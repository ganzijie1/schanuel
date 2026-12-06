#!/usr/bin/env python3
"""Exact content audit for the lowest-q coefficient in Note 485.

The calculation is entirely integral.  It factors the rational frequency-row
factor, verifies the terminal cosine Gram determinant, and computes the norm
of all source-column blocks.  No numerical approximation to a root of unity
or cosine is used.
"""

from collections import Counter
from math import isqrt


SPECIAL = (41, 59, 163)


def primes_up_to(limit):
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[:2] = b"\x00\x00"
    for p in range(2, isqrt(limit) + 1):
        if sieve[p]:
            sieve[p * p : limit + 1 : p] = b"\x00" * (
                (limit - p * p) // p + 1
            )
    return [p for p in range(2, limit + 1) if sieve[p]]


FACTOR_PRIMES = primes_up_to(isqrt(48**6 - 1) + 1)


def add_factorization(out, value, multiplicity=1):
    x = value
    for p in FACTOR_PRIMES:
        if p * p > x:
            break
        while x % p == 0:
            out[p] += multiplicity
            x //= p
    if x > 1:
        out[x] += multiplicity


def row_factorization(q_level, weight):
    """Factor prod m^(K-1) prod_(a<b)(b^6-a^6), n=Q^2-1."""
    n = q_level * q_level - 1
    out = Counter()
    for m in range(1, n + 1):
        add_factorization(out, m, weight - 1)
    sixth = [m**6 for m in range(n + 1)]
    for b in range(2, n + 1):
        for a in range(1, b):
            add_factorization(out, sixth[b] - sixth[a])
    return out


def bareiss_det(matrix):
    a = [row[:] for row in matrix]
    n = len(a)
    sign = 1
    previous = 1
    for k in range(n - 1):
        if a[k][k] == 0:
            pivot = next(i for i in range(k + 1, n) if a[i][k])
            a[k], a[pivot] = a[pivot], a[k]
            sign = -sign
        pivot = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                a[i][j] = (a[i][j] * pivot - a[i][k] * a[k][j]) // previous
        previous = pivot
    return sign * a[-1][-1]


def cosine_sum(q_level, r):
    """Sum_{k=1}^{Q-1} cos(pi*r*k/Q), known here to be integral."""
    r %= 2 * q_level
    if r == 0:
        return q_level - 1
    if r % 2 == 0:
        return -1
    return 0


def terminal_cosine_data(q_level):
    size = q_level - 1
    gram = [
        [
            2
            * (
                cosine_sum(q_level, m - ell)
                + cosine_sum(q_level, m + ell)
            )
            for ell in range(1, q_level)
        ]
        for m in range(1, q_level)
    ]
    gram_det = bareiss_det(gram)
    expected_square = 4 * (2 * q_level) ** (q_level - 3)
    assert gram_det == expected_square
    terminal_abs = 2 * (2 * q_level) ** ((q_level - 3) // 2)
    assert terminal_abs * terminal_abs == gram_det
    return terminal_abs, gram_det


def column_norm_factorization(q_level):
    """Absolute norm of all DFT blocks times the terminal cosine block."""
    degree = q_level - 1
    # (Q-1)/2 DFT blocks; each has norm (2Q)^(Q(Q-1)).
    dft_base_exponent = q_level * (q_level - 1) ** 2 // 2
    # |det C_Q| = 2(2Q)^((Q-3)/2), then take degree Q-1 norm.
    terminal_base_exponent = (q_level - 3) * (q_level - 1) // 2
    out = Counter({2: degree})
    add_factorization(
        out,
        2 * q_level,
        dft_base_exponent + terminal_base_exponent,
    )
    return out


def factorial_factorization(n):
    out = Counter()
    for m in range(1, n + 1):
        add_factorization(out, m)
    return out


def valuation(value, prime):
    out = 0
    while value % prime == 0:
        value //= prime
        out += 1
    return out


def q5_phase_admissible(frequencies):
    """Combinatorial nonvanishing criterion for the three Q=5 blocks."""
    frequencies = sorted(frequencies)
    assert len(frequencies) == 24
    # The first four frequencies feed C_5.  We only use (1,2,3,4), whose
    # determinant has absolute value 20.  Each later block must be a complete
    # residue system modulo 10 for its DFT determinant to be nonzero.
    return (
        frequencies[:4] == [1, 2, 3, 4]
        and len({m % 10 for m in frequencies[4:14]}) == 10
        and len({m % 10 for m in frequencies[14:24]}) == 10
    )


def q5_leading_exponent_times_ten(frequencies):
    """Rearrangement exponent, multiplied by 10 to remain integral."""
    frequencies = sorted(frequencies)
    return (
        5 * sum(frequencies[:4])
        + 3 * sum(frequencies[4:14])
        + sum(frequencies[14:24])
    )


def format_factors(factors, cutoff=None):
    entries = []
    for p in sorted(factors):
        if cutoff is None or p <= cutoff:
            entries.append(f"{p}^{factors[p]}")
    return " * ".join(entries) or "1"


def main():
    for q_level in (5, 7, 11):
        terminal_abs, gram_det = terminal_cosine_data(q_level)
        columns = column_norm_factorization(q_level)
        print(
            f"Q={q_level}: |det C_Q|={terminal_abs}; "
            f"det(C_Q C_Q^T)={gram_det}; column norm={format_factors(columns)}"
        )

    cases = {}
    for q_level, weight in ((5, 6), (5, 48), (7, 6)):
        row = row_factorization(q_level, weight)
        cases[q_level, weight] = row
        degree = q_level - 1
        norm = Counter({p: degree * e for p, e in row.items()})
        norm.update(column_norm_factorization(q_level))
        print(f"\nQ={q_level}, K={weight}: {len(row)} row-factor primes")
        print(f"  row factors p<=200: {format_factors(row, 200)}")
        print(
            "  special row valuations: "
            + ", ".join(f"v_{p}={row[p]}" for p in SPECIAL)
        )
        print(
            "  special raw-norm valuations: "
            + ", ".join(f"v_{p}={norm[p]}" for p in SPECIAL)
        )
        print(f"  COMPLETE ROW FACTORIZATION: {format_factors(row)}")

    # Changing K from 6 to 48 only multiplies by (n!)^42.
    delta = cases[5, 48] - cases[5, 6]
    expected = Counter(
        {p: 42 * e for p, e in factorial_factorization(24).items()}
    )
    assert delta == expected

    assert len(cases[5, 6]) == 87
    assert len(cases[7, 6]) == 275
    assert tuple(cases[5, 6][p] for p in SPECIAL) == (4, 0, 6)
    assert tuple(cases[5, 48][p] for p in SPECIAL) == (4, 0, 6)
    assert tuple(cases[7, 6][p] for p in SPECIAL) == (39, 19, 28)

    # At p=41 there are only 20 nonzero sixth powers, so four collisions among
    # 24 rows are forced.  M_0 attains this lower bound.  Its four first-order
    # Bockstein quotients are units with product 16 mod 41, while all phase
    # blocks are units.  This is a summand-level calculation only: it does not
    # define division by 41^4 on the global integral coefficient lattice.
    collisions_41 = []
    for a in range(1, 25):
        for b in range(a + 1, 25):
            difference = b**6 - a**6
            if difference % 41 == 0:
                collisions_41.append(
                    (a, b, valuation(difference, 41), (difference // 41) % 41)
                )
    assert collisions_41 == [
        (17, 24, 1, 2),
        (18, 23, 1, 35),
        (19, 22, 1, 2),
        (20, 21, 1, 13),
    ]
    bockstein_product = 1
    for _, _, _, quotient in collisions_41:
        bockstein_product = bockstein_product * quotient % 41
    assert bockstein_product == 16
    assert q5_phase_admissible(list(range(1, 25)))

    # At p=163 the sixth-power image has 27 elements, so even the raw global
    # summands can be units.  This explicit higher frequency set has a unit
    # row alternant and unit phase blocks, but equal-exponent summands must be
    # collected before making a statement about the actual q-series content.
    frequencies_163 = [
        1, 2, 3, 4,
        36, 42, 43, 50, 51, 54, 55, 57, 68, 79,
        96, 98, 99, 102, 107, 110, 111, 124, 125, 153,
    ]
    assert len({pow(m, 6, 163) for m in frequencies_163}) == 24
    assert q5_phase_admissible(frequencies_163)

    # An explicit second unit summand at the same q-exponent proves that the
    # first witness is not an actual coefficient by itself.  Cancellation
    # modulo 163 remains possible until the complete exponent fiber is summed.
    frequencies_163_same_exponent = [
        1, 2, 3, 4,
        22, 36, 43, 50, 51, 54, 55, 57, 68, 79,
        98, 99, 102, 107, 110, 111, 124, 125, 153, 156,
    ]
    assert len({pow(m, 6, 163) for m in frequencies_163_same_exponent}) == 24
    assert q5_phase_admissible(frequencies_163_same_exponent)
    assert q5_leading_exponent_times_ten(frequencies_163) == 2780
    assert q5_leading_exponent_times_ten(frequencies_163_same_exponent) == 2780
    print(
        "p=41 Bockstein collision quotients: "
        f"{collisions_41}; product={bockstein_product} mod 41"
    )
    print(f"p=163 phase-admissible unit summand A: {frequencies_163}")
    print(
        "p=163 same-exponent unit summand B: "
        f"{frequencies_163_same_exponent}; 10*exponent=2780"
    )
    print("WARNING: summand units do not prove an actual q-coefficient is a unit.")
    print("\nAll exact-content checks passed.")


if __name__ == "__main__":
    main()

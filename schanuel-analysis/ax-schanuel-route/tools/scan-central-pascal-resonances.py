#!/usr/bin/env python3
"""Finite mod-p scan of central Pascal-prefix resonances.

This implements Note 1530's principal-part--Toeplitz--Pascal formula
directly modulo p^2.  The p-forced row content is divided before reduction
modulo p; the other forced primes are removed by row-unit scalings.  Hence
the resulting matrix is the complete primitive central block up to one
common nonzero scalar modulo p.

The scan is finite evidence only.  It does not promote any bound observed
through ``--through-D`` to an all-degree theorem.
"""

from __future__ import annotations

from argparse import ArgumentParser
from importlib.util import module_from_spec, spec_from_file_location
from math import comb, factorial, isqrt
from pathlib import Path

from flint import nmod_mat


def tau(D: int) -> int:
    return ((D + 2) ** 2) // 4


def ceil_two_thirds(D: int) -> int:
    h = 0
    while h**3 < D**2:
        h += 1
    return h


def target_rank(D: int, h: int) -> int:
    return (tau(D) - h - 1) // (D + 1)


def primes_below(high: int) -> list[int]:
    if high <= 2:
        return []
    sieve = bytearray(b"\x01") * high
    sieve[:2] = b"\x00\x00"
    for q in range(2, isqrt(high - 1) + 1):
        if sieve[q]:
            sieve[q * q:high:q] = b"\x00" * (((high - 1 - q * q) // q) + 1)
    return [q for q in range(2, high) if sieve[q]]


def convolution(left: list[int], right: list[int], length: int, modulus: int) -> list[int]:
    out = [0] * length
    for i, x in enumerate(left):
        if not x:
            continue
        for j, y in enumerate(right[:length - i]):
            out[i + j] = (out[i + j] + x * y) % modulus
    return out


def central_order(D: int) -> list[int]:
    if D % 2 == 0:
        d = D // 2
        answer = [d]
        for j in range(1, d + 1):
            answer += [d - j, d + j]
        return answer
    d = (D - 1) // 2
    answer = []
    for j in range(d + 1):
        answer += [d - j, d + 1 + j]
    return answer


def local_top_data(D: int, s: int, a: int, R: int, p: int,
                   q_length: int | None = None) -> tuple[list[list[int]], list[int]]:
    """Highest a coefficients of all H_(s,r), and of Q_s, modulo p^2."""
    modulus = p * p
    m = D - s + 1

    # qtop[u] is [K^(n-u)] prod_(k=0)^s (K-k)^m.
    q_length = a if q_length is None else q_length
    qtop = [1] + [0] * (q_length - 1)
    for k in range(s + 1):
        factor = [comb(m, d) * pow(-k, d, modulus) % modulus
                  for d in range(min(m, q_length - 1) + 1)]
        qtop = convolution(qtop, factor, q_length, modulus)

    # rho[k][a] = [z^a] prod_(u != k) (k-u+z)^(-m).
    # Use the logarithmic-derivative recurrence, reducing the old
    # O(s*m^2) convolution at each node to O(s*m+m^2).
    rho: list[list[int]] = []
    for k in range(s + 1):
        deltas = [(k - u) % modulus for u in range(s + 1) if u != k]
        series = [1]
        for delta in deltas:
            series[0] = series[0] * pow(delta, -m, modulus) % modulus
        logarithmic = []
        for degree in range(m - 1):
            power_sum = sum(pow(delta, -degree - 1, modulus)
                            for delta in deltas) % modulus
            logarithmic.append(-m * ((-1) ** degree) * power_sum % modulus)
        for degree in range(m - 1):
            following = sum(logarithmic[j] * series[degree - j]
                            for j in range(degree + 1))
            series.append(following * pow(degree + 1, -1, modulus) % modulus)
        rho.append(series)

    rows: list[list[int]] = []
    for r in range(1, R + 1):
        length = m - r
        inv_fact = pow(factorial(r), -1, modulus)
        mu = [0] * (a + 1)
        for L in range(1, a + 1):
            value = 0
            for k in range(s + 1):
                for ell in range(1, min(L, length) + 1):
                    value += (rho[k][length - ell]
                              * comb(L - 1, ell - 1)
                              * pow(k, L - ell, modulus))
            mu[L] = value * inv_fact % modulus
        top = [sum(qtop[u] * mu[j - u] for u in range(j)) % modulus
               for j in range(1, a + 1)]
        rows.append(top)
    return rows, qtop


def reduce_high(coefficients: dict[int, int], n: int, T: int,
                qtop: list[int], modulus: int) -> dict[int, int]:
    """Monic reduction modulo degree-n Q, retaining only degrees >= T."""
    out = dict(coefficients)
    for degree in range(max(out, default=T - 1), n - 1, -1):
        lead = out.get(degree, 0) % modulus
        if not lead:
            continue
        for offset in range(min(len(qtop), degree - T + 1)):
            target = degree - offset
            out[target] = (out.get(target, 0) - lead * qtop[offset]) % modulus
    return {degree: value for degree, value in out.items()
            if T <= degree < n and value % modulus}


def central_top_rows(D: int, h: int, p: int) -> list[list[int]]:
    """Global Newton central-v=0 tail, modulo p^2.

    This is the correction missing from a purely local use of Note 1530:
    every active nearby Hermite fibre contributes through C_j(0).
    """
    modulus = p * p
    T = tau(D) - h
    R = target_rank(D, h)
    sigma = central_order(D)
    corrections: list[list[dict[int, int]]] = []
    newton_values: list[list[int]] = []
    output = [[0] * h for _ in range(R)]  # ascending degrees T,...,T+h-1
    constant = 1
    for j, s in enumerate(sigma):
        n = (s + 1) * (D - s + 1)
        if n <= T:
            break
        a = n - T
        local_rows, qtop = local_top_data(D, s, a, R, p, h)
        denominator = 1
        values = []
        for u in range(j):
            denominator = denominator * (s - sigma[u]) % modulus
            value = 1
            for x in sigma[:u]:
                value = value * (s - x) % modulus
            values.append(value)
        inv_denominator = pow(denominator, -1, modulus)
        current_rows = []
        for r in range(R):
            previous: dict[int, int] = {}
            for u in range(j):
                reduced = reduce_high(corrections[u][r], n, T, qtop, modulus)
                scalar = values[u]
                for degree, coefficient in reduced.items():
                    previous[degree] = (previous.get(degree, 0)
                                        + scalar * coefficient) % modulus
            H = {n - ell: local_rows[r][ell - 1]
                 for ell in range(1, a + 1)}
            correction = {degree: (H.get(degree, 0) - previous.get(degree, 0))
                          * inv_denominator % modulus
                          for degree in range(T, n)}
            current_rows.append(correction)
            for degree, coefficient in correction.items():
                output[r][degree - T] = (output[r][degree - T]
                                         + constant * coefficient) % modulus
        corrections.append(current_rows)
        newton_values.append(values)
        constant = constant * (-s) % modulus
    # Return b_1,...,b_h, i.e. descending degree, for compatibility below.
    return [list(reversed(row)) for row in output]


def pascal_cardinal(q0: int, a: int, ell: int, modulus: int) -> list[int]:
    out = [0] * a
    for u in range(a - ell):
        negbin = 1 if u == 0 else comb(q0 + u - 1, u)
        degree = ell + u
        scalar = (-1) ** u * negbin
        for j in range(degree + 1):
            out[j] = (out[j] + scalar * (-1) ** (degree - j)
                      * comb(degree, j)) % modulus
    return out


def primitive_pascal_block(D: int, p: int) -> tuple[nmod_mat, int, int, list[int]]:
    h = ceil_two_thirds(D) + 1
    T = tau(D) - h
    R = target_rank(D, h)
    p2 = p * p
    rows = central_top_rows(D, h, p)
    forced_primes = [q for q in primes_below(T) if q > D]
    out: list[list[int]] = []
    forced: list[int] = []
    for r, top in enumerate(rows, 1):
        content = [q for q in forced_primes if q * r < T]
        forced.append(len(content))
        transformed = []
        for ell in range(h):
            phi = pascal_cardinal(T, h, ell, p2)
            value = sum(top[h - j - 1] * phi[j] for j in range(h)) % p2
            if p in content:
                assert value % p == 0, (D, p, r, ell, value)
                value //= p
            transformed.append(value % p)
        # Remove every other forced prime.  The omitted global denominator
        # is a common F_p unit, so it cannot alter ranks or left kernels.
        other = 1
        for q in content:
            if q != p:
                other = other * (q % p) % p
        scale = pow(other, -1, p)
        out.append([value * scale % p for value in transformed])
    return nmod_mat(out, p), h, T, forced


def prefix(matrix: nmod_mat, width: int) -> nmod_mat:
    return nmod_mat([[int(matrix[i, j]) for j in range(width)]
                     for i in range(matrix.nrows())], matrix.modulus())


def left_kernel_vectors(matrix: nmod_mat) -> list[list[int]]:
    kernel, nullity = matrix.transpose().nullspace()
    return [[int(kernel[i, j]) for i in range(matrix.nrows())]
            for j in range(nullity)]


def root_multiplicity(coefficients: list[int], root: int, p: int) -> int:
    coeffs = [c % p for c in coefficients]
    multiplicity = 0
    while len(coeffs) > 1:
        # Synthetic division in ascending coefficient order.
        quotient = [0] * (len(coeffs) - 1)
        quotient[-1] = coeffs[-1]
        for i in range(len(coeffs) - 2, 0, -1):
            quotient[i - 1] = (coeffs[i] + root * quotient[i]) % p
        remainder = (coeffs[0] + root * quotient[0]) % p
        if remainder:
            break
        multiplicity += 1
        coeffs = quotient
    return multiplicity


def normalized(vector: list[int], p: int) -> list[int]:
    for value in reversed(vector):
        if value % p:
            scale = pow(value, -1, p)
            return [x * scale % p for x in vector]
    return vector


def linear_factors(vector: list[int], p: int) -> list[tuple[int, int]]:
    """All F_p-linear factors, reported by their roots and multiplicities."""
    return [(root, multiplicity)
            for root in range(p)
            if (multiplicity := root_multiplicity(vector, root, p))]


def audit_case(D: int, p: int) -> dict:
    matrix, h, T, _ = primitive_pascal_block(D, p)
    R = matrix.nrows()
    ranks = [prefix(matrix, w).rank() for w in range(R, h + 1)]
    first_full = next((R + i for i, rank in enumerate(ranks) if rank == R), None)
    assert first_full is not None, (D, p, R, h, ranks)
    excess = first_full - R
    # Record the last nonzero left kernel: these are precisely the
    # resonances killed by the successful next column.
    before = prefix(matrix, first_full - 1) if first_full else prefix(matrix, 0)
    vectors = [normalized(v, p) for v in left_kernel_vectors(before)]
    root = (T + 1) % p
    return {
        "D": D, "p": p, "h": h, "T": T, "R": R,
        "width": first_full, "excess": excess, "ranks": ranks,
        "kernels": vectors,
        "root_multiplicities": [root_multiplicity(v, root, p) for v in vectors],
        "linear_factors": [linear_factors(v, p) for v in vectors],
    }


def audit_global_newton_formula() -> None:
    """Independent comparison with the original full polynomial builder."""
    path = Path(__file__).with_name("analyze-periodic-hermite-ferrers-minors.py")
    spec = spec_from_file_location("full_periodic_hermite_for_crosscheck", path)
    analyzer = module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(analyzer)
    for D, p in ((5, 7), (10, 11)):
        h = ceil_two_thirds(D) + 1
        labels, full = analyzer.top_matrix(D, h, p * p)
        central = [j for j, (_, v) in enumerate(labels) if v == 0]
        fast = central_top_rows(D, h, p)
        for r, row in enumerate(fast):
            expected = [int(full[r, j]) for j in central]
            assert expected == list(reversed(row)), (D, p, r)


def main() -> None:
    parser = ArgumentParser()
    parser.add_argument("--from-D", type=int, default=5)
    parser.add_argument("--through-D", type=int, default=40)
    parser.add_argument("--show-all", action="store_true")
    args = parser.parse_args()
    audit_global_newton_formula()
    records = []
    for D in range(args.from_D, args.through_D + 1):
        h = ceil_two_thirds(D) + 1
        T = tau(D) - h
        for p in primes_below(T):
            if p <= D:
                continue
            record = audit_case(D, p)
            records.append(record)
            if args.show_all or record["excess"] > 0:
                print(record)
    maximum = max(record["excess"] for record in records)
    exceptional = [r for r in records if r["excess"] > 0]
    print({"finite_range": (args.from_D, args.through_D),
           "prime_cases": len(records), "max_excess": maximum,
           "exceptional_cases": len(exceptional)})
    # Regression for the exact resonance already independently certified.
    if args.from_D <= 21 <= args.through_D:
        d21 = next(r for r in records if (r["D"], r["p"]) == (21, 23))
        assert d21["excess"] == 2
        assert d21["kernels"] == [[14, 10, 13, 1, 0]]
        assert d21["root_multiplicities"] == [1]
    if args.from_D <= 12 <= args.through_D:
        d12 = next(r for r in records if (r["D"], r["p"]) == (12, 29))
        assert d12["excess"] == 1
        assert d12["root_multiplicities"] == [2]
    if args.from_D <= 40 <= args.through_D:
        d40 = next(r for r in records if (r["D"], r["p"]) == (40, 73))
        assert d40["excess"] == 2
        assert d40["ranks"] == [9, 9, 10, 10]
        assert d40["root_multiplicities"] == [0]
    print("PASS (finite only): central primitive Pascal resonance scan")


if __name__ == "__main__":
    main()

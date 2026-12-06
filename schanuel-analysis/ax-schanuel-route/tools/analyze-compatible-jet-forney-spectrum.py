#!/usr/bin/env python3
"""Compute total-degree Forney spectra of universal compatible jet rows.

The rows are constructed by Note 1509's central Newton recursion.  For a
row space W, the number of Forney indices strictly greater than t equals
the rank of the projection of W to Ferrers monomials of weight q+v>t.
"""

from __future__ import annotations

from argparse import ArgumentParser
from fractions import Fraction

from flint import fmpq, fmpq_mat, fmpq_poly, nmod_mat, nmod_poly

from importlib.machinery import SourceFileLoader
from pathlib import Path


_HERE = Path(__file__).resolve().parent
_BASE = SourceFileLoader(
    "periodic_hermite_ferrers",
    str(_HERE / "analyze-periodic-hermite-ferrers-minors.py"),
).load_module()


def compatible_rows(D: int, modulus: int | None, max_r: int | None = None):
    """Return labels and coefficients for U_0,...,U_max_r (default U_D)."""
    if modulus is None:
        Poly = fmpq_poly
        x = Poly([0, 1])
        zero, one = Poly([]), Poly([1])

        def scalar(value: Fraction):
            return fmpq(value.numerator, value.denominator)

    else:
        Poly = lambda values: nmod_poly(values, modulus)
        x = Poly([0, 1])
        zero, one = Poly([]), Poly([1])

        def scalar(value: Fraction):
            return (
                (value.numerator % modulus)
                * pow(value.denominator, -1, modulus)
                % modulus
            )

    sigma = _BASE.central_order(D)
    row_lengths = _BASE.lengths(D)
    labels = [
        (q, v)
        for v, width in enumerate(row_lengths)
        for q in range(width)
    ]
    label_index = {label: j for j, label in enumerate(labels)}

    # Monomial coefficients of C_j(S)=prod_(u<j)(S-sigma_u).
    newton_coefficients = []
    current = [scalar(Fraction(1))]
    for j in range(D + 1):
        newton_coefficients.append(current)
        following = [scalar(Fraction(0))] * (len(current) + 1)
        for v, value in enumerate(current):
            following[v] += -sigma[j] * value
            following[v + 1] += value
        current = following

    local_cache = {}
    rows = []
    if max_r is None:
        max_r = D
    assert 0 <= max_r <= D
    for r in range(max_r + 1):
        coefficients = []
        for j, s in enumerate(sigma):
            Q = _BASE.poly_product(D, s, x, one)
            previous_value = zero
            for u, coefficient in enumerate(coefficients):
                value = 1
                for ell in range(u):
                    value *= s - sigma[ell]
                previous_value = (previous_value + coefficient * value) % Q
            denominator = 1
            for u in range(j):
                denominator *= s - sigma[u]
            key = (s, r)
            if key not in local_cache:
                local_cache[key] = _BASE.periodic_hermite(
                    D, s, r, x, zero, one, scalar, modulus
                )
            correction = (local_cache[key] - previous_value) % Q
            if modulus is None:
                correction *= fmpq(1, denominator)
            else:
                correction *= pow(denominator % modulus, -1, modulus)
            coefficients.append(correction % Q)

        row = [scalar(Fraction(0)) for _ in labels]
        for j, coefficient in enumerate(coefficients):
            polynomial = list(coefficient)
            for v, s_coefficient in enumerate(newton_coefficients[j]):
                if not s_coefficient:
                    continue
                for q, k_coefficient in enumerate(polynomial):
                    if q < row_lengths[v]:
                        row[label_index[q, v]] += s_coefficient * k_coefficient
        rows.append(row)

    if modulus is None:
        return labels, fmpq_mat(rows)
    return labels, nmod_mat(rows, modulus)


def select_rows(matrix, first: int, last: int):
    entries = [
        [matrix[i, j] for j in range(matrix.ncols())]
        for i in range(first, last)
    ]
    if isinstance(matrix, nmod_mat):
        return nmod_mat(entries, matrix.modulus())
    return fmpq_mat(entries)


def select_columns(matrix, selected: list[int]):
    entries = [
        [matrix[i, j] for j in selected]
        for i in range(matrix.nrows())
    ]
    if isinstance(matrix, nmod_mat):
        return nmod_mat(entries, matrix.modulus())
    return fmpq_mat(entries)


def forney_spectrum(labels, matrix) -> tuple[int, ...]:
    """Recover indices d_i from rank(projection to weights > t)."""
    dimension = matrix.nrows()
    assert matrix.rank() == dimension
    maximum = max(q + v for q, v in labels)
    tail_ranks = []
    for t in range(-1, maximum + 1):
        selected = [j for j, (q, v) in enumerate(labels) if q + v > t]
        rank = select_columns(matrix, selected).rank() if selected else 0
        tail_ranks.append(rank)
    spectrum = []
    # rank(>t-1)-rank(>t) counts indices equal to t.
    for t in range(maximum + 1):
        multiplicity = tail_ranks[t] - tail_ranks[t + 1]
        spectrum.extend([t] * multiplicity)
    assert len(spectrum) == dimension
    return tuple(spectrum)


def record(D: int, modulus: int | None):
    labels, matrix = compatible_rows(D, modulus)
    full = forney_spectrum(labels, matrix)
    positive = forney_spectrum(labels, select_rows(matrix, 1, D + 1))
    prefixes = {
        R: forney_spectrum(labels, select_rows(matrix, 1, R + 1))
        for R in range(1, D + 1)
    }
    return full, positive, prefixes


def ceil_two_thirds(D: int) -> int:
    value = 0
    while value ** 3 < D ** 2:
        value += 1
    return value


def audit_patterns(D: int, full, positive, prefixes) -> None:
    terminal = _BASE.tau(D)
    assert full == (0,) + positive
    assert positive[-1] == terminal

    # Observed closed low-degree branch, checked in both characteristics.
    if D % 2 == 0:
        d = D // 2
        predicted = tuple(
            terminal - (d - i) ** 2
            for i in range(1, max(1, d - 1))
        )
    else:
        d = (D - 1) // 2
        predicted = tuple(
            terminal - (
                (d - i) * (d - i + 1) + (1 if i % 2 == 0 else 0)
            )
            for i in range(1, max(1, d - 1))
        )
    assert positive[:len(predicted)] == predicted

    # The cutoff actually used in the corrected normal-symbol route.
    h = ceil_two_thirds(D) + 1
    T = terminal - h
    R = (T - 1) // (D + 1)
    if R > 0:
        assert prefixes[R][0] >= T


def main() -> None:
    parser = ArgumentParser()
    parser.add_argument("--through", type=int, default=20)
    parser.add_argument("--primes", type=int, nargs="+", default=[1_000_003])
    parser.add_argument("--exact", type=int, nargs="*", default=list(range(1, 11)))
    args = parser.parse_args()
    exact_set = set(args.exact)
    for D in range(1, args.through + 1):
        modular_records = [record(D, prime) for prime in args.primes]
        modular = modular_records[0]
        assert all(other == modular for other in modular_records[1:])
        if D in exact_set:
            exact = record(D, None)
            assert exact == modular
        full, positive, prefixes = modular
        audit_patterns(D, full, positive, prefixes)
        print(
            f"D={D:2d} full={full} positive={positive} "
            f"prefix-min={[prefixes[r][0] for r in range(1, D + 1)]}"
        )


if __name__ == "__main__":
    main()

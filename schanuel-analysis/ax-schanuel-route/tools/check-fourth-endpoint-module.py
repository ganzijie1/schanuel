#!/usr/bin/env python3
"""Pressure test of the general clean-endpoint module at s=4.

The exact symbolic part proves the type count, Laurent rank, and constructs a
Q[[t]]-saturated 50-generator chart.  The modular Toeplitz calculation is an
independent finite-field audit of the intrinsic Smith profile; it is evidence
for the displayed characteristic-zero profile unless supplemented by exact
rank certificates.
"""

from __future__ import annotations

from fractions import Fraction
from math import comb, factorial

import sympy as sp
from flint import fmpq, fmpq_mat, nmod_mat


S = 4
D = 2*S + 1
RANK = 2*(S+1)**2
PRIMES = (1000003, 1000033)


def types(s: int = S):
    d = 2*s+1
    return tuple((a, r, v) for a in range(d+1) for r in range(a+1)
                 for v in range(s+1) if a+r+2*v <= d)


TYPES = types()
assert len(TYPES) == 2*comb(S+3, 3) == 70
assert RANK == 50


def canonical_block(v: int):
    p = sp.symbols("p")
    block = [kind for kind in TYPES if kind[2] == v]
    maximum_a = D-2*v
    polys = [sp.Poly(sp.expand((p-1)**(a+r)*(p+1)**r
                               * p**(maximum_a-a)), p)
             for a, r, _ in block]
    degree = max(poly.degree() for poly in polys)
    matrix = sp.Matrix(degree+1, len(block), lambda i, j:
                       polys[j].coeff_monomial(p**i))
    return block, matrix


def saturated_chart_certificate():
    """Greedy decreasing-a matroid bases are automatically t-saturated."""
    chart = []
    report = {}
    for v in range(S+1):
        block, matrix = canonical_block(v)
        order = sorted(range(len(block)), key=lambda j:
                       (-block[j][0], block[j][1]))
        chosen = []
        old_rank = 0
        for j in order:
            trial = matrix[:, chosen+[j]]
            new_rank = trial.rank()
            if new_rank > old_rank:
                chosen.append(j)
                old_rank = new_rank
        expected = 2*(D-2*v)
        assert old_rank == matrix.rank() == expected
        basis = matrix[:, chosen]
        omitted = []
        for j, kind in enumerate(block):
            if j in chosen:
                continue
            solution, parameters = basis.gauss_jordan_solve(matrix[:, j])
            assert parameters.rows == 0 and basis*solution == matrix[:, j]
            terms = []
            for i, coefficient in enumerate(solution):
                if coefficient:
                    exponent = block[chosen[i]][0]-kind[0]
                    assert exponent >= 0
                    terms.append((block[chosen[i]], str(coefficient), exponent))
            omitted.append((kind, terms))
        selected = [block[j] for j in chosen]
        chart.extend(selected)
        report[v] = {"rank": expected, "selected": selected,
                     "omitted_relations": omitted}
    assert len(chart) == RANK and len(set(chart)) == RANK
    assert sum(len(x["omitted_relations"]) for x in report.values()) == 20
    return tuple(chart), report


def stirling2(n: int, k: int) -> int:
    return sum((-1)**(k-j)*comb(k, j)*j**n
               for j in range(k+1)) // factorial(k)


def coefficient(kind, d: int, k: int) -> Fraction:
    a, r, v = kind
    answer = Fraction(0)
    for alpha in range(r+1):
        for ell in range(v, k+1):
            beta = k-r-alpha-ell
            if beta < 0 or d != a+r+alpha+beta+2*ell:
                continue
            if a == 0 and beta:
                continue
            negative_binomial = (1 if beta == 0 else
                                 (-1)**beta*comb(a+beta-1, beta))
            answer += Fraction(comb(r, alpha)*2**(r-alpha)
                               * negative_binomial*factorial(v)
                               * stirling2(ell, v), factorial(ell))
    return answer


def mod_fraction(value: Fraction, prime: int) -> int:
    return value.numerator % prime * pow(value.denominator, -1, prime) % prime


def modular_smith_profile(chart, prime: int, stop: int = 30):
    """Smith exponents of the saturated square chart, audited modulo prime."""
    blocks = [[[mod_fraction(coefficient(kind, d, k), prime)
                for kind in chart] for d in range(RANK)]
              for k in range(stop)]
    nullities = []
    for width in range(1, stop+1):
        matrix = nmod_mat(RANK*width, RANK*width, prime)
        for out_degree in range(width):
            for in_degree in range(out_degree+1):
                block = blocks[out_degree-in_degree]
                row0 = out_degree*RANK
                col0 = in_degree*RANK
                for d, row in enumerate(block):
                    for j, value in enumerate(row):
                        if value:
                            matrix[row0+d, col0+j] = value
        nullities.append(RANK*width-matrix.rank())
    counts = [nullities[0]]+[b-a for a, b in zip(nullities, nullities[1:])]
    assert counts[-1] == 0
    valuations = [0]*(RANK-counts[0])
    for exponent in range(1, len(counts)):
        valuations += [exponent]*(counts[exponent-1]-counts[exponent])
    return valuations, nullities, counts


def exact_truncated_nullity(chart, width: int) -> int:
    """Characteristic-zero audit at one terminal truncation width."""
    blocks = [[[coefficient(kind, d, k) for kind in chart]
               for d in range(RANK)] for k in range(width)]
    matrix = fmpq_mat(RANK*width, RANK*width)
    for out_degree in range(width):
        for in_degree in range(out_degree+1):
            block = blocks[out_degree-in_degree]
            row0 = out_degree*RANK
            col0 = in_degree*RANK
            for d, row in enumerate(block):
                for j, value in enumerate(row):
                    if value:
                        matrix[row0+d, col0+j] = fmpq(
                            value.numerator, value.denominator)
    return RANK*width-matrix.rank()


def general_tail_threshold(memory: int):
    """Derive, rather than fit, the uniform pointed-tail threshold.

    Page s has s old boundary layers B,...,B+s-1.  A recurrence coefficient
    divisible by t^s sends even the last layer to B-1.  Since generator
    coefficients have valuation >=ceil((d-D)/2), it suffices that
    ceil((d-D)/2)-memory >= s.  The least such d is D+2(memory+s)-1.
    """
    first = D+2*(memory+S)-1
    assert (first-D+1)//2-memory >= S
    assert ((first-1-D+1)//2-memory) < S
    return {"required_recurrence_divisibility": S,
            "pointed_tail_starts": first,
            "retained_deficits": (0, first-1),
            "valuation_bound": f"ceil((d-{D})/2)-{memory} >= {S}"}


if __name__ == "__main__":
    chart, relations = saturated_chart_certificate()
    audits = {}
    for prime in PRIMES:
        vals, nullities, counts = modular_smith_profile(chart, prime)
        audits[prime] = {"valuations": vals, "total_defect": sum(vals),
                         "maximum_exponent": max(vals),
                         "nullities": nullities, "increments": counts}
    first = audits[PRIMES[0]]
    assert all(audits[p]["valuations"] == first["valuations"]
               for p in PRIMES[1:])
    exact_terminal = {width: exact_truncated_nullity(chart, width)
                      for width in (29, 30)}
    assert exact_terminal == {29: 580, 30: 580}
    # Equality at widths 29 and 30 proves total length 580 and max <=29.
    # At width 28 the rational nullity is at most the modular nullity 579,
    # so the maximum exponent is not <=28.  Thus max=29 exactly over Q.
    assert first["nullities"][27] == 579
    tail = general_tail_threshold(first["maximum_exponent"])
    print({"type_count": len(TYPES), "laurent_rank": RANK,
           "relation_count": sum(len(x["omitted_relations"])
                                 for x in relations.values()),
           "block_ranks": [relations[v]["rank"] for v in range(S+1)],
           "chart": chart,
           "modular_smith_profile": first["valuations"],
           "exact_total_defect": 580, "exact_maximum_exponent": 29,
           "exact_terminal_nullities": exact_terminal, "tail": tail})
    print("PASS: s=4 saturated chart, exact defect 580 and memory 29; "
          "the full Smith partition agrees modulo two primes")

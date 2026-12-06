#!/usr/bin/env python3
"""Modular rank ledger for Note 1071's cross-depth correction operator.

All entries are first defined by the exact Stirling coefficient formulas and
then reduced modulo a good prime.  The ranks therefore certify lower bounds
over Q; this script is an exploratory obstruction ledger, not an all-s proof.
"""

from functools import lru_cache
from math import comb, factorial

from flint import nmod_mat


PRIME = 1_000_003


@lru_cache(None)
def stirling2(n, k):
    if k < 0 or k > n:
        return 0
    return sum((-1)**(k-j)*comb(k, j)*j**n
               for j in range(k+1)) // factorial(k)


@lru_cache(None)
def stirling1(n, k):
    if k < 0 or k > n:
        return 0
    row = [0]*(n+1)
    row[0] = 1
    for m in range(n):
        nxt = [0]*(n+1)
        for j in range(m+1):
            nxt[j] -= m*row[j]
            nxt[j+1] += row[j]
        row = nxt
    return row[k]


def mod_fraction(numerator, denominator, prime=PRIME):
    return numerator % prime * pow(denominator, -1, prime) % prime


def coefficient(kind, deficit, t_degree, prime=PRIME):
    a, r, v = kind
    answer = 0
    for alpha in range(r+1):
        for ell in range(v, t_degree+1):
            beta = t_degree-r-alpha-ell
            if beta < 0 or deficit != a+r+alpha+beta+2*ell:
                continue
            if a == 0 and beta:
                continue
            neg_num = 1 if beta == 0 else (-1)**beta*comb(a+beta-1, beta)
            numerator = (comb(r, alpha)*2**(r-alpha)*neg_num
                         *factorial(v)*stirling2(ell, v))
            answer += mod_fraction(numerator, factorial(ell), prime)
    return answer % prime


def pivot_columns(matrix):
    reduced, rank = matrix.rref()
    pivots = []
    for i in range(rank):
        pivots.append(next(j for j in range(reduced.ncols())
                           if reduced[i, j]))
    return pivots


def polynomial_multiply(left, right, prime):
    answer = [0]*(len(left)+len(right)-1)
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            answer[i+j] = (answer[i+j]+x*y) % prime
    return answer


def signed_binomial_power(sign, exponent, prime):
    return [(comb(exponent, j)*sign**(exponent-j)) % prime
            for j in range(exponent+1)]


def audit(s, prime=PRIME, supports=False):
    D = 2*s+1
    B = s*s+3*s+1
    J = B+s
    d0 = 2*s*s+10*s+2
    types = tuple((a, r, v) for a in range(D+1)
                  for r in range(a+1)
                  for v in range((D-a-r)//2+1))
    width = B*len(types)

    @lru_cache(None)
    def newton(kind_index, deficit, degree):
        if degree < 0:
            return 0
        answer = 0
        for k in range(degree+1):
            value = coefficient(types[kind_index], deficit, k, prime)
            if value:
                answer += (value * factorial(k) * stirling1(degree, k)
                           * pow(factorial(degree), -1, prime))
        return answer % prime

    def row(q, d):
        values = [0]*width
        for u in range(min(B-1, q)+1):
            degree = q-u
            offset = u*len(types)
            for c in range(len(types)):
                values[offset+c] = newton(c, d, degree)
        return values

    low_labels = ([(q, d) for q in range(J) for d in range(D+1)]
                  + [(J, d) for d in range(2, D+1)])
    low0_count = J*(D+1)
    intermediate_labels = [
        (q, d) for d in range(D+1, d0)
        for q in range((d-D+1)//2, J)
    ]
    low_rows = [row(*label) for label in low_labels]
    intermediate_rows = [row(*label) for label in intermediate_labels]
    low = nmod_mat(low_rows, prime)
    low0 = nmod_mat(low_rows[:low0_count], prime)
    intermediate = nmod_mat(intermediate_rows, prime)
    stacked = nmod_mat(low_rows+intermediate_rows, prime)
    stacked0 = nmod_mat(low_rows[:low0_count]+intermediate_rows, prime)
    rank_l = low.rank()
    rank_l0 = low0.rank()
    rank_e = intermediate.rank()
    rank_le = stacked.rank()
    rank_l0e = stacked0.rank()
    image_on_kernel = rank_le-rank_l
    genuine_cokernel = rank_e-image_on_kernel
    report = {
        "s": s,
        "source_dimension": width,
        "low_rows": len(low_labels),
        "intermediate_ferrers_rows": len(intermediate_labels),
        "rank_L": rank_l,
        "rank_L0_without_current": rank_l0,
        "rank_E": rank_e,
        "rank_stacked": rank_le,
        "rank_L0_stacked_E": rank_l0e,
        "current_gain_over_L0": rank_l-rank_l0,
        "dim_U": width-rank_l,
        "rank_E_on_U": image_on_kernel,
        "genuine_obstruction_dimension": genuine_cokernel,
        "old_low_intersection_dimension": rank_e+rank_l0-rank_l0e,
        "intersection_growth_after_current": (
            genuine_cokernel-(rank_e+rank_l0-rank_l0e)),
    }
    if supports:
        old_complete_rows = low_rows[:low0_count]+intermediate_rows
        current_rows = low_rows[low0_count:]
        suffix_gains = []
        for blocks in range(1, min(B, 2*s+2)+1):
            first = (B-blocks)*len(types)
            old_suffix = [values[first:] for values in old_complete_rows]
            current_suffix = [values[first:] for values in current_rows]
            old_rank = nmod_mat(old_suffix, prime).rank()
            augmented_rank = nmod_mat(old_suffix+current_suffix, prime).rank()
            suffix_gains.append(augmented_rank-old_rank)
        report["terminal_source_block_current_gains"] = suffix_gains
        low_indices = pivot_columns(low.transpose())
        intermediate_indices = pivot_columns(intermediate.transpose())
        independent_rows = ([low_rows[i] for i in low_indices]
                            + [intermediate_rows[i]
                               for i in intermediate_indices])
        combined = nmod_mat(independent_rows, prime)
        relations, nullity = combined.transpose().nullspace()
        assert nullity == genuine_cokernel
        offset = len(low_indices)
        relation_supports = []
        union = set()
        common_rows = []
        for column in range(nullity):
            labels = [intermediate_labels[intermediate_indices[j]]
                      for j in range(len(intermediate_indices))
                      if relations[offset+j, column]]
            assert labels
            low_support = [low_labels[low_indices[j]]
                           for j in range(len(low_indices))
                           if relations[j, column]]
            current_support = [label for label in low_support
                               if label[0] == J]
            union.update(labels)
            relation_supports.append({
                "count": len(labels),
                "q_range": (min(q for q, _d in labels),
                            max(q for q, _d in labels)),
                "d_range": (min(d for _q, d in labels),
                            max(d for _q, d in labels)),
                "low_count": len(low_support),
                "current_low_labels": current_support,
            })
            common = [0]*width
            for j in range(len(low_indices)):
                scalar = int(relations[j, column])
                if scalar:
                    source = low_rows[low_indices[j]]
                    common = [(x + scalar*y) % prime
                              for x, y in zip(common, source)]
            assert any(common)
            common_rows.append(common)
        common_matrix = nmod_mat(common_rows, prime)
        assert common_matrix.rank() == nullity
        block_ranks = {}
        block_shift_ranks = {}
        for v in range(s+1):
            type_indices = [i for i, kind in enumerate(types) if kind[2] == v]
            columns = [u*len(types)+i for u in range(B)
                       for i in type_indices]
            block = nmod_mat([[common_rows[i][j] for j in columns]
                              for i in range(nullity)], prime)
            block_ranks[v] = block.rank()
            block_shift_ranks[v] = [nmod_mat(
                [[common_rows[i][u*len(types)+j] for j in type_indices]
                 for i in range(nullity)], prime).rank()
                for u in range(B)]
        report["intersection_relation_supports"] = relation_supports
        report["intersection_E_union"] = {
            "count": len(union),
            "q_range": (min(q for q, _d in union),
                        max(q for q, _d in union)),
            "d_range": (min(d for _q, d in union),
                        max(d for _q, d in union)),
        }
        report["intersection_common_vector_raw_v_block_ranks"] = block_ranks
        report["intersection_common_vector_v_block_ranks_by_shift"] = (
            block_shift_ranks)

        # Resolve the faithful shift-u=0 projection into the canonical
        # v=0 Laurent block.  Multiplication by p^(2s+1) identifies that
        # block with polynomials of degree at most 4s+1.
        v0_indices = [i for i, kind in enumerate(types) if kind[2] == 0]
        canonical_dimension = 4*s+2
        polynomial_columns = []
        for index in v0_indices:
            a, r, _v = types[index]
            polynomial = polynomial_multiply(
                signed_binomial_power(-1, a+r, prime),
                signed_binomial_power(1, r, prime), prime)
            polynomial = [0]*(2*s+1-a)+polynomial
            polynomial += [0]*(canonical_dimension-len(polynomial))
            assert len(polynomial) == canonical_dimension
            polynomial_columns.append(polynomial)
        polynomial_matrix = nmod_mat(canonical_dimension, len(v0_indices),
                                     prime)
        for j, polynomial in enumerate(polynomial_columns):
            for i, value in enumerate(polynomial):
                polynomial_matrix[i, j] = value
        assert polynomial_matrix.rank() == canonical_dimension
        basis_columns = pivot_columns(polynomial_matrix)
        square = nmod_mat([[polynomial_matrix[i, j]
                            for j in basis_columns]
                           for i in range(canonical_dimension)], prime)
        inverse = square.inv()
        canonical_rows = nmod_mat(nullity, canonical_dimension, prime)
        selected_rows = nmod_mat(nullity, canonical_dimension, prime)
        for row_index, common in enumerate(common_rows):
            selected = nmod_mat(1, canonical_dimension, prime)
            for j, column in enumerate(basis_columns):
                selected[0, j] = common[v0_indices[column]]
                selected_rows[row_index, j] = selected[0, j]
            canonical = selected*inverse
            for j in range(canonical_dimension):
                canonical_rows[row_index, j] = canonical[0, j]
            # This is the selected-chart projection at source shift u=0.
            # Rejected honest types mix this shift with later shifts, so the
            # reconstructed vector is intentionally not asserted to equal
            # the full raw honest v=0 block.
        canonical_rank = canonical_rows.rank()
        selected_rank = selected_rows.rank()
        assert canonical_rank == selected_rank
        annihilator, annihilator_dimension = canonical_rows.nullspace()
        canonical_pivots = pivot_columns(canonical_rows)
        canonical_gaps = [j for j in range(canonical_dimension)
                          if j not in canonical_pivots]
        report["v0_canonical_laurent_projection"] = {
            "dimension": canonical_rank,
            "selected_chart_dimension": selected_rank,
            "ambient_dimension": canonical_dimension,
            "annihilator_dimension": annihilator_dimension,
            "rref_free_degrees": canonical_gaps,
            "annihilator_supports": [
                [i for i in range(canonical_dimension)
                 if annihilator[i, j]]
                for j in range(annihilator_dimension)],
        }

        # Full honest-to-saturated Toeplitz resolution of the v=0 block.
        # Unlike the preceding shift-zero projection, this retains the
        # positive t-shifts in the rejected-type relations.
        chosen = []
        old_rank = 0
        order = sorted(range(len(v0_indices)),
                       key=lambda j: (-types[v0_indices[j]][0],
                                      types[v0_indices[j]][1]))
        for j in order:
            trial = nmod_mat(canonical_dimension, len(chosen)+1, prime)
            for h in range(canonical_dimension):
                for k, column in enumerate(chosen+[j]):
                    trial[h, k] = polynomial_matrix[h, column]
            new_rank = trial.rank()
            if new_rank > old_rank:
                chosen.append(j)
                old_rank = new_rank
        assert old_rank == canonical_dimension
        chart_polynomial = nmod_mat([
            [polynomial_matrix[h, j] for j in chosen]
            for h in range(canonical_dimension)], prime)
        chart_inverse = chart_polynomial.inv()
        relations = []
        maximum_delta = 0
        for j, type_index in enumerate(v0_indices):
            column = nmod_mat(canonical_dimension, 1, prime)
            for h in range(canonical_dimension):
                column[h, 0] = polynomial_matrix[h, j]
            gamma = chart_inverse*column
            terms = []
            a = types[type_index][0]
            for b, chosen_index in enumerate(chosen):
                value = int(gamma[b, 0])
                if value:
                    delta = types[v0_indices[chosen_index]][0]-a
                    assert delta >= 0
                    maximum_delta = max(maximum_delta, delta)
                    terms.append((b, delta, value))
            relations.append(terms)
        output_shifts = B+maximum_delta
        equations = B*len(v0_indices)
        unknowns = output_shifts*canonical_dimension
        augmented = nmod_mat(equations, unknowns+nullity, prime)
        for u in range(B):
            for j, terms in enumerate(relations):
                equation = u*len(v0_indices)+j
                for b, delta, value in terms:
                    augmented[equation, (u+delta)*canonical_dimension+b] = value
                global_column = u*len(types)+v0_indices[j]
                for k in range(nullity):
                    augmented[equation, unknowns+k] = common_rows[k][global_column]
        reduced, augmented_rank = augmented.rref()
        pivot_rows = {}
        inconsistent_pivots = []
        for i in range(augmented_rank):
            pivot = next(j for j in range(unknowns+nullity)
                         if reduced[i, j])
            if pivot >= unknowns:
                inconsistent_pivots.append(pivot-unknowns)
                continue
            pivot_rows[pivot] = i
        if inconsistent_pivots:
            report["v0_saturated_toeplitz_laurent_projection"] = {
                "status": "coordinate_resolution_inconsistent",
                "chart_dimension": canonical_dimension,
                "maximum_relation_shift": maximum_delta,
                "inconsistent_rhs_columns": sorted(set(inconsistent_pivots)),
                "warning": (
                    "The proposed honest-to-saturated Toeplitz chart does "
                    "not resolve these common rows; no Laurent-shell claim "
                    "is inferred from this diagnostic."
                ),
            }
            return report
        chart_solutions = nmod_mat(nullity, unknowns, prime)
        for variable, row_index in pivot_rows.items():
            for k in range(nullity):
                chart_solutions[k, variable] = reduced[row_index, unknowns+k]
        # Convert actual saturated-chart coordinates to consecutive Laurent
        # monomials at each output shift.
        canonical_solutions = nmod_mat(nullity, unknowns, prime)
        for u in range(output_shifts):
            actual = nmod_mat(nullity, canonical_dimension, prime)
            for i in range(nullity):
                for j in range(canonical_dimension):
                    actual[i, j] = chart_solutions[
                        i, u*canonical_dimension+j]
            canonical = actual*chart_inverse
            for i in range(nullity):
                for j in range(canonical_dimension):
                    canonical_solutions[i, u*canonical_dimension+j] = canonical[i, j]
        toeplitz_shift_ranks = []
        toeplitz_blocks = []
        for u in range(output_shifts):
            block = nmod_mat([
                [canonical_solutions[i, u*canonical_dimension+j]
                 for j in range(canonical_dimension)]
                for i in range(nullity)], prime)
            toeplitz_shift_ranks.append(block.rank())
            toeplitz_blocks.append(block)
        first_block = toeplitz_blocks[0]
        first_annihilator, first_annihilator_dimension = (
            first_block.nullspace())
        first_pivots = pivot_columns(first_block)
        report["v0_saturated_toeplitz_laurent_projection"] = {
            "chart_dimension": canonical_dimension,
            "maximum_relation_shift": maximum_delta,
            "ranks_by_output_shift": toeplitz_shift_ranks,
            "total_rank": canonical_solutions.rank(),
            "first_shift_rref_free_degrees": [
                j for j in range(canonical_dimension)
                if j not in first_pivots],
            "first_shift_annihilator_dimension": (
                first_annihilator_dimension),
            "first_shift_annihilator_supports": [
                [i for i in range(canonical_dimension)
                 if first_annihilator[i, j]]
                for j in range(first_annihilator_dimension)],
        }
    return report


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("pages", nargs="*", type=int, default=[1, 2, 3, 4])
    parser.add_argument("--supports", action="store_true")
    args = parser.parse_args()
    for page in args.pages:
        print(audit(page, supports=args.supports), flush=True)
    print("PASS: cross-depth correction rank ledger completed modulo 1000003")

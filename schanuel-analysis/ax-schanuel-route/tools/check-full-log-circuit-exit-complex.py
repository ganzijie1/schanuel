#!/usr/bin/env python3
"""Exact/modular audit of the first full logarithmic circuit exit complexes.

This is deliberately restricted to L=1,2 (and optionally L=3 after those
tests pass).  Interior coefficients are represented in U,V coordinates;
all logarithmic terms which can reach a retained Ferrers row are kept.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
from functools import lru_cache
from math import comb, factorial

from flint import fmpq, fmpq_mat, nmod_mat


DEFAULT_PRIMES = (1_000_003, 1_000_033)
ACTUAL = {1: 2, 2: 1, 3: 0}


def add_poly(left, right, scalar=Fraction(1)):
    out = dict(left)
    for key, value in right.items():
        out[key] = out.get(key, Fraction(0)) + scalar * value
        if not out[key]:
            del out[key]
    return out


def mul_poly(left, right, degree_cap):
    out = {}
    for (a, b), x in left.items():
        for (c, d), y in right.items():
            if a + c + b + d <= degree_cap:
                key = (a + c, b + d)
                out[key] = out.get(key, Fraction(0)) + x * y
    return {key: value for key, value in out.items() if value}


def log_poly(axis, degree_cap):
    return {
        (n, 0) if axis == 0 else (0, n): Fraction((-1) ** (n + 1), n)
        for n in range(1, degree_cap + 1)
    }


def circuit_relations(L, degree_cap):
    X, Y = log_poly(0, degree_cap), log_poly(1, degree_cap)
    X2 = mul_poly(X, X, degree_cap)
    Y2 = mul_poly(Y, Y, degree_cap)
    one = {(0, 0): Fraction(1)}
    result = {}
    for i in range(L):
        for j in range(L):
            result[("A", i, j)] = {
                (i + 1, j): Y,
                (i, j + 1): {key: -value for key, value in X.items()},
            }
    for i in range(1, L + 1):
        for j in range(L - 1):
            result[("V", i, j)] = {
                (i, j + 2): one,
                (i, j + 1): {key: -2 * value for key, value in Y.items()},
                (i, j): Y2,
                (i - 1, j + 1): {(0, 0): Fraction(-1)},
            }
    for i in range(L - 1):
        for j in range(1, L + 1):
            result[("H", i, j)] = {
                (i + 2, j): one,
                (i + 1, j): {key: -2 * value for key, value in X.items()},
                (i, j): X2,
                (i + 1, j - 1): {(0, 0): Fraction(-1)},
            }
    return result


def add_relation(total, relation, multiplier, degree_cap):
    for face, coefficient in relation.items():
        product = mul_poly(coefficient, multiplier, degree_cap)
        total[face] = add_poly(total.get(face, {}), product)
        if not total[face]:
            del total[face]


def check_three_family_syzygy(relations, degree_cap):
    """Check YH_01-XV_10-A_11+(1+XY)A_00=0 coefficientwise."""
    X, Y = log_poly(0, degree_cap), log_poly(1, degree_cap)
    one = {(0, 0): Fraction(1)}
    one_plus_XY = add_poly(one, mul_poly(X, Y, degree_cap))
    total = {}
    add_relation(total, relations[("H", 0, 1)], Y, degree_cap)
    add_relation(total, relations[("V", 1, 0)], X, degree_cap)
    # Correct the signs of the last addition and add the remaining terms.
    for face in list(total):
        # Undo +X V and replace it by -X V.
        xv = mul_poly(relations[("V", 1, 0)].get(face, {}), X, degree_cap)
        total[face] = add_poly(total[face], xv, Fraction(-2))
        if not total[face]:
            del total[face]
    add_relation(total, relations[("A", 1, 1)],
                 {(0, 0): Fraction(-1)}, degree_cap)
    add_relation(total, relations[("A", 0, 0)], one_plus_XY, degree_cap)
    assert not total
    return True


def central_labels(L):
    B = 2 * L + 1
    Q = (8 * L * L + 11 * L + 4) // 4
    labels = []
    for q in range(Q):
        c = (3 * (q // B) + 1) // 2
        labels.extend((q, n) for n in range(-L - q + c, L + q - c + 1))
    return labels


@lru_cache(maxsize=None)
def newton_entry(row_label, column_label):
    q, n = row_label
    i, j, a, b = column_label
    value = Fraction(0)
    for amplitude_power in range(min(i + j, q) + 1):
        remainder = q - amplitude_power
        numerator = remainder + n - i + j
        if numerator & 1:
            continue
        p = numerator // 2
        s = remainder - p
        if p < a or s < b:
            continue
        value += Fraction(
            comb(i + j, amplitude_power)
            * factorial(a) * stirling2(p, a)
            * factorial(b) * stirling2(s, b),
            factorial(p) * factorial(s),
        )
    return value


@lru_cache(maxsize=None)
def stirling2(n, k):
    if n < 0 or k < 0 or k > n:
        return 0
    row = [1] + [0] * k
    for degree in range(1, n + 1):
        nxt = [0] * (k + 1)
        for order in range(1, min(degree, k) + 1):
            nxt[order] = row[order - 1] + order * row[order]
        row = nxt
    return row[k]


def relation_observation(labels, relation, shift, target, B, degree_cap):
    p, q = shift
    target_box = {}
    residue = [Fraction(0)] * len(labels)
    for face, coefficient in relation.items():
        shifted = mul_poly(coefficient, {(p, q): Fraction(1)}, degree_cap)
        for (a, b), value in shifted.items():
            if face == target and a < B and b < B:
                target_box[(a, b)] = target_box.get((a, b), Fraction(0)) + value
            elif a >= B or b >= B:
                column = face + (a, b)
                for row, label in enumerate(labels):
                    residue[row] += value * newton_entry(label, column)
    return target_box, residue


def rank_mod(rows, prime):
    if not rows:
        return 0
    work = [[(x.numerator % prime) * pow(x.denominator % prime, -1, prime) % prime
             for x in row] for row in rows]
    m, n = len(work), len(work[0])
    pivot_row = 0
    for col in range(n):
        pivot = next((r for r in range(pivot_row, m) if work[r][col]), None)
        if pivot is None:
            continue
        work[pivot_row], work[pivot] = work[pivot], work[pivot_row]
        inverse = pow(work[pivot_row][col], -1, prime)
        work[pivot_row] = [(x * inverse) % prime for x in work[pivot_row]]
        for r in range(m):
            if r != pivot_row and work[r][col]:
                scale = work[r][col]
                work[r] = [(x - scale * y) % prime
                           for x, y in zip(work[r], work[pivot_row])]
        pivot_row += 1
        if pivot_row == m:
            break
    return pivot_row


def transpose_columns(columns):
    if not columns:
        return []
    return [[columns[col][row] for col in range(len(columns))]
            for row in range(len(columns[0]))]


def exact_rank(rows):
    if not rows:
        return 0
    entries = [fmpq(value.numerator, value.denominator)
               for row in rows for value in row]
    return fmpq_mat(len(rows), len(rows[0]), entries).rank()


def exact_matrix(rows):
    entries = [fmpq(value.numerator, value.denominator)
               for row in rows for value in row]
    return fmpq_mat(len(rows), len(rows[0]), entries)


def kernel_certificate(rows, state_labels):
    """Return an exact RREF nullspace certificate and family support data."""
    matrix = exact_matrix(rows)
    reduced, rank = matrix.rref()
    pivots = []
    for row in range(rank):
        pivot = next(col for col in range(matrix.ncols())
                     if reduced[row, col] != 0)
        pivots.append(pivot)
    pivot_set = set(pivots)
    free = [col for col in range(matrix.ncols()) if col not in pivot_set]
    basis = fmpq_mat(matrix.ncols(), len(free))
    family_histogram = {}
    for out_col, free_col in enumerate(free):
        basis[free_col, out_col] = 1
        for row, pivot_col in enumerate(pivots):
            basis[pivot_col, out_col] = -reduced[row, free_col]
        families = tuple(sorted({state_labels[index][0][0]
                                 for index in range(matrix.ncols())
                                 if basis[index, out_col] != 0}))
        family_histogram[families] = family_histogram.get(families, 0) + 1
    product = matrix * basis
    assert all(product[row, col] == 0
               for row in range(product.nrows())
               for col in range(product.ncols()))
    return len(free), family_histogram


def mod_fraction(value, prime):
    value = Fraction(value)
    return value.numerator * pow(value.denominator, -1, prime) % prime


def modular_extension(L, prime=1_000_003):
    """Fast higher-L probe using E=-AI, not an exact-Q certificate."""
    B = 2 * L + 1
    labels = central_labels(L)
    degree_cap = max(q for q, _ in labels)
    top = (L, L)
    faces = [(i, j) for i in range(L + 1) for j in range(L + 1)
             if (i, j) != top]
    C0_labels = [face + (a, b) for face in faces
                 for a in range(B) for b in range(B)]
    C0_lookup = {label: row for row, label in enumerate(C0_labels)}
    relations = {name: relation
                 for name, relation in circuit_relations(L, degree_cap).items()
                 if all(face != top for face in relation)}
    state_labels = [(name, p, q) for name in relations
                    for p in range(B) for q in range(B)]
    interior = nmod_mat(len(C0_labels), len(state_labels), prime)
    column = 0
    for name, relation in relations.items():
        for p in range(B):
            for q in range(B):
                for face, coefficient in relation.items():
                    shifted = mul_poly(coefficient, {(p, q): Fraction(1)},
                                       degree_cap)
                    for (a, b), value in shifted.items():
                        if a < B and b < B:
                            row = C0_lookup[face + (a, b)]
                            interior[row, column] = (
                                int(interior[row, column])
                                + mod_fraction(value, prime)
                            ) % prime
                column += 1
    amplitude = nmod_mat(len(labels), len(C0_labels), prime)
    for row, ferrers_label in enumerate(labels):
        for column, label in enumerate(C0_labels):
            amplitude[row, column] = mod_fraction(
                newton_entry(ferrers_label, label), prime
            )
    observed_exit = amplitude * interior
    rank_I = interior.rank()
    rank_E = observed_exit.rank()
    return {
        "L": L,
        "field": f"F_{prime}",
        "status": "modular probe only",
        "C1_states": len(state_labels),
        "C0_box_states": len(C0_labels),
        "rank_I": rank_I,
        "rank_E_equals_rank_AI": rank_E,
        "exit_H": rank_I - rank_E,
        "actual": ACTUAL.get(L),
    }


def graph_complex_audit(L, primes=DEFAULT_PRIMES):
    """Audit the literal mapping-cylinder complex on every non-top face."""
    B = 2 * L + 1
    labels = central_labels(L)
    degree_cap = max(q for q, _ in labels)
    top = (L, L)
    faces = [(i, j) for i in range(L + 1) for j in range(L + 1)
             if (i, j) != top]
    face_lookup = {face: index for index, face in enumerate(faces)}
    all_relations = circuit_relations(L, degree_cap)
    three_family_identity = (
        check_three_family_syzygy(all_relations, degree_cap) if L >= 2 else None
    )
    relations = {name: relation for name, relation in all_relations.items()
                 if all(face != top for face in relation)}

    C0_labels = [face + (a, b) for face in faces
                 for a in range(B) for b in range(B)]
    C0_lookup = {label: row for row, label in enumerate(C0_labels)}
    raw_columns = []
    state_labels = []
    exit_set = set()
    for name, relation in relations.items():
        for p in range(B):
            for q in range(B):
                interior = {}
                exits = {}
                for face, coefficient in relation.items():
                    shifted = mul_poly(coefficient, {(p, q): Fraction(1)},
                                       degree_cap)
                    for (a, b), value in shifted.items():
                        label = face + (a, b)
                        if a < B and b < B:
                            interior[label] = interior.get(label, Fraction(0)) + value
                        else:
                            exits[label] = exits.get(label, Fraction(0)) + value
                            exit_set.add(label)
                raw_columns.append((interior, exits))
                state_labels.append((name, p, q))

    exit_labels = sorted(exit_set)
    exit_lookup = {label: row for row, label in enumerate(exit_labels)}
    I_columns, E_columns, OE_columns = [], [], []
    for interior, exits in raw_columns:
        ivec = [Fraction(0)] * len(C0_labels)
        evec = [Fraction(0)] * len(exit_labels)
        ovec = [Fraction(0)] * len(labels)
        for label, value in interior.items():
            ivec[C0_lookup[label]] += value
        for label, value in exits.items():
            evec[exit_lookup[label]] += value
            for row, ferrers_label in enumerate(labels):
                ovec[row] += value * newton_entry(ferrers_label, label)
        I_columns.append(ivec)
        E_columns.append(evec)
        OE_columns.append(ovec)

    A_columns = [[newton_entry(row, column) for row in labels]
                 for column in C0_labels]
    I_rows = transpose_columns(I_columns)
    E_rows = transpose_columns(E_columns)
    OE_rows = transpose_columns(OE_columns)
    A_rows = transpose_columns(A_columns)
    # The endpoint object is the retained Ferrers observation of the raw
    # tails.  Raw formal monomials distinguish states which the moving
    # Ferrers window intentionally identifies.
    joint_d1_rows = I_rows + OE_rows
    d0_rows = [a_row + oe_row for a_row, oe_row in zip(A_rows, OE_rows)]

    # Exact complex identity A I + O E = 0, column by column.
    AI_plus_OE = []
    for column, (interior_sparse, _exits_sparse) in enumerate(raw_columns):
        residual = []
        for row in range(len(labels)):
            value = OE_columns[column][row]
            value += sum(newton_entry(labels[row], label) * coefficient
                         for label, coefficient in interior_sparse.items())
            residual.append(value)
        AI_plus_OE.append(residual)
    complex_zero = all(not value for column in AI_plus_OE for value in column)
    assert complex_zero

    rank_A = exact_rank(A_rows)
    raw_exit_rank = exact_rank(E_rows)
    rank_E = exact_rank(OE_rows)
    rank_d1 = exact_rank(joint_d1_rows)
    rank_d0 = exact_rank(d0_rows)
    C0_dimension = len(C0_labels)
    exit_dimension = rank_E  # minimal state space im(E)
    h_middle = C0_dimension + exit_dimension - rank_d0 - rank_d1
    actual_nullity = C0_dimension - rank_A
    assert rank_d0 == rank_A
    # The carry is the exit-cycle quotient ker(E)/ker(I,E), and I embeds it
    # into ker(A).  Its dimension is rank(I,E)-rank(E).
    exit_homology = rank_d1 - rank_E
    assert exit_homology == actual_nullity, (
        L, rank_E, rank_d1, exit_homology, actual_nullity
    )
    C2_dimension, C2_family_support = kernel_certificate(
        joint_d1_rows, state_labels
    )
    assert C2_dimension == len(state_labels) - rank_d1

    modular = []
    for prime in primes:
        modular.append({
            "prime": prime,
            "rank_A": rank_mod(A_rows, prime),
            "rank_E": rank_mod(OE_rows, prime),
            "rank_d1": rank_mod(joint_d1_rows, prime),
            "rank_d0": rank_mod(d0_rows, prime),
        })
    assert all(item["rank_A"] == rank_A and item["rank_E"] == rank_E
               and item["rank_d1"] == rank_d1 and item["rank_d0"] == rank_d0
               for item in modular)

    return {
        "L": L,
        "B": B,
        "C2_full_syzygies": C2_dimension,
        "C2_family_support": C2_family_support,
        "three_family_identity": three_family_identity,
        "d1_d2_zero": True,
        "exit_cycles": len(state_labels) - rank_E,
        "C1_states": len(state_labels),
        "C0_box_states": C0_dimension,
        "minimal_exit_states": exit_dimension,
        "raw_exit_monomials": len(exit_labels),
        "raw_exit_rank": raw_exit_rank,
        "rank_d1": rank_d1,
        "rank_d0": rank_d0,
        "d0_d1_zero": complex_zero,
        "mapping_cone_middle_H": h_middle,
        "exact_exit_H": exit_homology,
        "actual_non_top_kernel": ACTUAL[L],
        "modular": modular,
    }


def audit(L, primes=DEFAULT_PRIMES):
    B = 2 * L + 1
    labels = central_labels(L)
    degree_cap = max(q for q, _ in labels)
    target = (L, L - 1)
    all_relations = circuit_relations(L, degree_cap)
    relations = {
        name: relation for name, relation in all_relations.items()
        if max(relation) <= target and target in relation
    }
    target_columns, exit_columns = [], []
    state_labels = []
    for name, relation in relations.items():
        for p in range(B):
            for q in range(B):
                target_box, residue = relation_observation(
                    labels, relation, (p, q), target, B, degree_cap
                )
                target_columns.append([
                    target_box.get((a, b), Fraction(0))
                    for a in range(B) for b in range(B)
                ])
                exit_columns.append(residue)
                state_labels.append((name, p, q))

    exit_rows = transpose_columns(exit_columns)
    target_rows = transpose_columns(target_columns)
    joint_rows = exit_rows + target_rows
    exact_exit_rank = exact_rank(exit_rows)
    exact_joint_rank = exact_rank(joint_rows)
    removable = exact_joint_rank - exact_exit_rank
    h0 = B * B - removable
    modular = []
    for prime in primes:
        erank = rank_mod(exit_rows, prime)
        jrank = rank_mod(joint_rows, prime)
        modular.append((prime, erank, jrank, B * B - (jrank - erank)))
    assert all(entry[1:] == (exact_exit_rank, exact_joint_rank, h0)
               for entry in modular)
    return {
        "L": L,
        "B": B,
        "relations": sorted(relations),
        "C1_states": len(state_labels),
        "Ferrers_rows": len(labels),
        "exact_exit_rank": exact_exit_rank,
        "exact_joint_rank": exact_joint_rank,
        "exact_H0": h0,
        "actual": ACTUAL[L],
        "modular": modular,
    }


def main(max_L, probe_L3):
    reports = [graph_complex_audit(L) for L in range(1, max_L + 1)]
    for report in reports:
        print(report, flush=True)
        assert report["exact_exit_H"] == report["actual_non_top_kernel"]
    print("PASS (finite audit): relative exit profile verified; ordinary cone homology reported separately")
    if probe_L3:
        report = modular_extension(3)
        print(report, flush=True)
        assert report["exit_H"] == ACTUAL[3]
        print("PASS (modular probe only): L=3 relative exit profile")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-L", type=int, default=2, choices=(1, 2))
    parser.add_argument("--probe-L3-mod-p", action="store_true")
    args = parser.parse_args()
    main(args.max_L, args.probe_L3_mod_p)

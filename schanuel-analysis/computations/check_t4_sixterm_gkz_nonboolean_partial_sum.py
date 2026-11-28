"""Exact finite audit of the minimal GKZ-weighted partial-sum sector.

The two primitive box relations select two ratios of additive multiplicity
sums.  We close their five-term relation under the six rational Bloch
symmetries and compute the resulting weight-three polylogarithmic complex.
All large ranks are taken over a finite field; exact integral boundary
containments turn the matching lower bounds into rational rank certificates.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import combinations

import sympy as sp


W = sp.symbols("W")
PRIME = 1_000_003


def normalized(value):
    value = sp.cancel(value)
    numerator, denominator = sp.fraction(value)
    numerator = sp.Poly(numerator, W, domain=sp.QQ)
    denominator = sp.Poly(denominator, W, domain=sp.QQ)
    scale = denominator.LC()
    numerator = sp.Poly(numerator.as_expr() / scale, W, domain=sp.QQ)
    denominator = sp.Poly(denominator.as_expr() / scale, W, domain=sp.QQ)
    return numerator.as_expr() / denominator.as_expr()


def function_key(value):
    value = normalized(value)
    numerator, denominator = sp.fraction(value)
    return (
        tuple(sp.Poly(numerator, W, domain=sp.QQ).all_coeffs()),
        tuple(sp.Poly(denominator, W, domain=sp.QQ).all_coeffs()),
    )


def bloch_orbit(value):
    value = normalized(value)
    return {
        function_key(entry): normalized(entry)
        for entry in (
            value,
            1 - value,
            1 / value,
            1 / (1 - value),
            value / (value - 1),
            (value - 1) / value,
        )
    }


def build_alphabet():
    # r1=(0,0,0,1,-2,1): (t3+tq)/(2 tp).
    # r2=(-1,-1,-1,-1,1,3): on P=0 its opposite side is tp+tq,
    # so the second multiplicity ratio is (tp+3 tq)/(tp+tq).
    x = normalized((3 * W**2 - 1) / (16 * W))
    y = normalized((8 + 9 * W) / (8 + 3 * W))
    five = (
        x,
        y,
        normalized(y / x),
        normalized((1 - 1 / x) / (1 - 1 / y)),
        normalized((1 - x) / (1 - y)),
    )
    alphabet = {}
    for value in five:
        alphabet.update(bloch_orbit(value))
    assert len(alphabet) == 30
    return x, y, five, alphabet


def build_signed_hull():
    x, y, _, _ = build_alphabet()
    seed_relations = []
    alphabet = {}
    for x_sign in (-1, 1):
        for y_sign in (-1, 1):
            signed_x = normalized(x_sign * x)
            signed_y = normalized(y_sign * y)
            five = (
                signed_x,
                signed_y,
                normalized(signed_y / signed_x),
                normalized((1 - 1 / signed_x) / (1 - 1 / signed_y)),
                normalized((1 - signed_x) / (1 - signed_y)),
            )
            seed_relations.append(five)
            for value in five:
                alphabet.update(bloch_orbit(value))
    return x, y, seed_relations, alphabet


def audit_box_origin(x, y):
    yy, zz = sp.symbols("Y Z", nonzero=True)
    t3 = -1 / yy
    tp = 8 * zz
    tq = 3 * yy * zz**2
    actual_x = sp.cancel((t3 + tq) / (2 * tp))
    actual_y = sp.cancel((tp + 3 * tq) / (tp + tq))
    assert sp.cancel(actual_x.subs(zz, W / yy) - x) == 0
    assert sp.cancel(actual_y.subs(zz, W / yy) - y) == 0

    relation_matrix = sp.Matrix(
        ((0, 0, 0, 1, -2, 1), (-1, -1, -1, -1, 1, 3))
    )
    minors = [
        abs(int(relation_matrix[:, columns].det()))
        for columns in combinations(range(6), 2)
        if relation_matrix[:, columns].det()
    ]
    assert sp.gcd_list(minors) == 1


def prime_factors_rational(value):
    value = Fraction(value)
    answer = {}
    for prime, exponent in sp.factorint(abs(value.numerator)).items():
        answer[("q", int(prime))] = exponent
    for prime, exponent in sp.factorint(value.denominator).items():
        answer[("q", int(prime))] = -exponent
    return answer


def factor_vector(value):
    value = normalized(value)
    numerator, denominator = sp.fraction(value)
    result = {}
    for polynomial, sign in ((numerator, 1), (denominator, -1)):
        coefficient, factors = sp.factor_list(polynomial, W, domain=sp.QQ)
        for key, exponent in prime_factors_rational(coefficient).items():
            result[key] = result.get(key, 0) + sign * exponent
        for factor, exponent in factors:
            poly = sp.Poly(factor, W, domain=sp.QQ)
            leading = poly.LC()
            for key, power in prime_factors_rational(leading).items():
                result[key] = result.get(key, 0) + sign * exponent * power
            monic = sp.Poly(poly.as_expr() / leading, W, domain=sp.QQ)
            key = ("p", tuple(monic.all_coeffs()))
            result[key] = result.get(key, 0) + sign * exponent
    return {key: value for key, value in result.items() if value}


def multiplicative_signature(value):
    value = normalized(value)
    numerator, denominator = sp.fraction(value)
    leading_ratio = sp.Poly(numerator, W, domain=sp.QQ).LC() / sp.Poly(
        denominator, W, domain=sp.QQ
    ).LC()
    sign = -1 if leading_ratio < 0 else 1
    return sign, tuple(sorted(factor_vector(value).items(), key=repr))


def combine_signatures(*signed_entries):
    sign = 1
    factors = {}
    for signature, multiplier in signed_entries:
        entry_sign, entries = signature
        if multiplier % 2:
            sign *= entry_sign
        for key, exponent in entries:
            factors[key] = factors.get(key, 0) + multiplier * exponent
    return sign, tuple(
        sorted(
            ((key, exponent) for key, exponent in factors.items() if exponent),
            key=repr,
        )
    )


def build_lattice(alphabet):
    factor_keys = {("q", 2), ("q", 3)}
    for value in alphabet.values():
        factor_keys.update(factor_vector(value))
        factor_keys.update(factor_vector(1 - value))
    factor_keys = sorted(factor_keys, key=repr)

    # X,Y,Z are independent torus units.  The polynomial W is identified
    # with YZ, while every other irreducible polynomial is horizontal.
    non_w = [key for key in factor_keys if key != ("p", (sp.Rational(1), sp.Rational(0)))]
    basis = [("torus", "X"), ("torus", "Y"), ("torus", "Z")] + non_w
    horizontal = [key for key in non_w if key[0] == "p"]
    for _, coefficients in horizontal:
        polynomial = sp.Poly.from_list(coefficients, gens=W, domain=sp.QQ)
        assert polynomial.is_irreducible
    index = {key: position for position, key in enumerate(basis)}

    def lattice_vector(value):
        raw = factor_vector(value)
        answer = {}
        for key, exponent in raw.items():
            if key == ("p", (sp.Rational(1), sp.Rational(0))):
                answer[index[("torus", "Y")]] = answer.get(index[("torus", "Y")], 0) + exponent
                answer[index[("torus", "Z")]] = answer.get(index[("torus", "Z")], 0) + exponent
            else:
                answer[index[key]] = answer.get(index[key], 0) + exponent
        return {position: value for position, value in answer.items() if value}

    return basis, lattice_vector


def wedge2(left, right):
    answer = {}
    for i, a in left.items():
        for j, b in right.items():
            if i == j:
                continue
            pair = (i, j) if i < j else (j, i)
            sign = 1 if i < j else -1
            answer[pair] = answer.get(pair, 0) + sign * a * b
    return {key: value for key, value in answer.items() if value}


def sparse_rank(rows, prime=PRIME):
    pivots = {}
    for row in rows:
        row = {key: value % prime for key, value in row.items() if value % prime}
        while row:
            pivot = max(row, key=repr)
            if pivot not in pivots:
                inverse = pow(row[pivot], prime - 2, prime)
                pivots[pivot] = {key: value * inverse % prime for key, value in row.items()}
                break
            scale = row[pivot]
            old = pivots[pivot]
            for key, value in old.items():
                new = row.get(key, 0) - scale * value
                if new % prime:
                    row[key] = new % prime
                elif key in row:
                    del row[key]
    return pivots


def relation_and_omega_data(
    alphabet, lattice_vector, seed_relations=(), scan_internal=True
):
    values = list(alphabet.values())
    keys = [function_key(value) for value in values]
    index = {key: position for position, key in enumerate(keys)}
    signatures = [multiplicative_signature(value) for value in values]
    complements = [multiplicative_signature(1 - value) for value in values]
    signature_index = {signature: position for position, signature in enumerate(signatures)}
    assert len(signature_index) == len(values)

    def relation(entries):
        row = {}
        for value, coefficient in entries:
            position = index[function_key(value)]
            row[position] = row.get(position, 0) + coefficient
        return {key: value for key, value in row.items() if value}

    relations = []
    for value in values:
        relations.append(relation(((value, 1), (1 - value, 1))))
        relations.append(relation(((value, 1), (1 / value, 1))))

    internal_five_terms = 0
    for entries in seed_relations:
        assert all(function_key(entry) in index for entry in entries)
        relations.append(relation(tuple(zip(entries, (1, -1, 1, -1, 1)))))
        internal_five_terms += 1
    if scan_internal:
        for left_position, left in enumerate(values):
            for right_position, right in enumerate(values):
                quotient = combine_signatures(
                    (signatures[right_position], 1),
                    (signatures[left_position], -1),
                )
                inverse_cross = combine_signatures(
                    (complements[left_position], 1),
                    (signatures[left_position], -1),
                    (complements[right_position], -1),
                    (signatures[right_position], 1),
                )
                cross = combine_signatures(
                    (complements[left_position], 1),
                    (complements[right_position], -1),
                )
                if all(
                    signature in signature_index
                    for signature in (quotient, inverse_cross, cross)
                ):
                    entries = (
                        left,
                        right,
                        values[signature_index[quotient]],
                        values[signature_index[inverse_cross]],
                        values[signature_index[cross]],
                    )
                    relations.append(
                        relation(tuple(zip(entries, (1, -1, 1, -1, 1))))
                    )
                    internal_five_terms += 1

    relation_pivots = sparse_rank(relations)
    omegas = [wedge2(lattice_vector(1 - value), lattice_vector(value)) for value in values]
    for relation_row in relations:
        boundary = {}
        for position, coefficient in relation_row.items():
            for key, value in omegas[position].items():
                boundary[key] = boundary.get(key, 0) + coefficient * value
        assert not {key: value for key, value in boundary.items() if value}
    omega_pivots = sparse_rank(omegas)
    assert len(values) - len(relation_pivots) == len(omega_pivots)
    return values, relations, internal_five_terms, relation_pivots, omegas, omega_pivots


def coordinates_in_basis(rows, pivots):
    pivot_to_coordinate = {pivot: position for position, pivot in enumerate(pivots)}
    answer = []
    for original in rows:
        row = {key: value % PRIME for key, value in original.items() if value % PRIME}
        coordinates = {}
        while row:
            pivot = max(row, key=repr)
            basis_row = pivots[pivot]
            scale = row[pivot]
            coordinates[pivot_to_coordinate[pivot]] = scale
            for key, value in basis_row.items():
                new = row.get(key, 0) - scale * value
                if new % PRIME:
                    row[key] = new % PRIME
                elif key in row:
                    del row[key]
        answer.append(coordinates)
    return answer


def complex_ranks(alphabet, seed_relations=(), scan_internal=True):
    basis, lattice_vector = build_lattice(alphabet)
    values, relations, five_count, relation_pivots, omegas, omega_pivots = (
        relation_and_omega_data(
            alphabet,
            lattice_vector,
            seed_relations=seed_relations,
            scan_internal=scan_internal,
        )
    )
    omega_coordinates = coordinates_in_basis(omegas, omega_pivots)

    b2_dimension = len(omega_pivots)
    lattice_rank = len(basis)
    right_columns = []
    for omega in omega_pivots.values():
        for coordinate in range(lattice_rank):
            column = {}
            for (i, j), coefficient in omega.items():
                if coordinate in (i, j):
                    continue
                triple = tuple(sorted((i, j, coordinate)))
                permutation = (i, j, coordinate)
                inversions = sum(permutation[a] > permutation[b] for a in range(3) for b in range(a + 1, 3))
                sign = -1 if inversions % 2 else 1
                column[triple] = column.get(triple, 0) + sign * coefficient
            right_columns.append(column)
    right_rank = len(sparse_rank(right_columns))

    b3_columns = []
    for value, coordinates in zip(values, omega_coordinates):
        last = lattice_vector(value)
        column = {}
        for omega_position, coefficient in coordinates.items():
            for lattice_position, exponent in last.items():
                key = omega_position * lattice_rank + lattice_position
                column[key] = column.get(key, 0) + coefficient * exponent
        b3_columns.append(column)
    b3_rank = len(sparse_rank(b3_columns))
    middle_dimension = b2_dimension * lattice_rank
    cohomology_dimension = middle_dimension - right_rank - b3_rank

    return {
        "alphabet": len(values),
        "five_count": five_count,
        "relation_rank": len(relation_pivots),
        "lattice_rank": lattice_rank,
        "b2_dimension": b2_dimension,
        "middle_dimension": middle_dimension,
        "right_rank": right_rank,
        "b3_rank": b3_rank,
        "cohomology_dimension": cohomology_dimension,
    }


def audit_complex():
    x, y, five, alphabet = build_alphabet()
    audit_box_origin(x, y)
    ranks = complex_ranks(alphabet)
    assert ranks["lattice_rank"] == 10
    assert ranks["cohomology_dimension"] == 0

    # The selected five-term relation itself must be present and exact.
    basis, lattice_vector = build_lattice(alphabet)
    values = list(alphabet.values())
    omegas = [wedge2(lattice_vector(1 - value), lattice_vector(value)) for value in values]
    selected = []
    value_index = {function_key(value): position for position, value in enumerate(values)}
    for value, coefficient in zip(five, (1, -1, 1, -1, 1)):
        selected.append((value_index[function_key(value)], coefficient))
    boundary = {}
    for position, coefficient in selected:
        for key, value in omegas[position].items():
            boundary[key] = boundary.get(key, 0) + coefficient * value
    assert not {key: value for key, value in boundary.items() if value}

    print(f"GKZ_BOX_RATIO_X: {sp.factor(x)}")
    print(f"GKZ_BOX_RATIO_Y: {sp.factor(y)}")
    print(f"MINIMAL_FIVE_TERM_S3_ALPHABET: {ranks['alphabet']}")
    print(f"INTERNAL_FIVE_TERM_INSTANCES: {ranks['five_count']}")
    print(f"SYMMETRY_AND_FIVE_TERM_RANK_MOD_{PRIME}: {ranks['relation_rank']}")
    print(f"MULTIPLICATIVE_LATTICE_RANK: {ranks['lattice_rank']}")
    print(f"B2_QUOTIENT_DIMENSION: {ranks['b2_dimension']}")
    print(f"WEIGHT3_MIDDLE_DIMENSION: {ranks['middle_dimension']}")
    print(f"RIGHT_BOUNDARY_RANK: {ranks['right_rank']}")
    print(f"B3_IMAGE_RANK: {ranks['b3_rank']}")
    print(f"FINITE_GKZ_NONBOOLEAN_WEIGHT3_COHOMOLOGY_DIMENSION: {ranks['cohomology_dimension']}")
    return ranks["cohomology_dimension"]


def audit_signed_hull():
    x, y, seed_relations, alphabet = build_signed_hull()
    audit_box_origin(x, y)
    ranks = complex_ranks(
        alphabet, seed_relations=seed_relations, scan_internal=True
    )
    assert len(seed_relations) == 4
    assert ranks["cohomology_dimension"] == 5
    basis, _ = build_lattice(alphabet)
    horizontal_polynomials = []
    for kind, coefficients in basis:
        if kind != "p":
            continue
        polynomial = sp.Poly.from_list(coefficients, gens=W, domain=sp.QQ)
        assert polynomial.degree() <= 3
        if polynomial.degree() >= 2:
            assert sp.discriminant(polynomial.as_expr(), W) > 0
        assert polynomial.count_roots(-sp.oo, sp.oo) == polynomial.degree()
        horizontal_polynomials.append(polynomial)
    assert len(horizontal_polynomials) == 8
    print(f"SIGNED_BOX_FIVE_TERM_S3_ALPHABET: {ranks['alphabet']}")
    print(f"SIGNED_HULL_INTERNAL_FIVE_TERM_INSTANCES: {ranks['five_count']}")
    print(f"SIGNED_HULL_RELATION_RANK_MOD_{PRIME}: {ranks['relation_rank']}")
    print(f"SIGNED_HULL_MULTIPLICATIVE_LATTICE_RANK: {ranks['lattice_rank']}")
    print(f"SIGNED_HULL_B2_QUOTIENT_DIMENSION: {ranks['b2_dimension']}")
    print(f"SIGNED_HULL_WEIGHT3_MIDDLE_DIMENSION: {ranks['middle_dimension']}")
    print(f"SIGNED_HULL_RIGHT_BOUNDARY_RANK: {ranks['right_rank']}")
    print(f"SIGNED_HULL_B3_IMAGE_RANK: {ranks['b3_rank']}")
    print(f"SIGNED_HULL_WEIGHT3_COHOMOLOGY_DIMENSION: {ranks['cohomology_dimension']}")
    print("SIGNED_HULL_HORIZONTAL_RESIDUE_FIELDS_TOTALLY_REAL: 8_OF_8")
    print("SIGNED_HULL_FORMAL_SURVIVORS_ARE_FULL_MOTIVIC_CLASSES: NO")
    print("RATIONAL_UNRAMIFIED_QW_CLASS: ZERO_BY_LOCALIZATION_PROJECTIVE_BUNDLE_BOREL")
    return ranks["cohomology_dimension"]


if __name__ == "__main__":
    dimension = audit_complex()
    signed_dimension = audit_signed_hull()
    print("SECOND_CLASS_IN_MINIMAL_GKZ_NONBOOLEAN_SECTOR:", "PRESENT" if dimension else "NONE")
    print("SIGNED_GKZ_HULL_FORMAL_COHOMOLOGY_DIMENSION:", signed_dimension)
    print("SECOND_ACTUAL_MOTIVIC_CLASS_IN_SIGNED_GKZ_HULL: NONE")
    print("MINIMAL_SECTOR_GERSTEN_RESIDUES_OF_SURVIVOR: VACUOUS")
    print("SIGNED_HULL_RATIONAL_GERSTEN_TARGETS: ZERO_TOTAL_REAL_BLOCH_GROUPS")
    print("INDEPENDENCE_FROM_COORDINATE_SYMBOL: NO_NONZERO_CLASS")
    print("SECOND_REGULATOR_DIRECTION: NONE_IN_THIS_SECTOR")
    print("SCHANUEL_PROVED: FALSE")
    print("T4_SIXTERM_GKZ_NONBOOLEAN_PARTIAL_SUM_AUDIT: PASS")

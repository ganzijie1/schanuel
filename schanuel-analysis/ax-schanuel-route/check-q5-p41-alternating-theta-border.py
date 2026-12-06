"""Test artificial and geometric alternating borders at p=41.

The missing C_20 character in the Round21 left kernel is (-1)^c.  This
checker compares the artificially truncated character column with (i) its
first genuine Tate divided component and (ii) packet-involution trace
columns from the two vertical sheets.
"""

from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

import sympy as sp


HERE = Path(__file__).resolve().parent
PRIME = 41
SIZE = 24
PERIOD = 20
LEFT_KERNEL = [
    16, 26, 37, 28, 24, 7, 35, 38, 23, 20, 26, 7,
    8, 23, 2, 1, 3, 32, 11, 3, 34, 18, 38, 1,
]


def load_module(name, filename):
    spec = spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def pairing(left, column, prime=PRIME):
    return sum(a * int(b) for a, b in zip(left, column)) % prime


def remove_column(rows, removed):
    return [row[:removed] + row[removed + 1:] for row in rows]


def border_minor_valuations(bockstein, column, smith):
    bordered = [
        row + [sp.Integer(column[index])]
        for index, row in enumerate(bockstein)
    ]
    return [
        sum(
            smith.smith_valuations(
                remove_column(bordered, deleted), PRIME
            )
        )
        for deleted in range(SIZE + 1)
    ]


def newton_sums(polynomial, count):
    polynomial = polynomial.monic()
    degree = polynomial.degree()
    coefficients = polynomial.all_coeffs()[1:]
    sums = [sp.Integer(degree)]
    for exponent in range(1, count):
        total = 0
        for index in range(1, min(exponent, degree) + 1):
            if index == exponent and exponent <= degree:
                total += exponent * coefficients[index - 1]
            else:
                total += coefficients[index - 1] * sums[exponent - index]
        sums.append(sp.cancel(-total))
    return sums


def valuation(value, prime=PRIME):
    numerator, denominator = map(int, sp.fraction(value))
    if numerator == 0:
        return None
    result = 0
    while numerator % prime == 0:
        numerator //= prime
        result += 1
    while denominator % prime == 0:
        denominator //= prime
        result -= 1
    return result


def main():
    base = load_module("division_rank", "check-primitive-eisenstein-division-rank.py")
    smith = load_module("higher_smith", "check-q5-higher-bockstein-smith.py")
    packets = [
        base.packet_polynomial(5, torsion_x)
        for torsion_x in base.TWO_TORSION_X
    ]
    values = base.eisenstein_polynomials(92)
    raw = base.coefficient_matrix(
        packets[0] * packets[2], 48, SIZE, values
    ).tolist()
    bockstein = raw[:PERIOD] + [
        [
            sp.cancel((raw[residue + PERIOD][column] - 8 * raw[residue][column])
                      / PRIME)
            for column in range(SIZE)
        ]
        for residue in range(SIZE - PERIOD)
    ]
    reduced = [
        [smith.rational_mod(value, PRIME) for value in row]
        for row in bockstein
    ]
    assert all(
        sum(LEFT_KERNEL[row] * reduced[row][column] for row in range(SIZE))
        % PRIME == 0
        for column in range(SIZE)
    )

    alternating = [1 if residue % 2 == 0 else -1 for residue in range(PERIOD)]
    artificial = alternating + [0] * (SIZE - PERIOD)
    assert pairing(LEFT_KERNEL, artificial) == 0
    artificial_minors = border_minor_valuations(bockstein, artificial, smith)
    assert artificial_minors == [1, 1, 1, 1, 2] + [1] * 20
    assert min(artificial_minors) == 1

    # The Tate frequency m=9 satisfies m^6=-1 mod 41.  Its h=0 part is the
    # alternating character, but its first divided moment is nonzero.
    frequency = 9
    assert pow(frequency, 6, PRIME) == PRIME - 1
    fermat_quotient = (
        (pow(frequency, 120, PRIME**2) - 1) // PRIME
    ) % PRIME
    assert fermat_quotient == 3
    tate_column = alternating + [
        fermat_quotient * alternating[residue]
        for residue in range(SIZE - PERIOD)
    ]
    assert pairing(LEFT_KERNEL, tate_column) == 36
    tate_minors = border_minor_valuations(bockstein, tate_column, smith)
    assert tate_minors == [0] * 6 + [1] + [0] * 17 + [1]
    assert min(tate_minors) == 0

    # Translation by the horizontal two-torsion point exchanges vertical
    # packets 0 and 2.  In short coordinates it is this Mobius involution.
    x = base.x
    involution = (30 * x + 29) / (36 * x - 30)
    transformed = sp.cancel(
        (36 * x - 30) ** 12
        * packets[2].as_expr().subs(x, involution)
    )
    transformed_numerator = sp.Poly(
        sp.fraction(transformed)[0], x, domain=sp.QQ
    )
    assert transformed_numerator.rem(packets[0]).is_zero

    trace_zero = newton_sums(packets[0], SIZE)
    trace_two = newton_sums(packets[2], SIZE)
    antisymmetric_functional = [
        sp.cancel(left - right) for left, right in zip(trace_zero, trace_two)
    ]
    symmetric_functional = [
        sp.cancel(left + right) for left, right in zip(trace_zero, trace_two)
    ]
    antisymmetric_column = [
        sum(row[column] * antisymmetric_functional[column]
            for column in range(SIZE))
        for row in bockstein
    ]
    symmetric_column = [
        sum(row[column] * symmetric_functional[column]
            for column in range(SIZE))
        for row in bockstein
    ]
    antisymmetric_mod = [smith.rational_mod(value, PRIME)
                         for value in antisymmetric_column]
    symmetric_mod = [smith.rational_mod(value, PRIME)
                     for value in symmetric_column]
    assert pairing(LEFT_KERNEL, antisymmetric_mod) == 0
    assert pairing(LEFT_KERNEL, symmetric_mod) == 0

    # F=B*v is an old-column combination.  Its replacement determinants are
    # v_j det(B); v_0=0 and all other antisymmetric trace coefficients are
    # p-adic units.  Therefore its maximal-minor Fitting valuation stays one.
    functional_valuations = [valuation(value) for value in antisymmetric_functional]
    assert functional_valuations == [None] + [0] * 23
    packet_border_minor_valuations = [None] + [1] * 24

    print(f"artificial F_alt pairing = 0; minor valuations={artificial_minors}")
    print(
        f"Tate m=9: q_41(9^120)={fermat_quotient}, pairing=36; "
        f"minor valuations={tate_minors}"
    )
    print(f"packet anti-trace column mod 41={antisymmetric_mod}")
    print(f"packet symmetric column mod 41={symmetric_mod}")
    print(
        "packet parity pairings are both zero; anti-trace exact minor "
        f"valuations={packet_border_minor_valuations} (None means zero minor)"
    )
    print(
        "Conclusion: the truncated character and internal packet columns retain "
        "the factor, but the complete Tate divided column restores a unit minor."
    )


if __name__ == "__main__":
    main()

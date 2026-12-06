"""A clean mod-p rank certificate for one Q=7 primitive packet pair.

The prime 293 is larger than the largest weight (288), so the factorial
row scalars relating R_m=L^m(x) to the divided-power polynomials are units.
Only sheets 0 and 1 and first weight K=6 are checked, keeping this script
small enough to run routinely.
"""

import importlib.util
from pathlib import Path

import sympy as sp


PRIME = 293
LEVEL = 7
FIRST_WEIGHT = 6
SHEETS = (0, 1)

base_path = Path(__file__).with_name(
    "check-primitive-eisenstein-division-rank.py"
)
spec = importlib.util.spec_from_file_location("division_rank_base", base_path)
base = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(base)

x = base.x


def rational_poly_mod(expr, prime):
    """Map a QQ polynomial coefficientwise to GF(prime)."""
    polynomial = sp.Poly(expr, x, domain=sp.QQ)
    coefficients = {}
    for monomial, coefficient in polynomial.terms():
        numerator, denominator = sp.fraction(coefficient)
        coefficients[monomial] = (
            int(numerator) % prime
            * pow(int(denominator) % prime, -1, prime)
            % prime
        )
    return sp.Poly.from_dict(coefficients, x, modulus=prime)


def packet_mod_prime(phi_q, psi_q, torsion_x, prime):
    """Extract F from phi_q-T*psi_q^2=c*(x-T)*F^2 over GF(prime)."""
    numerator = rational_poly_mod(phi_q - torsion_x * psi_q**2, prime)
    torsion_mod = (
        int(sp.numer(torsion_x)) % prime
        * pow(int(sp.denom(torsion_x)) % prime, -1, prime)
        % prime
    )
    square = numerator.exquo(sp.Poly(x - torsion_mod, x, modulus=prime)).monic()
    factors = square.sqf_list()[1]
    assert len(factors) == 1 and factors[0][1] == 2
    packet = factors[0][0].monic()
    assert packet.degree() == (LEVEL * LEVEL - 1) // 2
    assert (packet * packet).monic() == square
    return packet


def raised_mod_prime(polynomial, prime):
    inv2 = pow(2, -1, prime)
    g2 = 7 * pow(3, -1, prime) % prime
    g3 = 10 * pow(27, -1, prime) % prime
    cubic = sp.Poly(4 * x**3 - g2 * x - g3, x, modulus=prime)
    quadratic = sp.Poly(6 * x**2 - g2 * inv2, x, modulus=prime)
    return cubic * polynomial.diff().diff() + quadratic * polynomial.diff()


def determinant_mod_prime(rows, prime):
    rows = [[int(entry) % prime for entry in row] for row in rows]
    determinant = 1
    for column in range(len(rows)):
        pivot = next(
            (row for row in range(column, len(rows)) if rows[row][column]),
            None,
        )
        if pivot is None:
            return 0
        if pivot != column:
            rows[column], rows[pivot] = rows[pivot], rows[column]
            determinant = -determinant
        pivot_value = rows[column][column]
        determinant = determinant * pivot_value % prime
        inverse = pow(pivot_value, -1, prime)
        for row in range(column + 1, len(rows)):
            multiplier = rows[row][column] * inverse % prime
            if multiplier:
                for entry in range(column, len(rows)):
                    rows[row][entry] = (
                        rows[row][entry] - multiplier * rows[column][entry]
                    ) % prime
    return determinant % prime


def main():
    psi_q = base.division_polynomial(LEVEL)
    phi_q = base.reduce_y(
        x * psi_q**2
        - base.division_polynomial(LEVEL + 1)
        * base.division_polynomial(LEVEL - 1)
    )
    packets = [
        packet_mod_prime(phi_q, psi_q, torsion_x, PRIME)
        for torsion_x in base.TWO_TORSION_X
    ]
    modulus = packets[SHEETS[0]] * packets[SHEETS[1]]
    size = LEVEL * LEVEL - 1
    largest_weight = FIRST_WEIGHT + 6 * (size - 1)
    assert PRIME > largest_weight

    wanted_indices = {
        (FIRST_WEIGHT + 6 * row) // 2 - 1: row for row in range(size)
    }
    rows = [None] * size
    value = sp.Poly(x, x, modulus=PRIME)
    for index in range(max(wanted_indices) + 1):
        if index in wanted_indices:
            remainder = value.rem(modulus)
            rows[wanted_indices[index]] = [
                remainder.nth(power) for power in range(size)
            ]
        if index != max(wanted_indices):
            value = raised_mod_prime(value, PRIME)

    determinant = determinant_mod_prime(rows, PRIME)
    assert determinant != 0
    print(
        f"Q={LEVEL}, sheets={SHEETS[0]}{SHEETS[1]}, K={FIRST_WEIGHT}, "
        f"dimension={size}, max_weight={largest_weight}, "
        f"det mod {PRIME}={determinant}"
    )


if __name__ == "__main__":
    main()

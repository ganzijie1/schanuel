"""Exact checks for the arithmetic long-imaginary-orbit propagation audit."""

from fractions import Fraction

import sympy as sp


def check_selected_exponents():
    t0 = Fraction(6, 5)
    t1 = Fraction(3, 5)
    s0 = Fraction(32, 25)
    s1 = Fraction(33, 50)
    u = Fraction(27, 20)

    assert max(Fraction(1), t0, 2 * t1) < min(s0, 2 * s1)
    assert max(s0, s1 + t1) < u < (1 + t0 + t1) / 2
    assert s1 < t0 < u < t0 + t1
    assert t0 + t1 == Fraction(9, 5)
    assert u - t0 == Fraction(3, 20)
    assert t0 - s1 == Fraction(27, 50)
    return t0, t1, s0, s1, u


def check_chamber_implication_on_rational_grid():
    # Exact exhaustive regression over a fine bounded rational grid.  The
    # proof in the audit is symbolic; this scan guards inequality directions.
    den = 10
    admissible = 0
    for t0n in range(1, 21):
        for t1n in range(1, 16):
            for s0n in range(1, 26):
                for s1n in range(1, 21):
                    t0 = Fraction(t0n, den)
                    t1 = Fraction(t1n, den)
                    s0 = Fraction(s0n, den)
                    s1 = Fraction(s1n, den)
                    lower1 = max(Fraction(1), t0, 2 * t1)
                    if not lower1 < min(s0, 2 * s1):
                        continue
                    upper = (1 + t0 + t1) / 2
                    # Existence of u is equivalent to this strict inequality.
                    lower2 = max(s0, s1 + t1)
                    if not lower2 < upper:
                        continue
                    admissible += 1
                    u = (lower2 + upper) / 2
                    assert t0 + t1 > 1
                    assert s1 < t0
                    assert u < t0 + t1
    assert admissible > 0


def check_period_cell_identity():
    z0, phi = sp.symbols("z0 phi")
    ell = sp.symbols("ell")
    two_pi_i = sp.symbols("tau", nonzero=True)

    for a_degree, b_degree in [(2, 2), (3, 2), (4, 3)]:
        coeffs = {
            (i, j): sp.Symbol(f"c_{i}_{j}")
            for i in range(a_degree + 1)
            for j in range(b_degree + 1)
        }
        phases = [sp.Symbol(f"e_{j}") for j in range(b_degree + 1)]
        cell_value = sum(
            coeffs[i, j]
            * (z0 + phi + two_pi_i * ell) ** i
            * phases[j]
            for i in range(a_degree + 1)
            for j in range(b_degree + 1)
        )
        assert sp.Poly(sp.expand(cell_value), ell).degree() == a_degree

        # A+1 cell evaluations are independent on degree <= A polynomials.
        nodes = list(range(-(a_degree // 2), -(a_degree // 2) + a_degree + 1))
        vandermonde = sp.Matrix(
            [[sp.Integer(node) ** power for power in range(a_degree + 1)] for node in nodes]
        )
        assert vandermonde.rank() == a_degree + 1
        assert vandermonde.det() != 0

        # Any A observed cells leave a nonzero degree-A null polynomial.
        short_nodes = nodes[:-1]
        null_poly = sp.prod(ell - node for node in short_nodes)
        assert sp.degree(null_poly, ell) == a_degree
        assert all(sp.expand(null_poly).subs(ell, node) == 0 for node in short_nodes)
        assert sp.expand(null_poly).subs(ell, nodes[-1]) != 0


def check_height_ceiling():
    # On the imaginary orbit the logarithmic ceiling has terms
    # N, A log A, and B; powers are therefore max(1,t0,t1)=t0.
    t0 = Fraction(6, 5)
    t1 = Fraction(3, 5)
    u = Fraction(27, 20)
    ceiling_power = max(Fraction(1), t0, t1)
    assert ceiling_power == t0
    assert ceiling_power < u

    # Generic confluent continuation remains supercritical.
    confluent_power = t0 + t1
    assert confluent_power == Fraction(9, 5)
    assert confluent_power > u


def main():
    exponents = check_selected_exponents()
    check_chamber_implication_on_rational_grid()
    check_period_cell_identity()
    check_height_ceiling()
    print("T4_ARITHMETIC_LONG_IMAGINARY_ORBIT_PROPAGATION=PASS")
    print("T0=%s T1=%s S0=%s S1=%s U=%s" % exponents)
    print("PERIOD_CELL_DEGREE=A")
    print("ROY_CHAMBER_FORCES_S1_LT_T0=TRUE")
    print("UNSIGNED_HEIGHT_CEILING_EXPONENT=6/5")
    print("GENERIC_CONFLUENT_LOSS_EXPONENT=9/5")
    print("ALL_PHASE_ARITHMETIC_PERIOD_CELL_OBSERVABILITY=FALSE_AS_STATED")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()

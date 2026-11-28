"""Exact checks for the phase-cell Hankel/DFT observability audit."""

from fractions import Fraction
from math import factorial

import sympy as sp


def check_flattening_and_full_rank():
    # Exact distinct-node examples.  The general determinant check below
    # then applies in particular to the distinct roots of unity when M>B.
    for degree, modes in [(1, 2), (2, 2), (1, 3)]:
        multiplicity = degree + 1
        mode_count = modes + 1
        rank = multiplicity * mode_count
        modulus = rank + 2  # M>B and enough distinct phase points.
        roots = [sp.Integer(j + 1) for j in range(mode_count)]
        matrix = sp.Matrix(
            [
                [
                    sp.Integer(k) ** i * roots[j] ** k
                    for j in range(mode_count)
                    for i in range(multiplicity)
                ]
                for k in range(rank)
            ]
        )
        assert matrix.det() != 0

        cells = 3
        flattened = [(a, n, a + modulus * n) for n in range(cells) for a in range(modulus)]
        assert [item[2] for item in flattened] == list(range(modulus * cells))


def recurrence_coefficients(roots, multiplicity):
    x = sp.symbols("x")
    polynomial = sp.Integer(1)
    for root in roots:
        polynomial *= (x - root) ** multiplicity
    return sp.Poly(sp.expand(polynomial), x).all_coeffs()


def check_recurrence_and_hankel_rank():
    # Rational roots make all recurrence and Hankel checks exact.  Root of
    # unity is needed for periodicity, not for the generic rank statement.
    roots = [sp.Integer(1), sp.Integer(2), sp.Integer(4)]
    multiplicity = 3
    rank = len(roots) * multiplicity
    k = sp.symbols("k", integer=True, nonnegative=True)
    coefficients = [sp.Integer(2 + j + i) for j in range(len(roots)) for i in range(multiplicity)]

    def sequence(index):
        return sp.expand(
            sum(
                coefficients[j * multiplicity + i]
                * sp.Integer(index) ** i
                * roots[j] ** index
                for j in range(len(roots))
                for i in range(multiplicity)
            )
        )

    characteristic = recurrence_coefficients(roots, multiplicity)
    # all_coeffs is descending: chi(E)s=0.
    for start in range(5):
        total = sum(
            characteristic[pos] * sequence(start + rank - pos)
            for pos in range(rank + 1)
        )
        assert sp.expand(total) == 0

    hankel = sp.Matrix([[sequence(a + b) for b in range(rank)] for a in range(rank)])
    assert hankel.det() != 0
    assert hankel.rank() == rank


def check_fixed_z_dft_and_sheared_leakage():
    modulus = 7
    modes = 3
    omega = sp.exp(2 * sp.pi * sp.I / modulus)
    p = [sp.Integer(2 * j + 1) for j in range(modes + 1)]
    fixed = [sum(3**j * p[j] * omega ** (a * j) for j in range(modes + 1)) for a in range(modulus)]
    for target in range(modes + 1):
        transformed = sum(omega ** (-a * target) * fixed[a] for a in range(modulus)) / modulus
        assert abs(complex(sp.N(transformed - 3**target * p[target], 40))) < 1e-30

    # A first Z-jet already leaks from spectral mode j into every different
    # DFT output k: sum a*omega^(a(j-k)) is nonzero.
    for difference in range(1, modulus):
        leakage = sum(a * omega ** (a * difference) for a in range(modulus))
        assert abs(complex(sp.N(leakage, 40))) > 1e-20


def check_confluent_determinant():
    scale = sp.symbols("scale", nonzero=True)
    for multiplicity, mode_count in [(2, 2), (3, 2), (2, 3)]:
        roots = sp.symbols(f"l0:{mode_count}", nonzero=True)
        rank = multiplicity * mode_count
        matrix = sp.Matrix(
            [
                [
                    scale**i * sp.Integer(k) ** i * roots[j] ** k
                    for j in range(mode_count)
                    for i in range(multiplicity)
                ]
                for k in range(rank)
            ]
        )
        expected = scale ** (mode_count * multiplicity * (multiplicity - 1) // 2)
        for root in roots:
            expected *= root ** (multiplicity * (multiplicity - 1) // 2)
        for i in range(multiplicity):
            expected *= factorial(i) ** mode_count
        for j in range(mode_count):
            for ell in range(j + 1, mode_count):
                expected *= (roots[ell] - roots[j]) ** (multiplicity**2)
        assert sp.factor(matrix.det() - expected) == 0


def check_target_specific_exponential_spline():
    s, t = sp.symbols("s t")
    for degree, modes in [(1, 1), (2, 1), (1, 2), (2, 2)]:
        multiplicity = degree + 1
        rank = multiplicity * (modes + 1)
        laplace = sp.prod((s - j) ** (-multiplicity) for j in range(modes + 1))
        polynomials = []
        for j in range(modes + 1):
            regular = sp.cancel((s - j) ** multiplicity * laplace)
            polynomial = sp.Integer(0)
            for pole_order in range(1, multiplicity + 1):
                derivative_order = multiplicity - pole_order
                coefficient = sp.diff(regular, s, derivative_order).subs(s, j) / factorial(derivative_order)
                polynomial += coefficient * t ** (pole_order - 1) / factorial(pole_order - 1)
            polynomials.append(sp.expand(polynomial))

        spline = sum(polynomials[j] * sp.exp(j * t) for j in range(modes + 1))
        for order in range(rank - 1):
            assert sp.simplify(sp.diff(spline, t, order).subs(t, 0)) == 0
        assert sp.simplify(sp.diff(spline, t, rank - 1).subs(t, 0)) == 1

        endpoint_constant = abs(polynomials[modes].subs(t, 0))
        lower_bound = sp.Rational(1, factorial(modes) ** multiplicity)
        assert endpoint_constant >= lower_bound


def check_exponent_ledger():
    t0 = Fraction(6, 5)
    t1 = Fraction(3, 5)
    s1 = Fraction(33, 50)
    u = Fraction(27, 20)
    recurrence_rank = t0 + t1
    phase_count = recurrence_rank - s1
    assert recurrence_rank == Fraction(9, 5)
    assert phase_count == Fraction(57, 50)
    assert phase_count > t1
    assert phase_count > s1
    assert recurrence_rank > u
    assert t0 > s1  # A/r tends to infinity, so log(A/r) is positive.
    assert t1 + s1 == Fraction(63, 50)
    assert t1 + s1 < recurrence_rank
    assert t0 - s1 == Fraction(27, 50)


def check_report_anchors():
    from pathlib import Path

    report = Path(__file__).resolve().parents[1] / "T4-PHASE-CELL-HANKEL-DFT-OBSERVABILITY-AUDIT.md"
    text = report.read_text(encoding="utf-8")
    for anchor in [
        "PHASE_CELL_TABLE_IS_ONE_DFLOW_SEQUENCE:              TRUE",
        "GENERIC_HANKEL_AND_RECURRENCE_RANK:                  (A+1)(B+1)",
        "MINIMUM_PHASE_EXPONENT_AT_CURRENT_R:                 57/50",
        "SHEARED_DFLOW_DFT_DIAGONALIZES_W_SPECTRUM:           FALSE",
        "MINIMAL_SQUARE_INVERSE_LOSS_EXPONENT:                9/5",
        "TARGET_SPECIFIC_ANALYTIC_NEAR_KERNEL_EXPONENT:        9/5",
        "ARITHMETIC_RESTRICTED_OVERSAMPLED_FRAME:              OPEN",
        "SCHANUEL_PROVED:                                     FALSE",
    ]:
        assert anchor in text


def main():
    check_flattening_and_full_rank()
    check_recurrence_and_hankel_rank()
    check_fixed_z_dft_and_sheared_leakage()
    check_confluent_determinant()
    check_target_specific_exponential_spline()
    check_exponent_ledger()
    check_report_anchors()
    print("T4_PHASE_CELL_HANKEL_DFT_OBSERVABILITY=PASS")
    print("PHASE_CELL_SEQUENCE_RANK=(A+1)(B+1)")
    print("MINIMUM_PHASE_EXPONENT=57/50")
    print("FIXED_Z_DFT=DIAGONAL")
    print("SHEARED_DFLOW_DFT=CONFLUENT_LEAKAGE")
    print("MINIMAL_SQUARE_INVERSE_LOSS_EXPONENT=9/5")
    print("TARGET_SPECIFIC_ANALYTIC_NEAR_KERNEL_EXPONENT=9/5")
    print("ARITHMETIC_RESTRICTED_OVERSAMPLED_FRAME=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()

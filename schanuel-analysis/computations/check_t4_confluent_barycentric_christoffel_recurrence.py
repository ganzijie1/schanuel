"""Exact checks for the confluent barycentric/Christoffel recurrence audit."""

from math import factorial
from pathlib import Path
import sys

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_t4_commonroy_multilevel_period_return_frame import return_data  # noqa: E402
from check_t4_growing_level_top_smith_rankone import (  # noqa: E402
    origin_matrix,
    smith_factors,
    specialization_rows,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-CONFLUENT-BARYCENTRIC-CHRISTOFFEL-RECURRENCE-AUDIT.md"


def barycentric_kernel(A: int, B: int, T: int) -> sp.Matrix:
    """The residue basis x^s/prod_j(x-j)^(A+1), 0<=s<D-T."""
    x = sp.symbols("x")
    q = A + 1
    D = q * (B + 1)
    rows = []
    for power in range(D - T):
        row = []
        for node in range(B + 1):
            other = sp.prod(
                (x - neighbour) ** q
                for neighbour in range(B + 1)
                if neighbour != node
            )
            quotient = x**power / other
            for derivative in range(q):
                row.append(
                    sp.diff(quotient, x, A - derivative).subs(x, node)
                    / (factorial(derivative) * factorial(A - derivative))
                )
        rows.append(row)
    return sp.Matrix(rows)


def projector(A: int, B: int, T: int):
    origin = sp.Matrix(origin_matrix(A, B, T))
    delta = sp.factor((origin * origin.T).det())
    p = sp.simplify(sp.eye(origin.cols) - origin.T * (origin * origin.T).inv() * origin)
    return origin, delta, p


def check_residue_basis_and_exact_pairing() -> None:
    for A, B, T in ((1, 1, 2), (2, 2, 5), (3, 2, 6)):
        q = A + 1
        D = q * (B + 1)
        m = D - T
        kernel = barycentric_kernel(A, B, T)
        full = sp.Matrix(origin_matrix(A, B, D))
        pairing = sp.simplify(kernel * full.T)
        assert pairing[:, :T] == sp.zeros(m, T)
        assert kernel.rank() == m

        # 1/prod_j(1-jz)^q supplies the complete homogeneous coefficients.
        z = sp.symbols("z")
        # Multiply the q repeated-node geometric series only to the degree
        # actually needed; this avoids expensive symbolic rational series.
        coefficients = [sp.Integer(1)] + [sp.Integer(0)] * (2 * D - 1)
        for node in range(B + 1):
            for _repeat in range(q):
                nxt = [sp.Integer(0)] * (2 * D)
                for left in range(2 * D):
                    if coefficients[left] == 0:
                        continue
                    for right in range(2 * D - left):
                        nxt[left + right] += coefficients[left] * node**right
                coefficients = nxt
        homogeneous = coefficients
        for power in range(m):
            for degree in range(D):
                index = degree + power - D + 1
                expected = 0 if index < 0 else homogeneous[index]
                assert pairing[power, degree] == expected

        tail = pairing[:, T:]
        assert tail.det() == (-1) ** (m * (m - 1) // 2)


def check_fraction_free_projector_recurrence() -> None:
    for A, B, T in ((1, 2, 3), (2, 2, 4)):
        origin, delta, p = projector(A, B, T)
        origin_next, delta_next, p_next = projector(A, B, T + 1)
        new_row = origin_next.row(T)
        residual = sp.simplify(p * new_row.T)
        rho = sp.factor((new_row * residual)[0])
        assert sp.factor(delta * rho - delta_next) == 0

        p_tilde = delta * p
        p_next_tilde = delta_next * p_next
        integer_residual = sp.simplify(delta * residual)
        assert all(value.q == 1 for value in p_tilde)
        assert all(value.q == 1 for value in integer_residual)
        assert sp.simplify(
            delta * p_next_tilde
            - delta_next * p_tilde
            + integer_residual * integer_residual.T
        ) == sp.zeros(p.rows)

        for c in (3, 9):
            evaluation = sp.Matrix(specialization_rows(A, B, c))
            c_tilde = sp.simplify(evaluation * p_tilde * evaluation.T)
            c_next_tilde = sp.simplify(evaluation * p_next_tilde * evaluation.T)
            z = sp.simplify(evaluation * integer_residual)
            assert sp.simplify(
                delta * c_next_tilde - delta_next * c_tilde + z * z.T
            ) == sp.zeros(A + 1)


def check_hnf_transition_and_normalized_recurrence() -> None:
    # These cases are below the stable B>=T range as well, so no unjustified
    # replacement of the transition determinant by c-1 is made.
    for A, B, T in ((1, 2, 3), (2, 2, 4)):
        _origin, delta, p = projector(A, B, T)
        origin_next, delta_next, _p_next = projector(A, B, T + 1)
        new_row = origin_next.row(T)
        integer_residual = sp.simplify(delta * p * new_row.T)
        for c in (3, 9):
            evaluation = sp.Matrix(specialization_rows(A, B, c))
            z = sp.simplify(evaluation * integer_residual)
            _k, _raw, h, _primitive = return_data(A, B, T, c)
            _kn, _rawn, h_next, _primitive_next = return_data(A, B, T + 1, c)
            transition = sp.simplify(h.inv() * h_next)
            assert all(value.q == 1 for value in transition)
            assert h * transition == h_next

            evaluation = sp.Matrix(specialization_rows(A, B, c))
            c_tilde = sp.simplify(evaluation * (delta * p) * evaluation.T)
            _on, _dn, p_next = projector(A, B, T + 1)
            c_next_tilde = sp.simplify(evaluation * (delta_next * p_next) * evaluation.T)
            x = sp.simplify(h.adjugate() * c_tilde * h.adjugate().T)
            x_next = sp.simplify(
                h_next.adjugate() * c_next_tilde * h_next.adjugate().T
            )
            w = sp.simplify(h.adjugate() * z)
            rhs = sp.simplify(
                transition.adjugate()
                * (delta_next * x - w * w.T)
                * transition.adjugate().T
            )
            assert sp.simplify(delta * x_next - rhs) == sp.zeros(A + 1)
            assert all(value.q == 1 for value in x)
            assert all(value.q == 1 for value in x_next)


def check_no_literal_top_factor_divisibility() -> None:
    # A literal divisibility of the adjacent-exterior numerator by its full
    # cleared denominator is already false in this exact two-dimensional
    # case.  This does not rule out the required asymptotic estimate.
    A, B, T = 1, 2, 3
    _origin, delta, p = projector(A, B, T)
    x = {}
    b = {}
    for c in (3, 9):
        evaluation = sp.Matrix(specialization_rows(A, B, c))
        _kernel, _raw, h, _primitive = return_data(A, B, T, c)
        c_tilde = sp.simplify(evaluation * (delta * p) * evaluation.T)
        x[c] = sp.simplify(h.adjugate() * c_tilde * h.adjugate().T)
        b[c] = c ** (B - 1) * abs(h.det())
    numerator_matrix = b[9] ** 2 * x[3] + b[3] ** 2 * x[9]
    exterior_q_minus_one = sp.trace(numerator_matrix)  # q=2
    ratio = sp.factor(
        numerator_matrix.det()
        / (delta * b[3] ** 2 * b[9] ** 2 * exterior_q_minus_one)
    )
    assert ratio == sp.Rational(83 * 193 * 311, 4 * 3**5 * 5 * 13 * 2081)
    assert sp.factorint(sp.denom(ratio))[2] == 2


def check_scalar_christoffel_ratio_recurrence() -> None:
    A, B, T, c = 2, 2, 4, 3
    origin, _delta, p = projector(A, B, T)
    origin_next, _delta_next, p_next = projector(A, B, T + 1)
    new_row = origin_next.row(T)
    residual = sp.simplify(p * new_row.T)
    rho = sp.factor((new_row * residual)[0])
    evaluation = sp.Matrix(specialization_rows(A, B, c))
    u = sp.simplify(evaluation * residual)
    _k, _raw, h, _primitive = return_data(A, B, T, c)
    _kn, _rawn, h_next, _primitive_next = return_data(A, B, T + 1, c)
    transition = sp.simplify(h.inv() * h_next)
    c_gram = sp.simplify(evaluation * p * evaluation.T)
    c_gram_next = sp.simplify(evaluation * p_next * evaluation.T)
    f = sp.simplify(h.inv() * c_gram * h.inv().T)
    f_next = sp.simplify(h_next.inv() * c_gram_next * h_next.inv().T)
    direction = sp.simplify(h.inv() * u)
    before_congruence = sp.simplify(f - direction * direction.T / rho)
    assert sp.simplify(
        f_next - transition.inv() * before_congruence * transition.inv().T
    ) == sp.zeros(A + 1)
    denominator = sp.factor(rho - (direction.T * f.inv() * direction)[0])
    scalar_recurrence = sp.factor(
        sp.trace(transition * transition.T * f.inv())
        + (
            direction.T
            * f.inv()
            * transition
            * transition.T
            * f.inv()
            * direction
        )[0]
        / denominator
    )
    assert sp.simplify(sp.trace(f_next.inv()) - scalar_recurrence) == 0


def check_naive_total_positivity_fails() -> None:
    A, B, T = 3, 2, 6
    _origin, delta, p = projector(A, B, T)
    x = {}
    b = {}
    for c in (3, 9):
        evaluation = sp.Matrix(specialization_rows(A, B, c))
        _kernel, _raw, h, _primitive = return_data(A, B, T, c)
        c_tilde = sp.simplify(evaluation * (delta * p) * evaluation.T)
        x[c] = sp.simplify(h.adjugate() * c_tilde * h.adjugate().T)
        b[c] = c ** (B - 1) * abs(h.det())
    n = b[9] ** 2 * x[3] + b[3] ** 2 * x[9]
    # The sign product around this 2-by-2 rectangle is invariant under
    # arbitrary independent row and column sign switches.
    assert n[0, 2] > 0 and n[0, 3] > 0 and n[2, 2] > 0 and n[2, 3] < 0
    assert n[0, 2] * n[0, 3] * n[2, 2] * n[2, 3] < 0


def valuation(number: int, prime: int) -> int:
    value = abs(int(number))
    result = 0
    while value and value % prime == 0:
        result += 1
        value //= prime
    return result


def two_level_ratio(A: int, B: int, T: int) -> sp.Rational:
    _origin, _delta, p = projector(A, B, T)
    gram = sp.zeros(A + 1)
    for c in (3, 9):
        evaluation = sp.Matrix(specialization_rows(A, B, c))
        _kernel, _raw, h, _primitive = return_data(A, B, T, c)
        gram += sp.Rational(1, c ** (2 * (B - 1))) * (
            h.inv() * evaluation * p * evaluation.T * h.inv().T
        )
    determinant = sp.factor(gram.det())
    return sp.cancel(1 / sp.trace(gram.inv()))


def check_determinant_telescope_and_denominator_data() -> None:
    # The determinant lemma telescopes exactly, including the HNF index.
    A, B, c = 1, 5, 3
    product_epsilon = sp.Integer(1)
    product_transition = sp.Integer(1)
    first_f = last_f = first_c = last_c = None
    for T in range(1, 5):
        _origin, _delta, p = projector(A, B, T)
        origin_next, _delta_next, p_next = projector(A, B, T + 1)
        evaluation = sp.Matrix(specialization_rows(A, B, c))
        c_gram = sp.simplify(evaluation * p * evaluation.T)
        c_gram_next = sp.simplify(evaluation * p_next * evaluation.T)
        _k, _r, h, _s = return_data(A, B, T, c)
        _kn, _rn, h_next, _sn = return_data(A, B, T + 1, c)
        transition = sp.simplify(h.inv() * h_next)
        assert abs(transition.det()) == c - 1
        f = sp.simplify(h.inv() * c_gram * h.inv().T)
        f_next = sp.simplify(h_next.inv() * c_gram_next * h_next.inv().T)
        epsilon = sp.factor(c_gram_next.det() / c_gram.det())
        assert sp.factor(f_next.det() / f.det() - epsilon / transition.det() ** 2) == 0
        if first_f is None:
            first_f, first_c = f, c_gram
        last_f, last_c = f_next, c_gram_next
        product_epsilon *= epsilon
        product_transition *= abs(transition.det())
    assert product_transition == (c - 1) ** 4
    assert sp.factor(product_epsilon - last_c.det() / first_c.det()) == 0
    assert sp.factor(
        product_epsilon
        - last_f.det() / first_f.det() * product_transition**2
    ) == 0

    # Exact near-active samples: fixed return-prime valuations are small,
    # while the fully reduced rational denominator is already very tall.
    expected = {
        (4, 2, 5): (79, 83, -3, -3),
        (9, 3, 12): (556, 562, 0, -8),
        (16, 4, 23): (2542, 2553, -2, -12),
    }
    for shape, certificate in expected.items():
        ratio = two_level_ratio(*shape)
        numerator, denominator = map(int, sp.fraction(ratio))
        data = (
            abs(numerator).bit_length(),
            denominator.bit_length(),
            valuation(numerator, 2) - valuation(denominator, 2),
            valuation(numerator, 3) - valuation(denominator, 3),
        )
        assert data == certificate


def check_hnf_transition_norm_and_common_content_factor() -> None:
    # Includes the first below-stabilization steps with nontrivial common
    # determinant-divisor increments gamma=5 and gamma=7.
    cases = ((16, 4, 20), (16, 4, 21), (25, 5, 35), (25, 5, 36))
    for A, B, T in cases:
        q = A + 1
        transitions = {}
        for c in (3, 9):
            _k, _r, h, _s = return_data(A, B, T, c)
            _kn, _rn, h_next, _sn = return_data(A, B, T + 1, c)
            transition = sp.simplify(h.inv() * h_next)
            assert all(value.q == 1 for value in transition)
            diagonal = sp.diag(*[h[i, i] for i in range(q)])
            diagonal_next = sp.diag(*[h_next[i, i] for i in range(q)])
            unit = diagonal.inv() * h
            unit_next = diagonal_next.inv() * h_next
            diagonal_ratio = diagonal.inv() * diagonal_next
            assert transition == unit.inv() * diagonal_ratio * unit_next
            index = abs(int(transition.det()))
            assert max(abs(int(diagonal_ratio[i, i])) for i in range(q)) <= index

            # Entrywise path bounds imply these convenient 1/infinity norm
            # versions of the stated spectral estimates.
            assert max(sum(abs(transition[i, j]) for j in range(q)) for i in range(q)) \
                <= q * 2 ** (q - 1) * index
            inverse = transition.inv()
            assert max(sum(abs(inverse[i, j]) for j in range(q)) for i in range(q)) \
                <= q * 2 ** (q - 1)
            transitions[c] = transition

        gamma = abs(int(transitions[3].det())) // 2
        assert abs(int(transitions[9].det())) == 8 * gamma
        relative = transitions[3] * transitions[9].inv()
        assert relative.det() == sp.Rational(1, 4)

    # The nontrivial increments in the selected cases are exact.
    gamma_values = []
    for A, B, T in ((16, 4, 20), (25, 5, 35)):
        _k, _r, h, _s = return_data(A, B, T, 3)
        _kn, _rn, hn, _sn = return_data(A, B, T + 1, 3)
        gamma_values.append(abs(int((h.inv() * hn).det())) // 2)
    assert gamma_values == [5, 7]


def determinantal_divisor(A: int, B: int, T: int) -> int:
    factors = smith_factors(origin_matrix(A, B, T))
    assert len(factors) == T
    result = 1
    for factor in factors:
        result *= factor
    return result


def check_finite_hermite_characteristic_increment() -> None:
    # At this small below-stabilization shape the finite-Hermite
    # characteristic ratio is the nontrivial common transition factor 3.
    A, B, T = 3, 2, 6
    delta_b_t = determinantal_divisor(A, B, T)
    delta_b_next = determinantal_divisor(A, B, T + 1)
    delta_previous_t = determinantal_divisor(A, B - 1, T)
    delta_previous_next = determinantal_divisor(A, B - 1, T + 1)
    characteristic_b = delta_b_next // delta_b_t
    characteristic_previous = delta_previous_next // delta_previous_t
    assert characteristic_previous % characteristic_b == 0
    gamma = characteristic_previous // characteristic_b
    assert gamma == 3
    for c in (3, 9):
        _k, _r, h, _s = return_data(A, B, T, c)
        _kn, _rn, hn, _sn = return_data(A, B, T + 1, c)
        assert abs(int((h.inv() * hn).det())) == abs(c - 1) * gamma


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "CONFLUENT BARYCENTRIC KERNEL BASIS:                 PROVED",
        "FRACTION-FREE CHRISTOFFEL RECURRENCE:               PROVED",
        "HNF-NORMALIZED INTEGER RICCATI RECURRENCE:           PROVED",
        "TOP-FACTOR ADJACENT-EXTERIOR CANCELLATION:           OPEN_EXPLICIT_DIVISIBILITY",
        "NAIVE TOTAL-POSITIVITY ROUTE:                        FALSE",
        "TWO-NODE CONFLUENT CHRISTOFFEL RATIO:               NOT_PROVED",
        "SCHANUEL_PROVED:                                    FALSE",
    )
    for marker in required:
        assert marker in text, marker


def main() -> None:
    check_residue_basis_and_exact_pairing()
    check_fraction_free_projector_recurrence()
    check_hnf_transition_and_normalized_recurrence()
    check_no_literal_top_factor_divisibility()
    check_scalar_christoffel_ratio_recurrence()
    check_naive_total_positivity_fails()
    check_determinant_telescope_and_denominator_data()
    check_hnf_transition_norm_and_common_content_factor()
    check_finite_hermite_characteristic_increment()
    check_report_contract()
    print("T4_CONFLUENT_BARYCENTRIC_CHRISTOFFEL_RECURRENCE=PASS")
    print("CONFLUENT_BARYCENTRIC_KERNEL_BASIS=PROVED")
    print("FRACTION_FREE_CHRISTOFFEL_RECURRENCE=PROVED")
    print("HNF_NORMALIZED_INTEGER_RICCATI_RECURRENCE=PROVED")
    print("TOP_FACTOR_ADJACENT_EXTERIOR_CANCELLATION=OPEN_EXPLICIT_DIVISIBILITY")
    print("TWO_NODE_CONFLUENT_CHRISTOFFEL_RATIO=NOT_PROVED")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()

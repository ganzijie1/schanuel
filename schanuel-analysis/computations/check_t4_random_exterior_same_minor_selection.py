"""Exact checks for random same-minor selection on the boundary quotient.

The checker separates a valid conditional probabilistic gluing lemma from an
unconditional obstruction.  No metric is chosen through the selected minor:
all quotient metrics below are the Euclidean quotient metrics fixed by the
clean image.
"""

from itertools import combinations
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-RANDOM-EXTERIOR-SAME-MINOR-SELECTION-AUDIT.md"


def valuation(integer, prime):
    integer = abs(int(integer))
    if integer == 0:
        return sp.oo
    result = 0
    while integer % prime == 0:
        integer //= prime
        result += 1
    return result


def local_length_from_exponents(quotient, exponents, prime):
    """Tropical Pluecker length for Z diag(p^-a_j) Z_p^r / Z Z_p^r."""

    dimension = quotient.rows
    base = []
    enlarged = []
    for columns in combinations(range(quotient.cols), dimension):
        determinant = sp.factor(quotient[:, list(columns)].det())
        if determinant == 0:
            continue
        value = valuation(determinant, prime)
        base.append(value)
        enlarged.append(value - sum(exponents[column] for column in columns))
    assert base
    return int(min(base) - min(enlarged))


def quotient_exterior_square(quotient, beta, source_frame):
    """Squared HS norm of the top exterior map in the fixed quotient metric."""

    theta = quotient * beta * source_frame
    quotient_gram = (quotient * quotient.T).inv()
    return sp.factor(quotient_gram.det() * (theta * theta.T).det())


def rank_one_annihilator(clean_coordinates):
    assert len(clean_coordinates) == 2
    first, second = clean_coordinates
    return sp.Matrix([[-second, first]])


def check_quotient_basis_invariance():
    beta = sp.eye(3)
    clean = sp.Matrix([[1, 0, 0], [0, 0, 0], [0, 0, 0]])
    quotient = sp.Matrix([[0, 1, 0], [0, 0, 1]])
    assert quotient * clean == sp.zeros(2, 3)
    source_frame = sp.Matrix([[2, 1, 0], [1, 3, 1], [0, 1, 2]])
    change = sp.Matrix([[2, 1], [1, 1]])
    assert change.det() != 0
    base = quotient_exterior_square(quotient, beta, source_frame)
    changed = quotient_exterior_square(change * quotient, beta, source_frame)
    assert base == changed
    return base


def check_scaling_separation():
    # im(L) is the second coordinate line, so Z=[1,0].  The first row owns
    # exponent K at p=5.  Scaling the actual boundary R leaves both objects
    # unchanged but multiplies the squared top exterior norm by lambda^2.
    clean = sp.Matrix([[0, 0], [1, 0]])
    boundary = sp.Matrix([[1, 1], [0, 2]])
    quotient = sp.Matrix([[1, 0]])
    assert quotient * clean == sp.zeros(1, 2)
    prime = 5
    exponent = 4
    local_length = local_length_from_exponents(
        quotient, [exponent, 0], prime
    )
    assert local_length == exponent

    source_frame = sp.eye(2)
    assert (clean + boundary).det() != 0
    unit_boundary_square = quotient_exterior_square(
        quotient, clean + boundary, source_frame
    )
    values = {}
    for scale in (2, 3, 7):
        beta = clean + scale * boundary
        assert beta.det() != 0
        value = quotient_exterior_square(quotient, beta, source_frame)
        assert value == scale**2 * unit_boundary_square
        assert local_length_from_exponents(quotient, [exponent, 0], prime) == exponent
        values[scale] = value
    return local_length, unit_boundary_square, values


def check_volume_lorentzian_conflict():
    # Every 2-row minor of beta has determinant +/-1, hence ordinary volume
    # sampling is uniform and its basis polynomial is e_2(x1,x2,x3).
    beta = sp.Matrix([[1, 0], [0, 1], [1, 1]])
    clean_profile = [1, 2, 4]
    clean = sp.Matrix([[entry, 0] for entry in clean_profile])
    boundary = beta - clean
    assert clean.rank() == 1
    assert clean + boundary == beta

    x1, x2, x3 = sp.symbols("x1 x2 x3")
    variables = (x1, x2, x3)
    basis_polynomial = sp.factor(
        (beta.T * sp.diag(*variables) * beta).det()
    )
    assert basis_polynomial == x1 * x2 + x1 * x3 + x2 * x3
    hessian = sp.hessian(basis_polynomial, variables)
    assert sp.factor(hessian.charpoly().as_expr()) == (
        hessian.charpoly().gen - 2
    ) * (hessian.charpoly().gen + 1) ** 2

    prime = 5
    exponent = 6
    height = 10
    source_frame = sp.Matrix([[height, 1], [height, -1]])
    assert source_frame.det() != 0

    records = {}
    global_restriction_equations = []
    for selected in combinations(range(3), 2):
        i, j = selected
        beta_i = beta[list(selected), :]
        clean_i = clean[list(selected), :]
        quotient = rank_one_annihilator(
            [clean_profile[i], clean_profile[j]]
        )
        assert quotient * clean_i == sp.zeros(1, 2)
        assert quotient * beta_i == quotient * boundary[list(selected), :]
        assert abs(int(beta_i.det())) == 1

        exponents = [exponent if row == 0 else 0 for row in selected]
        local_length = local_length_from_exponents(quotient, exponents, prime)
        exterior_square = quotient_exterior_square(
            quotient, beta_i, source_frame
        )
        records[selected] = (local_length, exterior_square, tuple(quotient))

        # A global covector z whose restriction is parallel to Z_I would
        # satisfy z_i*u_i + z_j*u_j = 0.
        equation = [0, 0, 0]
        equation[i] = clean_profile[i]
        equation[j] = clean_profile[j]
        global_restriction_equations.append(equation)

    assert records[(0, 1)][0] == exponent
    assert records[(0, 2)][0] == exponent
    assert records[(1, 2)][0] == 0
    assert records[(0, 1)][1] == sp.Rational(height**2 + 9, 5)
    assert records[(0, 2)][1] == sp.Rational(4 * (height**2 + 4), 17)
    assert records[(1, 2)][1] == sp.Rational(4, 5)

    # The three quotient covectors are not restrictions of one nonzero
    # covector on Q^3.  This is the concrete adaptive-Z_I obstruction.
    restriction_matrix = sp.Matrix(global_restriction_equations)
    assert restriction_matrix.det() != 0
    assert restriction_matrix.nullspace() == []

    # For arbitrary H, both finite-good exteriors diverge quadratically,
    # while the only finite-bad exterior stays equal to 4/5.
    H = sp.symbols("H", positive=True)
    symbolic_frame = sp.Matrix([[H, 1], [H, -1]])
    symbolic = {}
    for selected in combinations(range(3), 2):
        i, j = selected
        quotient = rank_one_annihilator(
            [clean_profile[i], clean_profile[j]]
        )
        symbolic[selected] = quotient_exterior_square(
            quotient, beta[list(selected), :], symbolic_frame
        )
    assert sp.simplify(symbolic[(0, 1)] - (H**2 + 9) / 5) == 0
    assert sp.simplify(symbolic[(0, 2)] - 4 * (H**2 + 4) / 17) == 0
    assert symbolic[(1, 2)] == sp.Rational(4, 5)
    return basis_polynomial, records, restriction_matrix.det()


def check_conditional_same_minor_lemma():
    # Exact finite probability space.  The theorem is simply conditional
    # averaging, but this instance checks the constants and same-index logic.
    weights = [sp.Rational(1), sp.Rational(2), sp.Rational(3), sp.Rational(4)]
    scores = [0, 2, 3, 3]
    exterior_squares = [sp.Rational(1), sp.Rational(10), sp.Rational(2), sp.Rational(4)]
    threshold = 3
    total_weight = sum(weights)
    good = [index for index, score in enumerate(scores) if score >= threshold]
    good_probability = sum(weights[index] for index in good) / total_weight
    expectation = sum(
        weight * value for weight, value in zip(weights, exterior_squares)
    ) / total_weight
    conditional_bound = sp.factor(expectation / good_probability)
    assert good_probability == sp.Rational(7, 10)
    assert expectation == sp.Rational(43, 10)
    assert conditional_bound == sp.Rational(43, 7)
    witnesses = [
        index for index in good if exterior_squares[index] <= conditional_bound
    ]
    assert witnesses
    return good_probability, expectation, conditional_bound, witnesses


def check_restricted_invertibility_direction():
    # A lower singular-value theorem lower-bounds, rather than upper-bounds,
    # the exterior norm that the boundary analytic estimate must make small.
    matrix = sp.diag(3, 5)
    exterior_square = (matrix * matrix.T).det()
    sigma_min = 3
    dimension = 2
    assert exterior_square == 225
    assert exterior_square >= sigma_min ** (2 * dimension)
    return exterior_square


def check_report_contract():
    text = REPORT.read_text(encoding="utf-8")
    markers = (
        "ADAPTIVE_QUOTIENT_EXTERIOR_FUNCTIONAL:          BASIS_INVARIANT",
        "CONDITIONAL_SAME_MINOR_SELECTION:               PROVED",
        "UNCONDITIONAL_VOLUME_DPP_BALANCE:               FALSE_IN_GENERAL",
        "RESTRICTED_INVERTIBILITY_SUPPLIES_SMALLNESS:    FALSE",
        "SINGLE_FIXED_Z_CONFIGURATION:                   FALSE_IN_GENERAL",
        "LORENTZIAN_BASIS_POLYNOMIAL_CLOSES_JOINT_TAIL:  FALSE",
        "HOMOGENEOUS_WEIGHTED_GRAM_USED:                 FALSE",
        "ADAPTIVE_BOUNDARY_JOINT_MOMENT_PROVIDER:        OPEN",
        "SCHANUEL_PROVED:                                FALSE",
    )
    for marker in markers:
        assert marker in text, marker


if __name__ == "__main__":
    invariant = check_quotient_basis_invariance()
    scaling = check_scaling_separation()
    conflict = check_volume_lorentzian_conflict()
    gluing = check_conditional_same_minor_lemma()
    restricted = check_restricted_invertibility_direction()
    check_report_contract()
    print("RANDOM_EXTERIOR_SAME_MINOR_SELECTION=PASS")
    print("QUOTIENT_BASIS_INVARIANT_SQUARE=", invariant)
    print("SCALING_SEPARATION=", scaling)
    print("LORENTZIAN_VOLUME_CONFLICT=", conflict)
    print("CONDITIONAL_SAME_MINOR_GLUE=", gluing)
    print("RESTRICTED_INVERTIBILITY_EXTERIOR_SQUARE=", restricted)
    print("ADAPTIVE_BOUNDARY_JOINT_MOMENT_PROVIDER=OPEN")
    print("SCHANUEL_PROVED=FALSE")

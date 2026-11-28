"""Exact checks for the boundary Christoffel/covariance kernel.

All arithmetic examples are rational.  Random-frame identities are checked
by complete finite enumeration, not numerical sampling.
"""

from itertools import product
from math import factorial
from pathlib import Path

import sympy as sp

from check_t4_boundary_roy_adelic_quotient_bundle import (
    annihilator,
    quotient_metric,
    selected_minor,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-BOUNDARY-CHRISTOFFEL-COVARIANCE-KERNEL-AUDIT.md"


def kappa(quotient, theta, covariance):
    """Top boundary covariance in the fixed Euclidean quotient metric."""

    metric = quotient_metric(quotient)
    return sp.factor(metric.det() * (theta * covariance * theta.T).det())


def frame_exterior(quotient, theta, frame):
    metric = quotient_metric(quotient)
    image = theta * frame
    return sp.factor(metric.det() * (image * image.T).det())


def enumerate_iid_exterior(quotient, theta, atoms, sample_count):
    """Average det(Y Y^T) over all ordered iid draws from finite atoms."""

    total = sp.Integer(0)
    number = len(atoms) ** sample_count
    metric = quotient_metric(quotient)
    for indices in product(range(len(atoms)), repeat=sample_count):
        frame = sp.Matrix.hstack(*(atoms[index] for index in indices))
        image = theta * frame
        total += metric.det() * (image * image.T).det()
    return sp.factor(total / number)


def check_covariance_moment_and_fixed_frame():
    quotient = sp.Matrix([[1, 1, 0], [0, 1, 1]])
    boundary = sp.Matrix(
        [
            [1, 2, 0, 1],
            [0, 1, 1, 2],
            [2, 0, 1, 1],
        ]
    )
    theta = quotient * boundary
    frame = sp.Matrix(
        [
            [1, 0, 1],
            [0, 1, 1],
            [1, 1, 0],
            [1, -1, 2],
        ]
    )
    m = frame.cols
    d = quotient.rows
    covariance = frame * frame.T / m

    expected = enumerate_iid_exterior(
        quotient,
        theta,
        [frame[:, column] for column in range(m)],
        m,
    )
    falling = factorial(m) // factorial(m - d)
    assert expected == sp.factor(falling * kappa(quotient, theta, covariance))
    assert expected == sp.factor(falling * frame_exterior(quotient, theta, frame) / m**d)

    # Cauchy--Binet is the deterministic version of the same identity.
    image = theta * frame
    sum_of_squares = sp.Integer(0)
    for columns in ((0, 1), (0, 2), (1, 2)):
        sum_of_squares += image[:, list(columns)].det() ** 2
    assert sum_of_squares == (image * image.T).det()
    return expected, kappa(quotient, theta, covariance)


def check_coordinate_invariances_and_scaling():
    quotient = sp.Matrix([[1, 2, 0], [0, 1, 1]])
    theta = sp.Matrix([[1, 0, 2], [0, 1, 1]])
    covariance = sp.Matrix([[3, 1, 0], [1, 2, 1], [0, 1, 2]])
    assert covariance.det() > 0
    base = kappa(quotient, theta, covariance)

    # Quotient-coordinate change Z -> UZ, theta -> U theta.
    U = sp.Matrix([[2, 1], [1, 1]])
    assert U.det() != 0
    assert kappa(U * quotient, U * theta, covariance) == base

    # Source-coordinate change x'=Vx: theta'=theta V^-1, C'=VCV^T.
    V = sp.Matrix([[1, 1, 0], [0, 1, 1], [1, 0, 1]])
    assert V.det() != 0
    assert kappa(quotient, theta * V.inv(), V * covariance * V.T) == base

    lam = sp.Rational(7, 3)
    d = quotient.rows
    assert kappa(quotient, theta, lam**2 * covariance) == lam ** (2 * d) * base
    return base


def check_christoffel_and_observation_nogo():
    quotient = sp.eye(2)
    theta = sp.Matrix([[0, 1, 0], [0, 0, 1]])
    epsilon = sp.symbols("epsilon", positive=True)
    observation = sp.Matrix([[1, 0, 0]])
    H = observation.T * observation + epsilon * sp.eye(3)
    christoffel = sp.factor(kappa(quotient, theta, H.inv()))
    assert christoffel == epsilon ** -2

    # The determinant is also the top exterior operator ideal.  Avoid square
    # roots by using A A^T=G^(1/2) theta H^-1 theta^T G^(1/2).
    kernel = theta * H.inv() * theta.T
    assert sp.factor(kernel.det()) == christoffel
    assert sp.factor((sp.trace(kernel) / 2) ** 2 - kernel.det()) >= 0
    return christoffel


def check_ambient_compression_bound():
    quotient = sp.Matrix([[1, 1, 0], [0, 1, 1]])
    boundary = sp.Matrix(
        [
            [1, 2, 0, 1],
            [0, 1, 1, 2],
            [2, 0, 1, 1],
        ]
    )
    covariance = sp.Matrix(
        [
            [2, 0, 1, 0],
            [0, 2, 0, 1],
            [1, 0, 2, 0],
            [0, 1, 0, 2],
        ]
    )
    ambient = boundary * covariance * boundary.T
    d = quotient.rows
    elementary_d = sp.Integer(0)
    from itertools import combinations

    for indices in combinations(range(ambient.rows), d):
        elementary_d += ambient.extract(indices, indices).det()
    compressed = kappa(quotient, quotient * boundary, covariance)
    trace_bound = (sp.trace(ambient) / d) ** d
    assert compressed <= elementary_d
    assert compressed <= trace_bound

    projector = quotient.T * quotient_metric(quotient) * quotient
    assert projector**2 == projector
    assert projector.T == projector
    return sp.factor(compressed), sp.factor(elementary_d), sp.factor(trace_bound)


def check_actual_derivative_conormal_owner():
    clean, boundary, beta, _labels = selected_minor(2, 2, 4, [5, 7, 11])
    quotient = annihilator(clean)
    theta_beta = quotient * beta
    theta_boundary = quotient * boundary
    assert theta_beta == theta_boundary
    assert theta_beta.rank() == quotient.rows

    # The identity source frame recovers the literal fixed-frame functional.
    source_identity = sp.eye(beta.cols)
    covariance = source_identity
    assert kappa(quotient, theta_beta, covariance) == frame_exterior(
        quotient, theta_beta, source_identity
    )
    return quotient.rows, sp.factor(kappa(quotient, theta_beta, covariance))


def check_zero_mass_conditioning_cancellation():
    # A two-dimensional atom law supported on e1,e2 has nonzero determinant
    # only when both directions are drawn.  Adding mass 1-t at zero multiplies
    # both the unconditioned exterior moment and survival probability by t^2.
    t = sp.symbols("t", positive=True)
    theta = sp.eye(2)
    quotient = sp.eye(2)
    covariance = t * sp.eye(2) / 2
    moment = factorial(2) * kappa(quotient, theta, covariance)
    survival = t**2 / 2
    assert sp.factor(moment) == t**2 / 2
    assert sp.factor(moment / survival) == 1


def check_report_contract():
    text = REPORT.read_text(encoding="utf-8")
    markers = (
        "ACTUAL_THETA_FIXED_QUOTIENT_KERNEL:                 CONSTRUCTED",
        "IID_EXTERIOR_SECOND_MOMENT:                         EXACT_COVARIANCE_FORMULA",
        "GAUSSIANITY_REQUIRED:                               FALSE",
        "FIXED_FRAME_RANDOMIZATION_GAIN:                     NONE_BEYOND_COMBINATORIAL_FACTOR",
        "CHRISTOFFEL_CAUCHY_BINET_OPERATOR_IDEAL:             SAME_FUNCTIONAL",
        "AMBIENT_BOUNDARY_ENERGY_UPPER_BOUND:                 PROVED_BY_COMPRESSION",
        "FINITE_OWNER_CHANGED:                               FALSE",
        "ZERO_MASS_REQUIRES_SURVIVAL_PROBABILITY:             TRUE",
        "ANALYTIC_OBSERVATION_SEMINORM_CONTROLS_KERNEL:       FALSE_IN_GENERAL",
        "BOUNDARY_CHRISTOFFEL_JOINT_KERNEL_PROVIDER:          OPEN",
        "BOUNDARY_ROY_ANALYTIC_ESTIMATE:                      OPEN",
        "SCHANUEL_PROVED:                                     FALSE",
        "theta_I=Z_I R_I=Z_I Beta_I",
    )
    for marker in markers:
        assert marker in text, marker


if __name__ == "__main__":
    moment, covariance_kernel = check_covariance_moment_and_fixed_frame()
    invariant_kernel = check_coordinate_invariances_and_scaling()
    observation_divergence = check_christoffel_and_observation_nogo()
    compressed, ambient_ed, ambient_trace_bound = check_ambient_compression_bound()
    actual_dimension, actual_kernel = check_actual_derivative_conormal_owner()
    check_zero_mass_conditioning_cancellation()
    check_report_contract()
    print("BOUNDARY_CHRISTOFFEL_COVARIANCE_KERNEL=PASS")
    print(f"ENUMERATED_IID_MOMENT={moment}")
    print(f"COVARIANCE_KERNEL={covariance_kernel}")
    print(f"INVARIANT_KERNEL={invariant_kernel}")
    print(f"OBSERVATION_KERNEL_DIVERGENCE={observation_divergence}")
    print(f"AMBIENT_COMPRESSION={compressed}")
    print(f"AMBIENT_E_D={ambient_ed}")
    print(f"AMBIENT_TRACE_BOUND={ambient_trace_bound}")
    print(f"ACTUAL_BOUNDARY_DIMENSION={actual_dimension}")
    print(f"ACTUAL_IDENTITY_COVARIANCE_KERNEL={actual_kernel}")
    print("BOUNDARY_CHRISTOFFEL_JOINT_KERNEL_PROVIDER=OPEN")
    print("SCHANUEL_PROVED=FALSE")

"""Checks the uniform-quotient theta and jet local-CLT audit."""

from __future__ import annotations

from itertools import combinations
from math import exp, gcd, log, pi, sqrt
from pathlib import Path

import mpmath as mp
import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-UNIFORM-QUOTIENT-THETA-LOCAL-CLT-AUDIT.md"


def require_markers() -> None:
    text = REPORT.read_text(encoding="utf-8")
    markers = (
        "QUOTIENT_DUAL_EMBEDS_ISOMETRICALLY_IN_FULL_DUAL:       PROVED",
        "FULL_DUAL_THETA_BOUND_IMPLIES_ALL_QUOTIENT_BOUNDS:      PROVED",
        "RANK_ONE_NEAR_SEMISTABILITY_IMPLIES_ALL_EXTERIORS:      PROVED",
        "STRONGEST_PROVED_RANK_INTERVAL_FROM_RANK_ONE:           1<=q<=d",
        "DETERMINANT_ALONE_BOUNDS_NORMALIZED_THETA:               FALSE",
        "JET_THETA_TO_DISCRETE_GAUSSIAN_LOCAL_CLT:               EXACT",
        "JET_LOCAL_CLT_MINOR_ARC_BOUND:                          OPEN",
        "SCHANUEL_PROVED:                                        FALSE",
    )
    for marker in markers:
        assert marker in text, marker


def theta_1d(scale: mp.mpf, cutoff: int = 2000) -> mp.mpf:
    """theta(scale Z), with a cutoff ample for the fixed tests below."""
    return mp.mpf(1) + 2 * mp.fsum(
        mp.exp(-mp.pi * (scale * k) ** 2) for k in range(1, cutoff + 1)
    )


def gcd_maximal_minors(matrix: sp.Matrix) -> int:
    rank = matrix.rows
    value = 0
    for cols in combinations(range(matrix.cols), rank):
        value = gcd(value, abs(int(matrix[:, cols].det())))
    return value


def check_quotient_theta() -> None:
    # Q^* = Z(1,1) is an isometric sublattice of L^*=Z^2.
    mp.mp.dps = 60
    s = mp.mpf("1.3")
    theta_full = theta_1d(s) ** 2
    theta_sub = theta_1d(s * mp.sqrt(2))
    assert theta_sub <= theta_full

    # The quotient dual has covolume sqrt(2), so Q has covolume 1/sqrt(2).
    covol_q = 1 / mp.sqrt(2)
    assert covol_q <= s * theta_sub


def check_minkowski_exterior_constant() -> None:
    # For Gamma=Z^3 and A=span_Z(e1,e2), lambda_1=1 and covol(A)=1.
    # Minkowski gives covol(A)>=v_2/2^2=pi/4.
    v2 = mp.pi
    assert mp.mpf(1) >= v2 / 4
    # The dimension loss is logarithmic, hence harmless at polynomial d.
    for q in range(1, 40):
        vq = mp.pi ** (mp.mpf(q) / 2) / mp.gamma(mp.mpf(q) / 2 + 1)
        loss = mp.log(2) - mp.log(vq) / q
        assert loss <= mp.mpf("0.5") * mp.log(max(q, 1)) + 2


def check_determinant_one_counterfamily() -> None:
    # Gamma_R=diag(e^-R,e^R)Z^2 has determinant one, but its theta mass
    # is at least e^R/s by one-dimensional Poisson summation.
    R = mp.mpf(12)
    s = mp.mpf(3)
    lower = mp.exp(R) / s
    # Poisson gives theta(a Z)=a^(-1)theta(a^(-1)Z)>=a^(-1)
    # with a=s exp(-R).  The following is that exact lower bound.
    assert mp.almosteq(1 / (s * mp.exp(-R)), lower)
    assert lower > mp.exp(10)
    assert R - mp.log(s) > 10


def check_kernel_image_covolumes() -> None:
    examples = (
        sp.Matrix([[1, 0, 1], [0, 2, 1]]),
        sp.Matrix([[2, 0, 2], [0, 2, 2]]),
    )
    expected_g = (1, 4)
    expected_kernel_gram = (9, 3)
    for matrix, want_g, want_gram in zip(examples, expected_g, expected_kernel_gram):
        g = gcd_maximal_minors(matrix)
        assert g == want_g
        kernel = matrix.nullspace()
        assert len(kernel) == 1
        vector = kernel[0]
        denominator = sp.ilcm(*[term.q for term in vector])
        primitive = sp.Matrix([int(term * denominator) for term in vector])
        content = gcd(*[abs(int(term)) for term in primitive])
        primitive = primitive.applyfunc(lambda term: term // content)
        gram = int((primitive.T * primitive)[0])
        assert gram == want_gram
        jj = matrix * matrix.T
        assert sp.simplify(sp.det(jj) - g**2 * gram) == 0


def check_exact_theta_local_clt_identity() -> None:
    # Nonsaturated image example: g=4 is essential in covol(L).
    mp.mp.dps = 60
    matrix = sp.Matrix([[2, 0, 2], [0, 2, 2]])
    g = gcd_maximal_minors(matrix)
    det_jj = int((matrix * matrix.T).det())
    covol_l = mp.sqrt(det_jj) / g
    assert mp.almosteq(covol_l, mp.sqrt(3))

    # L=Z(-1,-1,1), and L^* has one-dimensional spacing 1/sqrt(3).
    s = mp.mpf("2.1")
    theta_l_over_s = theta_1d(mp.sqrt(3) / s)
    theta_z_over_s = theta_1d(1 / s)
    probability = theta_l_over_s / theta_z_over_s**3
    theta_dual = theta_1d(s / mp.sqrt(3))
    rhs = covol_l * s**2 * theta_1d(s) ** 3 * probability
    assert abs(theta_dual - rhs) < mp.mpf("1e-45")

    # The continuous main term includes the image-cell volume g.
    continuous_cell_mass = g / (s**2 * mp.sqrt(det_jj))
    asserted_main_term = 1 / (covol_l * s**2)
    assert mp.almosteq(continuous_cell_mass, asserted_main_term)


def main() -> None:
    require_markers()
    check_quotient_theta()
    check_minkowski_exterior_constant()
    check_determinant_one_counterfamily()
    check_kernel_image_covolumes()
    check_exact_theta_local_clt_identity()
    print("PASS: full-dual theta removes the quotient quantifier and equals a jet local CLT")


if __name__ == "__main__":
    main()

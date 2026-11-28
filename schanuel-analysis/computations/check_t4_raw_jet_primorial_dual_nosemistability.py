"""Checks the raw-jet primorial dual vector and near-semistability no-go."""

from __future__ import annotations

import importlib.util
from math import prod
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-RAW-JET-PRIMORIAL-DUAL-NOSEMISTABILITY-AUDIT.md"
MESO = ROOT / "T4-MESOSCOPIC-LOCAL-PACKET-RATIONAL-SPAN-AUDIT.md"
THETA = ROOT / "T4-UNIFORM-QUOTIENT-THETA-LOCAL-CLT-AUDIT.md"
BASE_PATH = ROOT / "computations" / "check_t4_matrix_spencer_contact_ideal_primorial.py"


def load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


previous = load_module("raw_jet_primorial_base", BASE_PATH)
z, x = previous.z, previous.x


def require_markers() -> None:
    text = REPORT.read_text(encoding="utf-8")
    markers = (
        "RAW_JET_TARGET_COORDINATES:                          ORDINARY_MONOMIAL_INTEGER",
        "RAW_JET_TARGET_METRIC:                               COEFFICIENT_EUCLIDEAN",
        "RAW_JET_MATRIX_NORMALIZATION:                        ORDINARY_DERIVATIVES",
        "DIVIDED_POWER_OWNER_CHANGE_ON_CURRENT_TARGET:        FALSE",
        "TRANSVERSE_IMAGE_PRIMORIAL_DIVISIBILITY:             PROVED",
        "EXPLICIT_PRIMORIAL_DUAL_VECTOR:                      PROVED",
        "ACTIVE_LAST_SUCCESSIVE_MINIMUM_LOG_LOWER:            Omega(T)",
        "ACTIVE_DUAL_FIRST_MINIMUM_LOG_UPPER:                 -Omega(T)",
        "ACTIVE_RANK_ONE_NEAR_SEMISTABILITY:                  FALSE_FOR_DECLARED_RAW_LATTICE",
        "ACTIVE_SHORT_PACKET_TOEPLITZ_CONTROLLABILITY:        FALSE_AT_TARGET_HEIGHT",
        "CURRENT_RAW_LATTICE_ARCHIMEDEAN_ROUTE:               CLOSED",
        "DIVIDED_WEIGHTED_REPLACEMENT_GATE:                   REQUIRES_NEW_OWNER_AND_METRIC_AUDIT",
        "SCHANUEL_PROVED:                                     FALSE",
    )
    for marker in markers:
        assert marker in text, marker

    mesoscopic = MESO.read_text(encoding="utf-8")
    theta = THETA.read_text(encoding="utf-8")
    assert "literal raw-derivative jet matrix" in mesoscopic
    assert "V_W=ker_Z(J)" in mesoscopic
    assert "Euclidean successive minima" in mesoscopic
    assert "saturated rank-`d` Euclidean jet-kernel lattice" in theta


def ell_row(m: int, blocks: int) -> sp.Matrix:
    return sp.Matrix([[j if i == 0 else 0 for j in range(blocks) for i in range(m)]])


def check_prime_rows_and_augmented_rank() -> None:
    m, blocks, t = 3, 4, 6
    contact = previous.integer_contact_matrix(m - 1, blocks - 1, t)
    ell = ell_row(m, blocks)
    for prime in sp.primerange(2, t):
        assert all(
            (contact[prime, column] - ell[0, column]) % prime == 0
            for column in range(contact.cols)
        )
    assert contact.rank() == t
    assert contact.col_join(ell).rank() == t + 1

    image_gcd = previous.smith_image_gcd(m - 1, blocks - 1, t)
    primorial = prod(sp.primerange(2, t))
    assert image_gcd % primorial == 0


def check_projected_dual_vector() -> None:
    m, blocks, t = 2, 3, 3
    contact = previous.integer_contact_matrix(m - 1, blocks - 1, t)
    ell = ell_row(m, blocks)
    image_gcd = previous.smith_image_gcd(m - 1, blocks - 1, t)
    assert image_gcd == 2

    gram_inverse = (contact * contact.T).inv()
    projector = sp.eye(contact.cols) - contact.T * gram_inverse * contact
    dual = projector * ell.T / image_gcd
    assert dual != sp.zeros(contact.cols, 1)

    for kernel_vector in contact.nullspace():
        # Rational nullspace vectors are enough to verify the representing
        # identity; integrality on the full lattice follows from the gcd.
        assert sp.expand((dual.T * kernel_vector)[0] - (ell * kernel_vector)[0] / image_gcd) == 0
    assert sp.expand((dual.T * dual)[0] - (ell * projector * ell.T)[0] / image_gcd**2) == 0


def check_shift_invariance() -> None:
    polynomial = previous.M0  # Contact order four and ell=6.
    assert polynomial.subs({z: 0, x: 1}) == 0
    ell = sp.diff(polynomial, x).subs({z: 0, x: 1})
    assert ell == 6
    for shift in range(6):
        shifted_ell = sp.diff(x**shift * polynomial, x).subs({z: 0, x: 1})
        assert shifted_ell == ell


def check_active_exponents() -> None:
    m = sp.Rational(6, 5)
    b = sp.Rational(3, 5)
    t = sp.Rational(27, 20)
    covol = sp.Rational(27, 10)
    rank = m + b
    log_sigma = covol - rank
    assert rank == sp.Rational(9, 5)
    assert log_sigma == sp.Rational(9, 10) < 1 < t


def main() -> None:
    require_markers()
    check_prime_rows_and_augmented_rank()
    check_projected_dual_vector()
    check_shift_invariance()
    check_active_exponents()
    print("PASS: the declared raw jet lattice has a primorial-short dual vector")


if __name__ == "__main__":
    main()

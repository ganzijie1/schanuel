"""Checks for the active-scale Spencer principal-ideal and height audit."""

from __future__ import annotations

import importlib.util
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-SPENCER-ACTIVE-SCALE-PRINCIPAL-IDEAL-HEIGHT-AUDIT.md"
BASE_PATH = ROOT / "computations" / "check_t4_special_congruence_breaker_toeplitz_nogo.py"
SPENCER_PATH = ROOT / "computations" / "check_t4_spencer_normal_coupler_contact.py"


def load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


base = load_module("active_base", BASE_PATH)
spencer = load_module("active_spencer", SPENCER_PATH)
z, x = sp.symbols("z x")


def require_markers() -> None:
    text = REPORT.read_text(encoding="utf-8")
    markers = (
        "SINGLE_SPENCER_COMMON_FACTOR:                       PROVED",
        "SINGLE_SPENCER_FULL_TOEPLITZ_RANK:                  FALSE",
        "SINGLE_SPENCER_EXACT_RANK_DEFICIT_LOWER_BOUND:      mq+d(B+1-q)-T",
        "ACTIVE_STABLE_RANGE_DEFICIT_POWER:                  7/4",
        "HOMOGENEOUS_CONTACT_INTEGER_HEIGHT:                 exp(o(N))",
        "TRANSVERSE_ACTIVE_NORMALIZED_HEIGHT:                UNRESOLVED",
        "GENERAL_SUCCESSIVE_MINIMUM_ESCAPE_BOUND:            SUPERCRITICAL",
        "MULTI_MULTIPLIER_MATRIX_SPENCER_REQUIRED:            TRUE",
        "SCHANUEL_PROVED:                                     FALSE",
    )
    for marker in markers:
        assert marker in text, marker


def degree_pair(polynomial: sp.Expr) -> tuple[int, int]:
    poly = sp.Poly(polynomial, z, x)
    return poly.degree(z), poly.degree(x)


def check_explicit_principal_rank_bound() -> None:
    # Reuse the exact contact-5, transverse-active multiplier.
    multiplier = spencer.check_explicit_multiplier()
    d, q = degree_pair(multiplier)
    assert (d, q) == (3, 1)

    source_m, local_blocks, t, order = 5, 4, 5, 1
    target_m = source_m + d
    global_blocks = 7
    outputs = []
    for vector in base.jet_matrix(source_m, local_blocks, t).nullspace():
        source = spencer.polynomial_from_vector(vector, source_m, local_blocks)
        output = sp.expand(multiplier * sp.diff(spencer.delta_power(source, order), x))
        quotient, remainder = sp.div(output, multiplier, z, x)
        assert remainder == 0
        assert sp.expand(quotient * multiplier - output) == 0

        # The derivative lowers spectral degree by one and M raises it by q=1,
        # so the output still fits the same local spectral width.
        vector_out = sp.zeros(target_m * local_blocks, 1)
        poly = sp.Poly(output, z, x)
        for (iz, ix), coefficient in poly.terms():
            assert iz < target_m and ix < local_blocks
            vector_out[ix * target_m + iz] = coefficient
        outputs.append(vector_out)

    packet = base.all_shifts(outputs, target_m, local_blocks, global_blocks)
    jets = base.jet_matrix(target_m, global_blocks, t)
    assert jets * packet == sp.zeros(t, packet.cols)

    b = global_blocks - 1
    ideal_dimension = (target_m - d) * (b - q + 1)
    kernel_dimension = target_m * global_blocks - t
    deficit = target_m * q + d * (b + 1 - q) - t
    assert kernel_dimension - ideal_dimension == deficit
    assert packet.rank() <= ideal_dimension < kernel_dimension


def check_power_optimization() -> None:
    alpha = sp.Rational(39, 40)
    beta = sp.Rational(3, 8)
    t = sp.Rational(27, 20)
    assert alpha + beta == t
    assert sp.Rational(6, 5) + beta == sp.Rational(63, 40)
    assert alpha + sp.Rational(3, 5) == sp.Rational(63, 40)
    assert sp.Rational(63, 40) > t

    stable_alpha = sp.Rational(23, 20)
    assert stable_alpha + sp.Rational(3, 5) == sp.Rational(7, 4)

    homogeneous_height = 2 * t - sp.Rational(9, 5)
    escape_height = 2 * t - sp.Rational(23, 20)
    assert homogeneous_height == sp.Rational(9, 10) < 1
    assert escape_height == sp.Rational(31, 20) > 1


def main() -> None:
    require_markers()
    check_explicit_principal_rank_bound()
    check_power_optimization()
    print("PASS: a single active Spencer multiplier has a principal-ideal rank deficit")


if __name__ == "__main__":
    main()


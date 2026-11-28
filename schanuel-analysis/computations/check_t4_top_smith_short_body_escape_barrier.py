"""Checks for the top-Smith short-body escape barrier audit."""

from fractions import Fraction
from itertools import product
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-TOP-SMITH-SHORT-BODY-ESCAPE-BARRIER-AUDIT.md"


def active_exponent_ledger():
    ambient = Fraction(9, 5)
    short_codim = Fraction(17, 10)
    selected_packet_rank = Fraction(3, 5)
    all_grid_rank = Fraction(33, 50)
    assert selected_packet_rank < all_grid_rank < short_codim < ambient
    assert short_codim - selected_packet_rank == Fraction(11, 10)
    assert short_codim - all_grid_rank == Fraction(26, 25)
    return ambient, short_codim, selected_packet_rank, all_grid_rank


def exact_linear_dimension_models():
    # If r<=C, a codimension-C short space can lie in the common exact kernel.
    d, C, r = 12, 5, 3
    # Coordinate model: H={x_0=...=x_(r-1)=0}; choose
    # S={x_0=...=x_(C-1)=0} subset H.
    dim_S = d - C
    dim_H = d - r
    assert r <= C
    assert dim_S <= dim_H

    # If r>C, the dimension inequality alone prevents containment.
    d, C, r = 12, 3, 5
    assert d - C > d - r
    return True


def half_coset_min_l1(d):
    """Minimum l1 norm in h+Z^d, h=(1/2,...,1/2)."""
    # It is enough to enumerate nearest integer shifts coordinatewise.
    best = None
    for shifts in product((-1, 0), repeat=d):
        norm = sum(abs(Fraction(1, 2) + z) for z in shifts)
        best = norm if best is None else min(best, norm)
    return best


def full_rank_modular_escape_counterexample():
    # Lambda=Z^d union (h+Z^d), Gamma=Z^d, K=the l1 unit ball.
    # The e_i give d independent points in K intersect Gamma.
    for d in range(3, 9):
        integer_short_rank = d
        assert integer_short_rank == d
        nonzero_coset_min = half_coset_min_l1(d)
        assert nonzero_coset_min == Fraction(d, 2)
        assert nonzero_coset_min > 1
    return True


def target_strengths_are_distinct():
    # Quotient labels 0,1,2: mere escape accepts either 1 or 2, while a
    # prescribed target accepts only its named label.
    observed = {0, 2}
    assert any(label != 0 for label in observed)
    assert 1 not in observed
    return True


def report_contract():
    text = REPORT.read_text(encoding="utf-8")
    required = [
        "MERE_NONZERO_QUOTIENT_ESCAPE_FROM_DIMENSION:        FALSE",
        "EXACT_LINEAR_ESCAPE_DIMENSION_THRESHOLD:            r_N>C_N",
        "ACTIVE_EXACT_LINEAR_THRESHOLD:                      FAILS_BY_N^(11/10)",
        "ALL_REAL_GRID_LEVELS_THRESHOLD:                     FAILS_BY_N^(26/25)",
        "must not be strengthened",
        "MODULAR_ESCAPE_FROM_SUCCESSIVE_MINIMA_ALONE:        FALSE",
        "lambda_esc(K;Lambda,Gamma)",
        "#(K_N intersect Lambda_N) > #(K_N intersect Gamma_N)",
        "TopSmithShortBodyEscape(N)",
        "random linear combinations",
        "T4-COMPATIBLE-PRIMITIVE-RESIDUE-COVERING-AUDIT.md",
        "T4-ORIGIN-PERIODIC-RETURN-SMITH-AUDIT.md",
        "SCHANUEL_PROVED:                                     FALSE",
    ]
    for marker in required:
        assert marker in text, marker


if __name__ == "__main__":
    active_exponent_ledger()
    exact_linear_dimension_models()
    full_rank_modular_escape_counterexample()
    target_strengths_are_distinct()
    report_contract()
    print("PASS: generic short-body geometry does not force top-Smith quotient escape")

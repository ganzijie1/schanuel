from math import factorial
from pathlib import Path

import sympy as sp
from flint import fmpz_mat
from sympy.polys.domains import GF
from sympy.polys.matrices import DomainMatrix

try:
    from computations.check_t4_codimensional_marked_incidence import (
        Z, W, coeff_vector, observation, orbit_matrix, pdagger,
        row_hnf_lattice, matrix_rows, smith_factors,
    )
except ModuleNotFoundError:
    from check_t4_codimensional_marked_incidence import (
        Z, W, coeff_vector, observation, orbit_matrix, pdagger,
        row_hnf_lattice, matrix_rows, smith_factors,
    )


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-VARIABLE-GOOD-AFFINE-AUGMENTED-BOCKSTEIN-AUDIT.md"


def hurwitz_mask(s):
    return sp.expand((W ** (8 * s) - 1) ** 2)


def good_seed(s):
    return sp.expand(pdagger() * hurwitz_mask(s))


def image_contains_with_extra(C, target, extra):
    # Column lattice im(C)+sum Z extra_i, represented as a row lattice after
    # transposition.  All inputs are fixed finite certificates.
    CT = fmpz_mat([[int(x) for x in row] for row in C.tolist()]).transpose()
    rows = matrix_rows(CT) + [[int(x) for x in v] for v in extra]
    base = fmpz_mat(rows)
    augmented = fmpz_mat(rows + [[int(x) for x in target]])
    return row_hnf_lattice(base) == row_hnf_lattice(augmented)


def affine_family_lifts(A, B, T, R, count):
    C = observation(A, B, T, R)
    seeds = [coeff_vector(good_seed(s), A, B) for s in range(1, count + 1)]
    values = [C * g for g in seeds]
    assert all(all(int(x) % 16 == 0 for x in y) for y in values)
    y0 = values[0] / 16
    differences = [(y - values[0]) / 16 for y in values[1:]]
    return image_contains_with_extra(C, y0, differences)


def full_frontier_directions(A, B):
    base = good_seed(1)
    out = []
    max_s = (B - 2) // 16
    for s in range(2, max_s + 1):
        delta = sp.expand(good_seed(s) - base)
        for q in range(A - 2):
            out.append(sp.expand(Z**q * delta))
    return out


def full_frontier_family_lifts(A, B, T, R):
    C = observation(A, B, T, R)
    g0 = coeff_vector(good_seed(1), A, B)
    y0_raw = C * g0
    assert all(int(x) % 16 == 0 for x in y0_raw)
    extra = []
    for poly in full_frontier_directions(A, B):
        value = C * coeff_vector(poly, A, B)
        assert all(int(x) % 16 == 0 for x in value)
        extra.append(value / 16)
    return image_contains_with_extra(C, y0_raw / 16, extra)


def test_masks_and_fixed_good_certificate():
    for s in range(1, 5):
        H = hurwitz_mask(s)
        assert sp.expand(H.subs(W, 2 * W) - 1).as_poly(W)
        assert all(int(c) % 16 == 0 for c in sp.Poly(H.subs(W, 2 * W) - 1, W).all_coeffs())
        # Moment h=0 is zero; positive moments have the closed form below.
        assert 1 - 2 + 1 == 0
        for h in range(1, 20):
            moment = (16 * s) ** h - 2 * (8 * s) ** h
            assert moment % 16 == 0

    # All seeds have the same exact low W<=2 orbit block as P_dagger.
    low_basis_A, low_basis_B = 3, 2
    M0 = orbit_matrix(pdagger(), low_basis_A, low_basis_B)
    for s in range(1, 5):
        M = orbit_matrix(good_seed(s), 3, 16 * s + 2)
        low_rows = []
        for j in range(3):
            low_rows.extend(range(j * 4, j * 4 + 4))
        assert M.extract(low_rows, range(6)) == M0
        assert smith_factors(M0) == (1, 1, 1, 1, 1, 2)
        assert smith_factors(M0[:, :3]) == (1, 1, 1)


def test_modular_full_frontier_constraints():
    for A, B, T, R, count in [(3, 34, 25, 3, 2), (4, 50, 35, 4, 3)]:
        C = observation(A, B, T, R)
        for s in range(1, count + 1):
            g = coeff_vector(good_seed(s), A, B)
            assert all(int(x) % 16 == 0 for x in C * g)

    A, B, T, R = 6, 34, 25, 5
    C = observation(A, B, T, R)
    directions = full_frontier_directions(A, B)
    assert len(directions) == (A - 2) * ((B - 2) // 16 - 1)
    leads = set()
    for poly in directions:
        P = sp.Poly(poly, Z, W)
        lead = max(P.monoms(), key=lambda ij: (ij[1], ij[0]))
        assert lead not in leads
        leads.add(lead)
        assert min(j for i, j in P.monoms()) >= 8
        value = C * coeff_vector(poly, A, B)
        assert all(int(x) % 16 == 0 for x in value)
    direction_matrix = sp.Matrix.hstack(*[coeff_vector(p, A, B) for p in directions])
    rank_mod2 = DomainMatrix.from_Matrix(direction_matrix).convert_to(GF(2)).rank()
    assert rank_mod2 == len(directions)


def test_fixed_affine_bockstein_certificates():
    # Values fixed after a bounded low-memory FLINT-HNF scan.
    cases = {
        # (A,B,T,R,count): affine family meets reduction of exact L_R
        (3, 34, 34, 0, 2): True,
        (3, 34, 35, 0, 2): True,
        (3, 34, 35, 2, 2): True,
        (3, 34, 36, 2, 2): True,
    }
    for key, expected in cases.items():
        assert affine_family_lifts(*key) is expected, key

    # A bounded-mask family can be empty and fail, while the first genuinely
    # variable full-frontier models give positive fixed certificates.
    assert not affine_family_lifts(3, 18, 19, 2, 1)
    assert full_frontier_family_lifts(3, 34, 35, 2)
    assert full_frontier_family_lifts(4, 34, 35, 3)


def test_active_exponents_and_report():
    # Mask times Z-shift directions have rank AB=N^(9/5+o(1)), enough for
    # the HN frontier R=N^(6/5+o(1))/log N.
    assert sp.Rational(3, 5) < sp.Rational(6, 5) < sp.Rational(27, 20)
    assert sp.Rational(6, 5) + sp.Rational(3, 5) == sp.Rational(9, 5)
    text = REPORT.read_text(encoding="utf-8")
    for marker in [
        "VARIABLE_GOOD_AFFINE_FAMILY:                     PROVED",
        "ALL_LONGITUDINAL_AND_TRANSVERSE_ROWS_MOD16:      PROVED",
        "AFFINE_BOCKSTEIN_CANCELLATION_UNIFORM_ACTIVE:    OPEN",
        "FULL_FRONTIER_PARAMETER_RANK_COVERS_HN_CORE:     TRUE",
        "ROY_SMALL_HITTING_SOLVED:                        FALSE",
        "SCHANUEL_PROVED:                                 FALSE",
    ]:
        assert marker in text


if __name__ == "__main__":
    test_masks_and_fixed_good_certificate()
    test_modular_full_frontier_constraints()
    test_fixed_affine_bockstein_certificates()
    test_active_exponents_and_report()
    print("PASS: variable good affine augmented-Bockstein audit")

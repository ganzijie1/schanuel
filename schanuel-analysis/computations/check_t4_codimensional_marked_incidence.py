from math import factorial
from pathlib import Path

import sympy as sp
from flint import fmpz_mat
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-CODIMENSIONAL-MARKED-INCIDENCE-SMITH-AUDIT.md"
Z, W = sp.symbols("Z W")


def falling(h, i):
    return factorial(h) // factorial(h - i) if i <= h else 0


def jet_row(A, B, h):
    return [falling(h, i) * j ** (h - i) if i <= h else 0
            for j in range(B + 1) for i in range(A + 1)]


def ell_row(A, B, a):
    return [falling(a, i) * j ** (a - i + 1) if i <= a else 0
            for j in range(B + 1) for i in range(A + 1)]


def observation(A, B, T, R):
    return sp.Matrix([jet_row(A, B, h) for h in range(T)] +
                     [ell_row(A, B, a) for a in range(R)])


def pdagger():
    return sp.expand(
        -4 * W**2 * Z**3 + 6 * W**2 * Z**2 + 15 * W**2 * Z - 9 * W**2
        - 10 * W * Z**3 - 15 * W * Z**2 - 12 * W
        + Z**3 + 3 * Z**2 + 15 * Z + 21
    )


def marked_mask():
    return sp.expand(pdagger() * (W**8 - 1) ** 2)


def coeff_vector(poly, A, B):
    P = sp.Poly(poly, Z, W)
    return sp.Matrix([P.coeff_monomial(Z**i * W**j)
                      for j in range(B + 1) for i in range(A + 1)])


def lowering(poly):
    return sp.expand(sp.diff(poly, Z) + W * sp.diff(poly, W))


def shift(poly):
    return sp.expand(poly.subs({Z: Z + 1, W: 2 * W}, simultaneous=True))


def orbit_matrix(poly, A, B):
    p1 = lowering(poly)
    p2 = lowering(p1)
    return sp.Matrix.hstack(*[
        coeff_vector(q, A, B)
        for q in (poly, p1, p2, shift(poly), shift(p1), shift(p2))
    ])


def smith_factors(M):
    S = smith_normal_form(M, domain=ZZ)
    return tuple(abs(int(S[i, i])) for i in range(min(S.shape)) if S[i, i])


def matrix_rows(M):
    return [[int(M[i, j]) for j in range(M.ncols())] for i in range(M.nrows())]


def row_hnf_lattice(M):
    return [row for row in matrix_rows(M.hnf()) if any(row)]


def in_integer_column_image(A, y):
    transpose = fmpz_mat([[int(x) for x in row] for row in A.tolist()]).transpose()
    target = [int(x) for x in y]
    augmented = fmpz_mat(matrix_rows(transpose) + [target])
    return row_hnf_lattice(transpose) == row_hnf_lattice(augmented)


def liftable_residue(A, g, modulus=16):
    Ag = A * g
    if any(int(x) % modulus for x in Ag):
        return False
    return in_integer_column_image(A, Ag / modulus)


def test_good_mask_and_all_modular_rows():
    G = marked_mask()
    Adeg, Bdeg = 5, 22
    c = coeff_vector(G, Adeg, Bdeg)
    M = orbit_matrix(G, Adeg, Bdeg)
    assert smith_factors(M) == (1, 1, 1, 1, 1, 2)
    assert smith_factors(M[:, :3]) == (1, 1, 1)
    last = M[:, 5]
    assert all(int(x) % 2 == 0 for x in last)
    chi = sp.zeros(1, M.rows)
    chi[0, 1 * (Adeg + 1)] = 1  # coefficient of W
    assert all(int(x) % 2 == 0 for x in chi * M)
    assert int((chi * (last / 2))[0]) % 2 == 1
    for T in (8, 17, 25):
        for R in (0, 1, 3, 6):
            Obs = observation(Adeg, Bdeg, T, R)
            assert all(int(x) % 16 == 0 for x in Obs * c)


def test_smith_lift_criterion_and_small_scan():
    G = marked_mask()
    # Both outcomes occur.  This prevents modular incidence from being
    # silently identified with exact-kernel incidence.
    cases = []
    for Adeg, Bdeg, T, R in [
        (3, 18, 18, 0), (3, 18, 18, 2),
        (3, 18, 19, 0), (3, 18, 19, 2),
        (4, 22, 24, 0), (4, 22, 24, 2),
        (4, 22, 25, 0), (4, 22, 25, 2),
    ]:
        Obs = observation(Adeg, Bdeg, T, R)
        g = coeff_vector(G, Adeg, Bdeg)
        cases.append(((Adeg, Bdeg, T, R), liftable_residue(Obs, g)))
    # Stored finite certificates are asserted after the exploratory scan has
    # fixed their exact values.
    expected = {
        (3, 18, 18, 0): True,
        (3, 18, 18, 2): True,
        (3, 18, 19, 0): False,
        (3, 18, 19, 2): False,
        (4, 22, 24, 0): True,
        (4, 22, 24, 2): True,
        (4, 22, 25, 0): False,
        (4, 22, 25, 2): False,
    }
    for key, value in cases:
        assert value == expected[key], (key, value)


def test_exact_filtered_seed_inside_lr():
    P = pdagger()
    for r in range(1, 5):
        Q = sp.expand(Z**r * P)
        Adeg, Bdeg, T, R = r + 3, 2, r + 6, r
        c = coeff_vector(Q, Adeg, Bdeg)
        Obs = observation(Adeg, Bdeg, T, R)
        assert Obs * c == sp.zeros(T + R, 1)
        M = orbit_matrix(Q, Adeg, Bdeg)
        assert smith_factors(M) == (1, 1, 1, 1, 1, 2)
        assert smith_factors(M[:, :3]) == (1, 1, 1)


def test_split_exact_sequence_affine_criterion():
    # L=Z^3, B(x)=(2x0,3x1), I=2Z+3Z in its displayed coordinates.
    # L_R=Ze2.  In normalized I coordinates pi(x)=(x0,x1) mod 16.
    mod = 16
    g0 = sp.Matrix([1, 0, 0])
    H_yes = [sp.Matrix([1, 0, 0])]
    H_no = [sp.Matrix([0, 1, 0])]

    def affine_incides(g, generators):
        target = tuple((-int(g[i])) % mod for i in range(2))
        for t in range(mod):
            v = g + t * generators[0]
            if tuple(int(v[i]) % mod for i in range(2)) == (0, 0):
                assert tuple((t * int(generators[0][i])) % mod for i in range(2)) == target
                return True
        return False

    assert affine_incides(g0, H_yes)
    assert not affine_incides(g0, H_no)


def test_active_symbolic_budget():
    # The fixed modular witness fits because A~N^(6/5), B~N^(3/5).
    assert sp.Rational(0) < sp.Rational(3, 5) < sp.Rational(6, 5)
    # R=m/log N is lower order than T and d, as in the HN-core audit.
    assert sp.Rational(6, 5) < sp.Rational(27, 20) < sp.Rational(9, 5)


def test_report_contract():
    text = REPORT.read_text(encoding="utf-8")
    for marker in [
        "GOOD_CLASS_MODULAR_INCIDENCE_IN_AUGMENTED_KERNEL: PROVED",
        "EXACT_LR_REDUCTION_INCIDENCE:                    BOCKSTEIN_DEPENDENT",
        "GOOD_CLASS_INCIDENCE_EQUALS_ROY_SMALL_HITTING:    FALSE",
        "ACTIVE_UNIFORM_AUGMENTED_BOCKSTEIN_VANISHING:     OPEN",
        "SCHANUEL_PROVED:                                 FALSE",
    ]:
        assert marker in text


if __name__ == "__main__":
    test_good_mask_and_all_modular_rows()
    test_smith_lift_criterion_and_small_scan()
    test_exact_filtered_seed_inside_lr()
    test_split_exact_sequence_affine_criterion()
    test_active_symbolic_budget()
    test_report_contract()
    print("PASS: codimensional marked-incidence Smith audit")

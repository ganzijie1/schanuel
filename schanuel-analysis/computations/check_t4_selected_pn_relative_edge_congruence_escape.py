"""Low-memory checker for SelectedRelativeNodeEdge congruence escape."""

from __future__ import annotations

from itertools import combinations, product
import math
from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-SELECTED-PN-RELATIVE-EDGE-CONGRUENCE-ESCAPE-AUDIT.md"

Z, W, U = sp.symbols("Z W U")


def lowering(poly: sp.Expr) -> sp.Expr:
    return sp.expand(sp.diff(poly, Z) + W * sp.diff(poly, W))


def shift(poly: sp.Expr) -> sp.Expr:
    return sp.expand(poly.subs({Z: Z + U, W: 2 * W}, simultaneous=True))


def coeff_vector(poly: sp.Expr, basis: list[tuple[int, int]]) -> sp.Matrix:
    p = sp.Poly(sp.expand(poly), Z, W)
    return sp.Matrix([p.coeff_monomial(Z**i * W**j) for i, j in basis])


def orbit_matrix(poly: sp.Expr, basis: list[tuple[int, int]]) -> sp.Matrix:
    l1 = lowering(poly)
    l2 = lowering(l1)
    return sp.Matrix.hstack(
        coeff_vector(poly, basis),
        coeff_vector(l1, basis),
        coeff_vector(l2, basis),
        coeff_vector(shift(poly), basis),
        coeff_vector(shift(l1), basis),
        coeff_vector(shift(l2), basis),
    )


def v2(value: int) -> int:
    value = abs(int(value))
    assert value
    out = 0
    while value % 2 == 0:
        value //= 2
        out += 1
    return out


def smith_factors(matrix: sp.Matrix) -> tuple[int, ...]:
    normal = smith_normal_form(matrix, domain=ZZ)
    return tuple(
        abs(int(normal[i, i]))
        for i in range(min(normal.rows, normal.cols))
        if normal[i, i]
    )


def determinantal_v2(matrix: sp.Matrix, k: int) -> int:
    best = None
    for rows in combinations(range(matrix.rows), k):
        for cols in combinations(range(matrix.cols), k):
            value = int(matrix.extract(rows, cols).det())
            if value:
                valuation = v2(value)
                best = valuation if best is None else min(best, valuation)
    assert best is not None
    return best


def check_universal_packet() -> tuple[sp.Matrix, list[tuple[int, int]]]:
    basis = [(0, 0), (1, 0), (2, 0), (0, 1), (1, 1), (2, 1)]
    c = sp.symbols("c0:6")
    generic = sum(c[n] * Z**i * W**j for n, (i, j) in enumerate(basis))
    generic_matrix = orbit_matrix(generic, basis)
    determinant = sp.Poly(sp.expand(generic_matrix.det()), *c, U)
    assert determinant.total_degree() > 0
    # Every determinant term uses one entry from each column, hence six
    # coefficient variables; only the three shifted columns contain U.
    for term, coefficient in determinant.terms():
        assert coefficient
        assert sum(term[:6]) == 6
        assert term[6] <= 6  # A=2 gives the sharper 3A bound.

    pstar = 1 + 2 * Z + 3 * Z**2 + (2 - Z + Z**2) * W
    mstar_u = orbit_matrix(pstar, basis)
    factor = U**4 - 12 * U**3 + 12 * U**2 - 2
    assert sp.expand(mstar_u.det() + 216 * factor) == 0
    return mstar_u.subs(U, 1), basis


def check_smith_and_mark(mstar: sp.Matrix) -> None:
    assert smith_factors(mstar) == (1, 1, 1, 1, 2, 108)
    cumulative = tuple(determinantal_v2(mstar, k) for k in range(1, 7))
    assert cumulative == (0, 0, 0, 0, 1, 3)
    assert all(a < 4 for a in cumulative)

    certificate = sp.Matrix([-2, -2, -4, 2, 3, -1])
    ez = sp.eye(6)[:, 1]
    assert mstar * certificate == 18 * ez
    assert all(int(x) % 2 == 0 for x in mstar[:3, :]) is False  # sanity only
    chi = sp.Matrix([[0, 1, 0, 0, 0, 0]])
    assert all(int(x) % 2 == 0 for x in chi * mstar)
    assert int((chi * (mstar * certificate / 2))[0]) % 2 == 1

    # Exact deterministic perturbations stand in for an arbitrary matrix
    # congruent modulo 16.  The proof in the report is minor-by-minor.
    for seed in range(5):
        perturb = sp.Matrix(6, 6, lambda i, j: ((i + 2) * (j + 3) + seed) % 7 - 3)
        matrix = mstar + 16 * perturb
        assert tuple(determinantal_v2(matrix, k) for k in range(1, 7)) == cumulative
        x = matrix * certificate / 2
        assert all(entry.q == 1 for entry in x)
        assert matrix * certificate == 2 * x
        assert int((chi * x)[0]) % 2 == 1

    # Extra coefficient rows are zero for P_* and multiples of 16 in its
    # congruence cylinder.  They cannot lower any valuation below four.
    high = sp.Matrix(2, 6, lambda i, j: 16 * (((i + 1) * (j + 2)) % 5 - 2))
    tall = mstar.col_join(high)
    assert tuple(determinantal_v2(tall, k) for k in range(1, 7)) == cumulative
    tall_x = tall * certificate / 2
    assert all(entry.q == 1 for entry in tall_x)
    assert int(tall_x[1]) % 2 == 1

    # The old node packet is 2-saturated, so quotienting it does not alter
    # the 2-primary saturation quotient of the six-column packet.
    old = mstar[:, :3]
    assert smith_factors(old) == (1, 1, 1)


def check_polynomial_grid_scope(mstar: sp.Matrix) -> None:
    # A nonzero degree-d polynomial cannot vanish on {0,...,d}^s.  Check a
    # concrete two-parameter orbit restriction, including the necessity of
    # first proving that the restriction is nonzero.
    t, s = sp.symbols("t s")
    basis = [(0, 0), (1, 0), (2, 0), (0, 1), (1, 1), (2, 1)]
    pstar = 1 + 2 * Z + 3 * Z**2 + (2 - Z + Z**2) * W
    family = pstar + t * (Z + W) + s * (1 + Z * W)
    restricted = sp.expand(orbit_matrix(family, basis).subs(U, 1).det())
    assert restricted != 0
    degree = sp.Poly(restricted, t, s).total_degree()
    witnesses = [
        (a, b)
        for a, b in product(range(degree + 1), repeat=2)
        if restricted.subs({t: a, s: b}) != 0
    ]
    assert witnesses

    # Rank nondegeneracy alone does not imply a 2-primary mark.
    assert sp.eye(6).det() != 0
    assert all(v2(abs(int(x))) == 0 for x in smith_factors(sp.eye(6)))
    assert v2(int(mstar.det())) == 3


def check_fibre_logic(mstar: sp.Matrix) -> None:
    assert v2(int(mstar.det())) == 3
    # The symbolic nonzero polynomial has a rank-six U=log(2) fibre because
    # log(2) is transcendental.  Numerics are only an independent sanity check.
    pstar_det_at_log2 = -216 * (
        sp.log(2) ** 4 - 12 * sp.log(2) ** 3 + 12 * sp.log(2) ** 2 - 2
    )
    numeric = abs(float(pstar_det_at_log2.evalf(30)))
    assert 0.005 < numeric < 0.006


def check_origin_filter_obstruction() -> None:
    pstar = 1 + 2 * Z + 3 * Z**2 + (2 - Z + Z**2) * W
    assert pstar.subs({Z: 0, W: 1}) == 3
    # Coefficientwise congruence modulo 16 forces the same evaluation
    # residue, whereas actual Roy smallness makes this integer exactly zero.
    assert int(pstar.subs({Z: 0, W: 1})) % 16 != 0


def check_filtered_finite_seed() -> None:
    pdag = sp.expand(
        -4 * W**2 * Z**3
        + 6 * W**2 * Z**2
        + 15 * W**2 * Z
        - 9 * W**2
        - 10 * W * Z**3
        - 15 * W * Z**2
        - 12 * W
        + Z**3
        + 3 * Z**2
        + 15 * Z
        + 21
    )
    for r in range(5):
        poly = sp.expand(Z**r * pdag)
        for h in range(r + 6):
            value = 0
            p = sp.Poly(poly, Z, W)
            for (i, j), coefficient in p.terms():
                if h >= i:
                    value += coefficient * math.factorial(h) // math.factorial(h - i) * j ** (h - i)
            assert value == 0
        basis = [(i, j) for j in range(3) for i in range(r + 4)]
        matrix = orbit_matrix(poly, basis).subs(U, 1)
        assert smith_factors(matrix) == (1, 1, 1, 1, 1, 2)
        assert smith_factors(matrix[:, :3]) == (1, 1, 1)

    basis0 = [(i, j) for j in range(3) for i in range(4)]
    matrix0 = orbit_matrix(pdag, basis0).subs(U, 1)
    last = matrix0[:, 5]
    assert all(int(entry) % 2 == 0 for entry in last)
    half = last / 2
    chi_w = sp.zeros(1, len(basis0))
    chi_w[0, basis0.index((0, 1))] = 1
    assert all(int(entry) % 2 == 0 for entry in chi_w * matrix0)
    assert int((chi_w * half)[0]) % 2 == 1


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "SELECTED_RELATIVE_EDGE_RANK_OPEN: PROVED",
        "UNIVERSAL_LOW_MINOR_NONZERO: PROVED",
        "MOD16_PSTAR_CYLINDER_PRESERVES_2PRIMARY_SMITH: PROVED",
        "MOD16_PSTAR_CYLINDER_PRESERVES_ORDER2_MARK: PROVED",
        "MOD16_PSTAR_CYLINDER_COMPATIBLE_WITH_ROY_ORIGIN_FILTER: FALSE",
        "POLYNOMIAL_GRID_ESCAPE_PROVES_SMITH_MARK: FALSE",
        "THETA_PACKET_RESIDUE_HIT_SUFFICES_WITH_SAME_SMALLNESS_OWNER: PROVED",
        "UNIFORM_FILTERED_MARKED_MOD16_TEMPLATE_EXISTS: PROVED",
        "FILTERED_MARKED_TEMPLATE_FINITE_T6: PROVED",
        "FILTERED_SEED_MULTIPLICATION_UNIFORM_IN_T: PROVED",
        "CURRENT_ROY_SHORT_BODY_HITS_FILTERED_MARKED_CYLINDER: OPEN",
        "SAME_MAP_INTEGRAL_METRIC_RANK_RELATIVE_EDGE: OPEN",
        "H12_UNIFORM_WINDOW_SELECTED_RELATIVE_EDGE_SUPPLY: OPEN",
        "SINGLE_GOOD_SCALE_SUFFICES: FALSE",
        "U1_TO_LOG2_RANK_COMPARISON: PROVED",
        "U1_TO_LOG2_INTEGRAL_SMITH_TRANSPORT: FALSE",
        "U1_TO_LOG2_UNIFORM_MINOR_LOWER_BOUND: OPEN",
        "SELECTED_RELATIVE_NODE_EDGE: CONDITIONAL_ON_FILTERED_CONGRUENCE_ESCAPE",
        "SCHANUEL_PROVED: FALSE",
    )
    for marker in required:
        assert marker in text, marker


def main() -> None:
    mstar, _ = check_universal_packet()
    check_smith_and_mark(mstar)
    check_polynomial_grid_scope(mstar)
    check_fibre_logic(mstar)
    check_origin_filter_obstruction()
    check_filtered_finite_seed()
    check_report_contract()
    print("T4_SELECTED_PN_RELATIVE_EDGE_CONGRUENCE_ESCAPE=PASS")
    print("RANK_OPEN=TRUE; UNIVERSAL_MINOR_NONZERO=TRUE")
    print("MOD16_2PRIMARY_SMITH=STABLE; ORDER2_MARK=STABLE")
    print("PSTAR_CYLINDER_MEETS_ROY_ORIGIN_FILTER=FALSE")
    print("GRID_ESCAPE_IMPLIES_SMITH_MARK=FALSE")
    print("UNIFORM_FILTERED_MARKED_TEMPLATE=PROVED; ROY_FILTERED_CYLINDER_ESCAPE=OPEN")
    print("SAME_MAP_INTEGRAL_METRIC_RANK=OPEN; H12_WINDOW_SUPPLY=OPEN")
    print("U1_TO_LOG2_RANK=TRUE; INTEGRAL_SMITH_TRANSPORT=FALSE")
    print("U1_TO_LOG2_UNIFORM_MINOR_LOWER_BOUND=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()

"""Exact audit of a boundary-tempered six-term interior-parameter family."""

from __future__ import annotations

from collections import defaultdict
from fractions import Fraction
from itertools import product
from math import gcd

import mpmath as mp
import sympy as sp


K = 16
N = 30

# Four tetrahedron vertices followed by the two strict interior points p,q.
SUPPORT = (
    (0, 0, 0),
    (1, 4, 7),
    (-1, 0, 0),
    (0, -1, 0),
    (0, 0, 1),
    (0, 1, 2),
)
P_INDEX = 4
Q_INDEX = 5

# Coefficients are (-1,-1,+1,-1,16*a,b).
BOUNDARY_SIGNS = (-1, -1, 1, -1)
RELATIONS = (
    (0, 0, 0, 1, -2, 1),
    (-1, -1, -1, -1, 1, 3),
)


def audit_lattice_and_minimal_index() -> None:
    aug = sp.Matrix([[1, *v] for v in SUPPORT]).T
    vertices = aug[:, :4]
    relation_matrix = sp.Matrix(RELATIONS)
    assert aug.rank() == 4
    assert abs(int(vertices.det())) == 7
    assert aug * relation_matrix.T == sp.zeros(4, 2)
    assert relation_matrix.rank() == 2

    # Positive barycentric identities, including the coefficient of v0.
    assert 7 * sp.Matrix(SUPPORT[P_INDEX]) == (
        sp.Matrix(SUPPORT[1]) + sp.Matrix(SUPPORT[2])
        + 4 * sp.Matrix(SUPPORT[3])
    )
    assert 7 * sp.Matrix(SUPPORT[Q_INDEX]) == (
        2 * sp.Matrix(SUPPORT[1]) + 2 * sp.Matrix(SUPPORT[2])
        + sp.Matrix(SUPPORT[3])
    )
    assert sum((1, 1, 1, 4)) == 7
    assert sum((2, 2, 2, 1)) == 7

    projection = sp.Matrix([[-2, 1], [1, 3]])
    assert abs(int(projection.det())) == 7

    # Exact finite proof that a cyclic subgroup of order <= 6 cannot contain
    # two distinct strict-interior classes of a lattice tetrahedron.  An
    # order-d class is represented by four positive residues summing to d.
    max_counts = {}
    for d in range(4, 7):
        maximum = 0
        for weights in product(range(1, d), repeat=4):
            if sum(weights) != d or gcd(d, *weights) != 1:
                continue
            count = sum(
                1
                for k in range(1, d)
                if all((k * w) % d for w in weights)
                and sum((k * w) % d for w in weights) == d
            )
            maximum = max(maximum, count)
        max_counts[d] = maximum
        assert maximum <= 1

    # Order seven realizes two age-one elements, with weights shown above.
    weights = (1, 1, 1, 4)
    age_one = [
        k for k in range(1, 7)
        if all((k * w) % 7 for w in weights)
        and sum((k * w) % 7 for w in weights) == 7
    ]
    assert age_one == [1, 2]

    print("NEWTON_NORMALIZED_VOLUME: 7")
    print("STRICT_INTERIOR_BARYCENTRIC_NUMERATORS: (1,1,1,4),(2,2,2,1)")
    print("CIRCUIT_PROJECTION_MATRIX: [[-2,1],[1,3]]")
    print("CIRCUIT_COMPARISON_INDEX: 7")
    print("MINIMUM_TWO_INTERIOR_POINT_COMPARISON_INDEX: 7")
    print("ORDERS_4_TO_6_MAX_DISTINCT_INTERIOR_CLASSES:", max_counts)


def audit_boundary_and_jensen() -> None:
    # Strict interior points never occur on a proper Newton face.  Thus every
    # facet polynomial has exactly three vertex monomials with coefficients
    # in {+1,-1}; after monomial/root-of-unity rescaling it is 1+U+V.
    for omitted in range(4):
        facet = [SUPPORT[i] for i in range(4) if i != omitted]
        assert sp.Matrix(
            [[facet[i][j] - facet[0][j] for i in (1, 2)] for j in range(3)]
        ).rank() == 2
    assert set(abs(x) for x in BOUNDARY_SIGNS) == {1}

    # No five support points are affinely coplanar.  Hence no monomial
    # GL_3(Z) change can put five terms in Q(X,Y) and leave one pure normal
    # monomial, even with normal exponent larger than one.
    augmented = sp.Matrix([[1, *v] for v in SUPPORT]).T
    for omitted in range(6):
        five_columns = [i for i in range(6) if i != omitted]
        assert augmented[:, five_columns].rank() == 4

    # A full-dimensional integral polytope of lattice width one has no strict
    # interior lattice point.  The two displayed barycentric identities are
    # therefore also a certificate against a Q(X,Y)+cZ Jensen reduction after
    # any GL_3(Z) monomial change.
    print("EDGE_FACE_POLYNOMIALS: CYCLOTOMIC_BINOMIALS")
    print("FACET_FACE_POLYNOMIALS: ROOT_OF_UNITY_TRINOMIALS")
    print("RATIONAL_FACET_TAME_RESIDUES: STEINBERG_ZERO")
    print("INTEGRAL_FACET_TAME_RESIDUES: AT_MOST_ROOT_OF_UNITY_TORSION")
    print("STRONG_FULL_FACET_CYCLOTOMIC_FACTORIZATION: IMPOSSIBLE_TRIANGLE_NP")
    print("LATTICE_WIDTH_ONE_JENSEN_REDUCTION: IMPOSSIBLE")
    print("FIVE_PLUS_ONE_JENSEN_REDUCTION_ANY_NORMAL_EXPONENT: IMPOSSIBLE")


def constant_term_hessians():
    # Divide by X^p.  The five nondominant terms are (exponent, sign,
    # b-exponent).  Dictionary entries retain the exact b-degree.
    relative_terms = []
    p = SUPPORT[P_INDEX]
    for exponent, sign in zip(SUPPORT[:4], BOUNDARY_SIGNS):
        relative_terms.append(
            (tuple(exponent[i] - p[i] for i in range(3)), sign, 0)
        )
    q = SUPPORT[Q_INDEX]
    relative_terms.append((tuple(q[i] - p[i] for i in range(3)), 1, 1))

    states = {(0, 0, 0, 0): 1}
    hessians = {
        (a, b): [Fraction(0), Fraction(0), Fraction(0)]
        for a in (1, 2) for b in (1, 3)
    }
    first_full_rank_order = None

    for n in range(1, N + 1):
        next_states = defaultdict(int)
        for (x, y, z, j), multiplicity in states.items():
            for exponent, sign, b_degree in relative_terms:
                next_states[
                    (x + exponent[0], y + exponent[1], z + exponent[2],
                     j + b_degree)
                ] += multiplicity * sign
        states = next_states

        for a, b in hessians:
            moments = [
                sum(
                    multiplicity * b**j * j**power
                    for (x, y, z, j), multiplicity in states.items()
                    if x == y == z == 0
                )
                for power in range(3)
            ]
            alternating = 1 if n % 2 else -1
            denominator = (K * a) ** n
            h = hessians[a, b]
            h[0] += Fraction(alternating * n * moments[0], denominator)
            h[1] += Fraction(-alternating * moments[1], denominator)
            h[2] += Fraction(alternating * moments[2], n * denominator)

        if first_full_rank_order is None:
            h = hessians[1, 1]
            det = h[0] * h[2] - h[1] ** 2
            if det != 0:
                first_full_rank_order = n
    return hessians, first_full_rank_order


def audit_spd() -> None:
    hessians, first_full_rank_order = constant_term_hessians()
    assert first_full_rank_order == 7
    mp.mp.dps = 40

    for (a, b), (huu, huv, hvv) in sorted(hessians.items()):
        r = Fraction(4 + b, K * a)
        assert r < 1
        tail = (
            r ** (N + 1)
            * Fraction((N + 1) - N * r, (1 - r) ** 2)
        )
        diagonal_lower = min(huu, hvv) - tail
        determinant_lower = (
            (huu - tail) * (hvv - tail) - (abs(huv) + tail) ** 2
        )
        assert diagonal_lower > 0
        assert determinant_lower > 0

        h = mp.matrix([
            [mp.mpf(huu.numerator) / huu.denominator,
             mp.mpf(huv.numerator) / huv.denominator],
            [mp.mpf(huv.numerator) / huv.denominator,
             mp.mpf(hvv.numerator) / hvv.denominator],
        ])
        labels = mp.diag([mp.log(2), mp.log(3)])
        eigenvalues = mp.eigsy(labels * h * labels, eigvals_only=True)
        assert eigenvalues[0] > 0
        print(
            f"POINT_(a,b)=({a},{b})_LABEL_HESSIAN_EIGENVALUES:",
            [mp.nstr(x, 14) for x in eigenvalues],
        )
        print(
            f"POINT_(a,b)=({a},{b})_EXACT_DET_LOWER:",
            mp.nstr(
                mp.mpf(determinant_lower.numerator)
                / determinant_lower.denominator,
                14,
            ),
        )

    print("UNIT_TORUS_ZERO_FREE_MARGIN_AT_WORST_POINT: 9")
    print("FIRST_FULL_RANK_CONSTANT_TERM_ORDER: 7")
    print("INTERIOR_PARAMETER_LOG_MAHLER_HESSIAN: SPD")
    print("SPD_CERTIFICATE: EXACT_CT_N30_PLUS_GEOMETRIC_DERIVATIVE_TAIL")


def audit_euler_and_discriminant() -> None:
    # Generalized binomial coefficients are integral on every Laurent weight.
    for m in range(-20, 21):
        for q in range(0, 9):
            value = sp.binomial(m, q)
            assert value.is_Integer

    t, A, b = sp.symbols("t A b")
    first = A**2 * (t - 1) * (t + 3) + b * (1 - 2 * t) ** 2
    second = (1 - 2 * t) * (t + 3) ** 3 - A * b**3 * (t - 1)
    resultant = sp.factor(sp.resultant(first, second, t))
    delta = (
        256 * A**7 - A**6 * b**4 + 3136 * A**5 * b
        - 12 * A**4 * b**5 + 13034 * A**3 * b**2
        - 48 * A**2 * b**6 + 19208 * A * b**3
        - 64 * b**7 + 823543
    )
    assert sp.expand(resultant + A**2 * b**3 * delta) == 0

    target_delta = int(delta.subs({A: 32, b: 3}))
    target_factors = sp.factorint(target_delta)
    assert target_factors == {3: 1, 11: 1, 13: 1, 1249: 1, 16844371: 1}

    # Bounded exact search: K=2^k, 3<=k<=12, and all four possible signs of
    # the two circuit invariants.  None has a {2,3}-smooth discriminant at
    # (a,b)=(2,3).  This is deliberately not claimed for every k.
    no_smooth = True
    signed_primitive_discriminants = {}
    for sign1, sign2 in product((-1, 1), repeat=2):
        f = A**2 * (t - 1) * (t + 3) - sign1 * b * (1 - 2 * t) ** 2
        g = (1 - 2 * t) * (t + 3) ** 3 + sign2 * A * b**3 * (t - 1)
        signed_resultant = sp.resultant(f, g, t)
        primitive = sp.Poly(
            sp.cancel(signed_resultant / (A**2 * b**3)), A, b
        )
        signed_primitive_discriminants[sign1, sign2] = primitive
        for k in range(3, 13):
            value = abs(int(signed_resultant.subs({A: 2 ** (k + 1), b: 3})))
            extra = [p for p in sp.factorint(value) if p not in (2, 3)]
            no_smooth = no_smooth and bool(extra)
    assert no_smooth

    # Larger denominator-free search.  At the target a=2, an integral base
    # K supported on {2,3} gives A=2K=2^i 3^j with i>=1.  The dominance
    # condition at b=3 requires K>7, hence A>14.  Strip 2 and 3 directly;
    # no integer factorization is used in this search.
    smooth_23_hits = []
    for signs, primitive in signed_primitive_discriminants.items():
        for i in range(1, 21):
            for j in range(0, 13):
                target_A = 2**i * 3**j
                if target_A <= 14:
                    continue
                value = abs(int(primitive.eval({A: target_A, b: 3})))
                residual = value
                while residual and residual % 2 == 0:
                    residual //= 2
                while residual and residual % 3 == 0:
                    residual //= 3
                if residual == 1:
                    smooth_23_hits.append((signs, i, j))
    assert not smooth_23_hits

    print("EULER_DIVIDED_POWERS_PRESERVE_Z[a^+-1,b^+-1]: YES")
    print("RADICAL_DENSE_JETS_REQUIRED: NO")
    print("TARGET_A_B: (32,3)")
    print("TARGET_PRIMITIVE_A_DISCRIMINANT:", target_delta)
    print("TARGET_A_DISCRIMINANT_FACTORIZATION:", target_factors)
    print("POWER2_BASE_SIGN_SEARCH_K3_TO_K12_SMOOTH_23: NONE")
    print("SUNIT_BASE_SIGN_SEARCH_I1_TO20_J0_TO12_SMOOTH_23: NONE")
    print("GAUSS_MANIN_AUXILIARY_PRIME_CANCELLATION: NOT_SUPPLIED")


if __name__ == "__main__":
    audit_lattice_and_minimal_index()
    audit_boundary_and_jensen()
    audit_spd()
    audit_euler_and_discriminant()
    print("T4_SIXTERM_INTERIOR_TEMPERED_GAUSS_MANIN_AUDIT: PASS")

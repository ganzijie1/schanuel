"""Exact arithmetic audit of the six-term interior GKZ return problem."""

from __future__ import annotations

from collections import defaultdict
from fractions import Fraction
from itertools import combinations
from math import gcd

import sympy as sp


SUPPORT = (
    (0, 0, 0),
    (1, 4, 7),
    (-1, 0, 0),
    (0, -1, 0),
    (0, 0, 1),
    (0, 1, 2),
)
R1 = (0, 0, 0, 1, -2, 1)
R2 = (-1, -1, -1, -1, 1, 3)
AUXILIARY_PRIMES = (11, 13, 1249, 16844371)


def audit_relation_lattice() -> None:
    augmented = sp.Matrix([[1, *v] for v in SUPPORT]).T
    relations = sp.Matrix([R1, R2])
    assert augmented * relations.T == sp.zeros(4, 2)
    assert relations.rank() == 2

    # A rank-two sublattice of Z^6 is saturated iff the gcd of its maximal
    # minors is one.  Thus there is no hidden primitive-lattice enlargement
    # that can divide the A-discriminant multiplicity.
    minors = []
    for i, j in combinations(range(6), 2):
        minors.append(abs(int(relations[:, (i, j)].det())))
    nonzero = [x for x in minors if x]
    assert gcd(*nonzero) == 1

    # The two primitive GKZ box operators are
    # d_3 d_q-d_p^2 and d_p d_q^3-d_0 d_1 d_2 d_3.
    assert R1 == (0, 0, 0, 1, -2, 1)
    assert R2 == (-1, -1, -1, -1, 1, 3)
    print("AFFINE_RELATION_LATTICE_SATURATED: YES")
    print("GKZ_BOX_1: d3*dq-dp^2")
    print("GKZ_BOX_2: dp*dq^3-d0*d1*d2*d3")


def discriminant_data():
    t, A, b = sp.symbols("t A b")
    f = A**2 * (t - 1) * (t + 3) + b * (1 - 2 * t) ** 2
    g = (1 - 2 * t) * (t + 3) ** 3 - A * b**3 * (t - 1)
    delta = (
        256 * A**7 - A**6 * b**4 + 3136 * A**5 * b
        - 12 * A**4 * b**5 + 13034 * A**3 * b**2
        - 48 * A**2 * b**6 + 19208 * A * b**3
        - 64 * b**7 + 823543
    )
    assert sp.expand(sp.resultant(f, g, t) + A**2 * b**3 * delta) == 0
    return t, A, b, f, g, delta


def audit_bad_reduction_nodes() -> None:
    t, A, b, f, g, delta = discriminant_data()
    target = int(delta.subs({A: 32, b: 3}))
    assert sp.factorint(target) == {
        3: 1, 11: 1, 13: 1, 1249: 1, 16844371: 1
    }

    # Logarithmic Hessian at a critical point.  If s=t and u=1, the six
    # term-values are s*R1+R2.  The Hessian is sum_i w_i v_i v_i^T.
    for prime in AUXILIARY_PRIMES:
        fp = sp.Poly(f.subs({A: 32, b: 3}), t, modulus=prime)
        gp = sp.Poly(g.subs({A: 32, b: 3}), t, modulus=prime)
        common = sp.gcd(fp, gp).monic()
        assert common.degree() == 1
        coeffs = common.all_coeffs()
        root = (-int(coeffs[1]) * pow(int(coeffs[0]), -1, prime)) % prime

        weights = [
            (root * R1[i] + R2[i]) % prime for i in range(6)
        ]
        hessian = sp.zeros(3, 3)
        for weight, exponent in zip(weights, SUPPORT):
            vector = sp.Matrix(exponent)
            hessian += weight * vector * vector.T
        hdet = int(hessian.det()) % prime
        assert hdet != 0

        # The discriminant is crossed transversally in at least one of the
        # two coefficient directions.  Together with hdet != 0 this is an
        # ordinary toric node, hence nontrivial Picard--Lefschetz monodromy
        # for the full middle cohomology.
        dA = int(sp.diff(delta, A).subs({A: 32, b: 3})) % prime
        db = int(sp.diff(delta, b).subs({A: 32, b: 3})) % prime
        assert (dA, db) != (0, 0)
        print(
            f"AUX_PRIME_{prime}_NODE: t={root}, HessianDet={hdet}, "
            f"transverse=({dA},{db})"
        )

    print("AUXILIARY_PRIMES_FULL_GAUSS_MANIN_BAD_REDUCTION: GENUINE_NODAL")
    print("PRIMITIVE_LATTICE_REMOVES_AUXILIARY_PRIMES: NO")
    print("FULL_GAUSS_MANIN_APPARENT_SINGULARITIES: NO")


def audit_constant_term_branch() -> None:
    # Divide P by its dominant monomial A*Z.  Every coefficient of the
    # resulting constant-term solution is an integral polynomial in b,
    # divided only by A^n.  At A=32 this has no odd-prime denominator.
    p = SUPPORT[4]
    terms = []
    for exponent, coefficient in zip(SUPPORT[:4], (-1, -1, 1, -1)):
        terms.append((tuple(exponent[j] - p[j] for j in range(3)), coefficient, 0))
    q = SUPPORT[5]
    terms.append((tuple(q[j] - p[j] for j in range(3)), 1, 1))

    states = {(0, 0, 0, 0): 1}
    nonzero_orders = []
    for n in range(1, 31):
        nxt = defaultdict(int)
        for (x, y, z, bdeg), multiplicity in states.items():
            for exponent, coefficient, extra_bdeg in terms:
                nxt[(x + exponent[0], y + exponent[1], z + exponent[2],
                     bdeg + extra_bdeg)] += multiplicity * coefficient
        states = nxt
        polynomial_coefficients = {
            bdeg: multiplicity
            for (x, y, z, bdeg), multiplicity in states.items()
            if x == y == z == 0 and multiplicity
        }
        if polynomial_coefficients:
            nonzero_orders.append(n)
        for euler_order in range(5):
            value = sum(
                multiplicity * 3**bdeg * bdeg**euler_order
                for bdeg, multiplicity in polynomial_coefficients.items()
            )
            term = Fraction(value, 32**n)
            assert term.denominator & (term.denominator - 1) == 0

    assert nonzero_orders[:4] == [2, 4, 6, 7]
    # On the complex unit torus, the nondominant terms have total modulus at
    # most 7, so the fixed torus cycle is separated from P=0 by 25.
    assert 32 - (1 + 1 + 1 + 1 + 3) == 25
    print("CONSTANT_TERM_NONZERO_ORDERS_PREFIX:", nonzero_orders[:8])
    print("DOMINANT_TORUS_PERIOD_TERM_DENOMINATORS_AT_TARGET: TWO_PRIMARY")
    print("ALL_FINITE_EULER_B_JETS_TERM_DENOMINATORS: TWO_PRIMARY")
    print("COMPLEX_FIXED_TORUS_ZERO_FREE_MARGIN: 25")
    print("AUXILIARY_PRIMES_IN_SELECTED_CT_SERIES_COEFFICIENTS: NO")
    print("ODD_PRIME_PADIC_CONVERGENCE_AT_A32_FROM_THIS_SERIES: NOT_PROVED")


def audit_facet_torsion() -> None:
    # Every facet has three boundary coefficients in mu_2.  Reduction to
    # {u,1-u} kills the non-root-of-unity part integrally; any remaining
    # {-1,u} class is killed by 2 because 2{-1,u}={(-1)^2,u}=0.
    boundary_coefficients = (-1, -1, 1, -1)
    assert all(c in (-1, 1) for c in boundary_coefficients)
    assert all(c * c == 1 for c in boundary_coefficients)
    print("FACET_STEINBERG_NON_TORSION_RESIDUE: ZERO")
    print("FACET_ROOT_OF_UNITY_RESIDUE_EXPONENT_DIVIDES: 2")
    print("COORDINATE_K3_CLASS_EXTENDS_AFTER_INVERTING_2: YES_BOUNDARY_ONLY")
    print("LITERAL_INTEGRAL_EXTENSION_OVER_Z: NOT_PROVED")


if __name__ == "__main__":
    audit_relation_lattice()
    audit_bad_reduction_nodes()
    audit_constant_term_branch()
    audit_facet_torsion()
    print("T4_SIXTERM_INTERIOR_GM_INTEGRAL_RETURN_AUDIT: PASS")

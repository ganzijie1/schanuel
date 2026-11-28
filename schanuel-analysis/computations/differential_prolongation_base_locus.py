"""Exact counterexamples to a one-node first-prolongation height bound."""

from __future__ import annotations

import sympy as sp

from tropical_plucker_scan import primitive_plucker_profile, prolongation_matrix_from_rows


T, Z, W = sp.symbols("T Z W")


def quotient_defect(rows: sp.Matrix) -> int:
    full = prolongation_matrix_from_rows(rows)
    profile_b = primitive_plucker_profile(full[1:, :], T)
    profile_a = primitive_plucker_profile(full, T)
    return profile_b["primitive_degree"] - profile_a["primitive_degree"]


def veronese_pencil(additive_degree: int) -> sp.Matrix:
    values = list(range(additive_degree + 1))
    vandermonde = sp.Matrix(
        [[value**power for value in values] for power in range(additive_degree + 1)]
    )
    pencil = (
        vandermonde
        * sp.diag(*[T - value for value in values])
        * vandermonde.inv()
    ).T
    denominator = sp.ilcm(*(sp.denom(entry) for entry in pencil))
    return sp.expand(denominator * pencil)


def arbitrary_pencil_counterexamples() -> None:
    for additive_degree in (1, 2, 3):
        rows = veronese_pencil(additive_degree)
        current = quotient_defect(rows)
        print(f"Veronese pencil A={additive_degree}: defect={current} height=1")
        assert current == additive_degree


PENCIL = sp.expand(
    48 * T * W**2 * Z**2
    + 40 * T * W**2 * Z
    + 32 * T * W**2
    + 24 * T * W * Z**2
    + 16 * T * W * Z
    + 8 * T * W
    - 168 * T * Z**2
    - 3384 * T * Z
    + 3336 * T
    - 382 * W**2 * Z**2
    + 1199 * W**2 * Z
    - 619 * W**2
    + 632 * W * Z**2
    - 5880 * W * Z
    + 4144 * W
    + 3240 * Z**2
    + 3628 * Z
    - 5812
)


def derivative_rows(node: int, count: int = 4) -> tuple[sp.Matrix, list[sp.Poly]]:
    derivatives = []
    current = PENCIL
    for _ in range(count):
        derivatives.append(sp.Poly(sp.expand(current.subs(W, node)), Z))
        current = sp.expand(sp.diff(current, Z) + W * sp.diff(current, W))
    rows = sp.Matrix(
        [
            [derivatives[k].coeff_monomial(Z**degree) for k in range(count)]
            for degree in range(3)
        ]
    )
    return rows, derivatives


def genuine_differential_counterexample() -> None:
    rows_2, derivatives_2 = derivative_rows(2)
    rows_3, _ = derivative_rows(3)

    generic_gcd = derivatives_2[0]
    for derivative in derivatives_2[1:]:
        generic_gcd = sp.gcd(generic_gcd, derivative)
    assert generic_gcd.degree() == 0

    for value in range(3):
        specialized = [sp.Poly(item.as_expr().subs(T, value), Z) for item in derivatives_2]
        common = specialized[0]
        for item in specialized[1:]:
            common = sp.gcd(common, item)
        assert common.degree() >= 1 and common.eval(value) == 0

    defect_2 = quotient_defect(rows_2)
    defect_3 = quotient_defect(rows_3)
    joint_defect = quotient_defect(rows_2.row_join(rows_3))
    print(
        f"genuine D-jets: c=2 defect={defect_2}, c=3 defect={defect_3}, "
        f"joint defect={joint_defect}"
    )
    assert defect_2 == 2
    assert defect_3 == -1
    assert joint_defect == -1


def aligned_two_node_counterexample() -> None:
    """Two fixed nodes still fail when their contact roots are aligned."""
    additive_degree, multiplicative_degree, count = 2, 4, 4
    monomials = [
        Z**i * W**j
        for j in range(multiplicative_degree + 1)
        for i in range(additive_degree + 1)
    ]
    pencil_basis = monomials + [T * monomial for monomial in monomials]
    constraints = []
    for value in range(3):
        for node in (2, 3):
            current = pencil_basis
            for _ in range(count):
                constraints.append(
                    [item.subs({T: value, Z: value, W: node}) for item in current]
                )
                current = [
                    sp.expand(sp.diff(item, Z) + W * sp.diff(item, W))
                    for item in current
                ]
    constraint_matrix = sp.Matrix(constraints)
    kernel = constraint_matrix.nullspace()
    assert len(kernel) == 6
    vector = sum(
        ((index + 1) * item for index, item in enumerate(kernel)),
        sp.zeros(len(pencil_basis), 1),
    )
    denominator = sp.ilcm(*(sp.denom(entry) for entry in vector))
    polynomial = sp.expand(
        sum(
            entry * denominator * basis_item
            for entry, basis_item in zip(vector, pencil_basis)
        )
    )

    derivatives = []
    current = polynomial
    for _ in range(count):
        derivatives.append(current)
        current = sp.expand(sp.diff(current, Z) + W * sp.diff(current, W))

    node_rows = []
    for node in (2, 3):
        specialized = [sp.Poly(item.subs(W, node), Z) for item in derivatives]
        node_rows.append(
            sp.Matrix(
                [
                    [
                        specialized[k].coeff_monomial(Z**degree)
                        for k in range(count)
                    ]
                    for degree in range(additive_degree + 1)
                ]
            )
        )
    joint_defect = quotient_defect(node_rows[0].row_join(node_rows[1]))
    print(f"aligned c=2,3 contacts: joint defect={joint_defect} height=1")
    assert joint_defect == 2


if __name__ == "__main__":
    arbitrary_pencil_counterexamples()
    genuine_differential_counterexample()
    aligned_two_node_counterexample()

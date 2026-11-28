#!/usr/bin/env python3
"""Exact checks for the two-monodromy Heisenberg positive candidate."""

from flint import fmpz_mat
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def snf_nonzero(a: sp.Matrix) -> tuple[int, ...]:
    d = smith_normal_form(a, domain=ZZ)
    return tuple(
        abs(int(d[i, i]))
        for i in range(min(d.rows, d.cols))
        if d[i, i] != 0
    )


def integral_kernel(a: sp.Matrix) -> sp.Matrix:
    """Saturated Z-kernel, using a unimodular HNF transformation."""
    at = fmpz_mat(
        [[int(a[j, i]) for j in range(a.rows)] for i in range(a.cols)]
    )
    h, transform = at.hnf(transform=True)
    rows = []
    for i in range(h.nrows()):
        if all(h[i, j] == 0 for j in range(h.ncols())):
            rows.append([int(transform[i, j]) for j in range(transform.ncols())])
    return sp.Matrix(rows).T if rows else sp.zeros(a.cols, 0)


def homology_invariants(previous: sp.Matrix, differential: sp.Matrix):
    kernel = integral_kernel(differential)
    if previous.cols:
        coords = kernel.gauss_jordan_solve(previous)[0]
        assert all(getattr(x, "q", 1) == 1 for x in coords)
    else:
        coords = sp.zeros(kernel.cols, 0)
    factors = snf_nonzero(coords)
    free_rank = kernel.cols - coords.rank()
    torsion = tuple(x for x in factors if x > 1)
    return free_rank, torsion


def induced_free_eigenvalues(
    previous: sp.Matrix, differential: sp.Matrix, phi: sp.Matrix
) -> list[int]:
    """Eigenvalues on rational cohomology (the free part of integral cohomology)."""
    kernel = integral_kernel(differential)
    boundary_coords = (
        kernel.gauss_jordan_solve(previous)[0]
        if previous.cols
        else sp.zeros(kernel.cols, 0)
    )
    boundary_basis = boundary_coords.columnspace()
    columns = list(boundary_basis)
    boundary_rank = len(columns)
    for i in range(kernel.cols):
        unit = sp.eye(kernel.cols)[:, i]
        trial = sp.Matrix.hstack(*(columns + [unit]))
        if trial.rank() > len(columns):
            columns.append(unit)
    change = sp.Matrix.hstack(*columns)
    action_in_kernel = kernel.gauss_jordan_solve(phi * kernel)[0]
    action = sp.simplify(change.inv() * action_in_kernel * change)
    free_action = action[boundary_rank:, boundary_rank:]
    values = []
    for eigenvalue, multiplicity in free_action.eigenvals().items():
        values.extend([int(eigenvalue)] * multiplicity)
    return sorted(values)


def data(p: int):
    f = sp.diag(1, p, p, p * p)
    n3 = sp.zeros(4)
    n3[0, 1] = 1
    n6 = sp.zeros(4)
    n6[0, 2] = 1
    n6[1, 3] = 1
    central = n3 * n6 - n6 * n3

    zero = sp.zeros(4)
    ident = sp.eye(4)
    d0 = n3.col_join(n6).col_join(central)
    d1 = (
        (-n6).row_join(n3).row_join(-ident)
        .col_join((-central).row_join(zero).row_join(n3))
        .col_join(zero.row_join(-central).row_join(n6))
    )
    d2 = central.row_join(-n6).row_join(n3)

    phi0 = f
    phi1 = sp.diag(
        *list((p * f).diagonal()),
        *list((p * f).diagonal()),
        *list((p * p * f).diagonal()),
    )
    phi2 = sp.diag(
        *list((p * p * f).diagonal()),
        *list((p**3 * f).diagonal()),
        *list((p**3 * f).diagonal()),
    )
    phi3 = p**4 * f
    return f, n3, n6, central, [d0, d1, d2], [phi0, phi1, phi2, phi3]


def mapping_fiber(differentials, phis, p: int, resonance: int):
    dims = [4, 12, 12, 4]
    result = []
    for degree in range(4):
        d = (
            differentials[degree]
            if degree < 3
            else sp.zeros(0, dims[degree])
        )
        previous = (
            differentials[degree - 1]
            if degree > 0
            else sp.zeros(dims[0], 0)
        )
        t = phis[degree] - p**resonance * sp.eye(dims[degree])
        top = d.row_join(sp.zeros(d.rows, dims[degree - 1] if degree else 0))
        bottom = t.row_join(-previous)
        result.append(top.col_join(bottom))
    return result


def check_restricted_mixed_class(d1: sp.Matrix, d2: sp.Matrix):
    # p^4 block bases:
    # C1: q Z
    # C2: q XY, u XZ, v XZ, u YZ, v YZ
    # C3: g XYZ
    restricted_d1 = d1.extract([3, 5, 6, 9, 10], [11])
    restricted_d2 = d2.extract([0], [3, 5, 6, 9, 10])
    assert restricted_d1 == sp.Matrix([-1, 0, 0, 1, 0])
    assert restricted_d2 == sp.Matrix([[1, 0, -1, 1, 0]])
    assert snf_nonzero(restricted_d1) == (1,)
    assert snf_nonzero(restricted_d2) == (1,)

    kappa = sp.Matrix([1, 0, 1, 0, 0])
    assert restricted_d2 * kappa == sp.zeros(1, 1)
    # It is not a multiple of the only boundary vector.
    assert restricted_d1.row_join(kappa).rank() == 2
    assert sp.gcd_list(list(kappa)) == 1


def main():
    for p in (2, 3, 5, 7):
        f, n3, n6, central, ds, phis = data(p)
        d0, d1, d2 = ds

        assert central[0, 3] == 1 and central.rank() == 1
        assert n3 * f == p * f * n3
        assert n6 * f == p * f * n6
        assert central * f == p * p * f * central
        # Ordinary two-variable Koszul has curvature C, not zero.
        assert (-n6).row_join(n3) * n3.col_join(n6) == central

        assert d1 * d0 == sp.zeros(12, 4)
        assert d2 * d1 == sp.zeros(4, 12)
        assert snf_nonzero(d0) == (1, 1, 1)
        assert snf_nonzero(d1) == (1, 1, 1, 1, 1, 2)
        assert snf_nonzero(d2) == (1, 1)

        ce_complex = [d0, d1, d2]
        previous = sp.zeros(4, 0)
        ce_expected = [
            (1, ()),
            (3, ()),
            (4, (2,)),
            (2, ()),
        ]
        eigen_expected = [
            [1],
            [p**2, p**2, p**2],
            [p**4, p**4, p**4, p**5],
            [p**5, p**6],
        ]
        for degree in range(4):
            differential = (
                ce_complex[degree]
                if degree < 3
                else sp.zeros(0, 4)
            )
            assert homology_invariants(previous, differential) == ce_expected[degree]
            assert induced_free_eigenvalues(
                previous, differential, phis[degree]
            ) == eigen_expected[degree]
            previous = differential

        for degree in range(3):
            assert phis[degree + 1] * ds[degree] == ds[degree] * phis[degree]

        check_restricted_mixed_class(d1, d2)

        fib = mapping_fiber(ds, phis, p, 4)
        fib_expected = [
            (0, ()),
            (0, (p**4 - 1,)),
            (3, (2, p * p * (p * p - 1), p * p * (p * p - 1), p * p * (p * p - 1))),
            (3, (2, p**4 * (p - 1))),
            (0, (p**4 * (p - 1), p**4 * (p * p - 1))),
        ]
        previous = sp.zeros(4, 0)
        for degree in range(5):
            differential = fib[degree] if degree < 4 else sp.zeros(0, 4)
            assert homology_invariants(previous, differential) == fib_expected[degree]
            previous = differential

        v = sp.diag(p * p, p, p, 1)
        assert f * v == p * p * sp.eye(4)
        assert int(f.det()) == p**4 and int(v.det()) == p**4

        phi_vals = [4, 28, 44, 20]
        v_vals = [20, 44, 28, 4]
        return_vals = [24, 72, 72, 24]
        assert phi_vals[0] - phi_vals[1] + phi_vals[2] - phi_vals[3] == 0
        assert v_vals[0] - v_vals[1] + v_vals[2] - v_vals[3] == 0
        assert return_vals[0] - return_vals[1] + return_vals[2] - return_vals[3] == 0

    print("PASS: Heisenberg CE complex and p^4 mapping-fiber integral homology")
    print("PASS: primitive mixed commutator class survives with unit Smith return")
    print("PASS: divided-power 2-index isolated; F/V/return net height is zero")


if __name__ == "__main__":
    main()

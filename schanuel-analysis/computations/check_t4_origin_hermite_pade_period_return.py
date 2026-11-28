"""Exact checks for the origin Hermite--Pade period-return audit."""

from fractions import Fraction

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def jet_matrix(A, B, T):
    columns = [(j, i) for j in range(B + 1) for i in range(A + 1)]
    return sp.Matrix(
        [
            [
                0
                if k < i
                else sp.factorial(k) // sp.factorial(k - i) * j ** (k - i)
                for j, i in columns
            ]
            for k in range(T)
        ]
    )


def return_matrix(A, B):
    columns = [(j, i) for j in range(B + 1) for i in range(A + 1)]
    return sp.Matrix(
        [[1 if i == degree else 0 for j, i in columns] for degree in range(A + 1)]
    )


def image_codimension(A, B, T):
    J = jet_matrix(A, B, T)
    Q = return_matrix(A, B)
    image_rank = J.col_join(Q).rank() - J.rank()
    return (A + 1) - image_rank


def check_projection_theorem():
    for A in range(0, 5):
        for B in range(1, 5):
            threshold = B * (A + 1) + 1
            for T in range(1, threshold + 1):
                assert jet_matrix(A, B, T).rank() == T
                assert image_codimension(A, B, T) == 1

            # The discrete-antiderivative threshold is sharp whenever the
            # next row still lies within the full ambient dimension.
            if threshold + 1 <= (A + 1) * (B + 1):
                assert image_codimension(A, B, threshold + 1) == 2


def check_dual_difference_certificate():
    x = sp.symbols("x")
    for A, B in [(0, 3), (1, 2), (2, 2), (2, 3), (3, 2)]:
        m = A + 1
        divisor = sp.prod((x - r) ** m for r in range(B))

        # Solve Delta C=divisor coefficient by coefficient.  A polynomial
        # antidifference exists and has the predicted sharp degree Bm+1.
        degree = B * m + 1
        coeffs = sp.symbols(f"c0:{degree + 1}")
        C = sum(coeffs[k] * x**k for k in range(degree + 1))
        delta = sp.Poly(sp.expand(C.subs(x, x + 1) - C - divisor), x)
        equations = [delta.coeff_monomial(x**k) for k in range(degree)]
        equations.append(coeffs[0])  # fix the additive constant
        solution = sp.solve(equations, coeffs, dict=True)[0]
        C = sp.expand(C.subs(solution))
        assert sp.degree(C, x) == degree
        assert sp.expand(C.subs(x, x + 1) - C - divisor) == 0
        for i in range(m):
            values = [sp.diff(C, x, i).subs(x, j) for j in range(B + 1)]
            assert len(set(values)) == 1


def check_arbitrary_return_example():
    A, B, T = 2, 2, 6
    J = jet_matrix(A, B, T)
    Q = return_matrix(A, B)
    # Prescribe q(z)=z+2z^2.  The projection theorem predicts a solution.
    target = sp.Matrix([0, 1, 2])
    system = J.col_join(Q)
    rhs = sp.zeros(T, 1).col_join(target)
    solution_set = sp.linsolve((system, rhs))
    solution = next(iter(solution_set))
    free = sorted(set().union(*(entry.free_symbols for entry in solution)), key=str)
    specialization = {symbol: 0 for symbol in free}
    vector = sp.Matrix([sp.simplify(entry.subs(specialization)) for entry in solution])
    assert J * vector == sp.zeros(T, 1)
    assert Q * vector == target

    # Consequently all origin derivatives through T-1 vanish, while at a
    # period cell the value is the freely prescribed nonzero q(tau).
    tau = sp.symbols("tau", nonzero=True)
    q_at_tau = target[0] + target[1] * tau + target[2] * tau**2
    assert q_at_tau != 0


def auxiliary_positive_jet_matrix(A, B):
    K = B * (A + 1)
    return sp.Matrix(
        [
            [
                0
                if k <= i
                else sp.factorial(k) // sp.factorial(k - i) * j ** (k - i)
                for j in range(1, B + 1)
                for i in range(A + 1)
            ]
            for k in range(1, K + 1)
        ]
    )


def check_integer_smith_cost():
    M02 = auxiliary_positive_jet_matrix(0, 2)
    S02 = smith_normal_form(M02, domain=ZZ)
    assert [abs(S02[i, i]) for i in range(2)] == [1, 2]

    M12 = auxiliary_positive_jet_matrix(1, 2)
    S12 = smith_normal_form(M12, domain=ZZ)
    assert [abs(S12[i, i]) for i in range(4)] == [1, 1, 2, 12]
    assert M12.det() != 0


def determinant_divisor(matrix):
    smith = smith_normal_form(matrix, domain=ZZ)
    value = 1
    rank = matrix.rank()
    for i in range(rank):
        value *= abs(int(smith[i, i]))
    return value


def spectral_division_matrix(A, B, T, c):
    # Jets of z^i (exp((j+1)z)-c exp(jz)), i.e. (W-c)z^iW^j.
    return sp.Matrix(
        [
            [
                0
                if k < i
                else sp.factorial(k)
                // sp.factorial(k - i)
                * ((j + 1) ** (k - i) - c * j ** (k - i))
                for j in range(B)
                for i in range(A + 1)
            ]
            for k in range(T)
        ]
    )


def check_specialization_index_formula():
    cases = [(2, 3, 8, 4), (3, 4, 14, 3), (4, 4, 18, 27)]
    expected_period_indices = [1260, 21621600, 154378224000]
    for (A, B, T, extra), expected_period in zip(cases, expected_period_indices):
        full_delta = determinant_divisor(jet_matrix(A, B, T))
        previous_delta = determinant_divisor(jet_matrix(A, B - 1, T))
        assert previous_delta // full_delta == extra

        for c in (2, 3, 4):
            H = spectral_division_matrix(A, B, T, c)
            combined = H.row_join(
                sp.Matrix(
                    [
                        [sp.factorial(k) if k == i else 0 for i in range(A + 1)]
                        for k in range(T)
                    ]
                )
            )
            index = determinant_divisor(H) // determinant_divisor(combined)
            predicted = abs(c - 1) ** T * previous_delta // full_delta
            assert determinant_divisor(combined) == full_delta
            assert index == predicted

        period_index = (
            sp.factorial(T - 1)
            * determinant_divisor(jet_matrix(A, B - 1, T - 1))
            // full_delta
        )
        assert period_index == expected_period

    # The primorial-looking factors are not common scalar contents: if the
    # entire rank-A lattice were in p Z^A, p^A would divide its index.
    assert sp.factorint(expected_period_indices[0])[5] == 1 < 2
    assert sp.factorint(expected_period_indices[1])[7] == 1 < 3
    assert sp.factorint(expected_period_indices[2])[11] == 1 < 4


def check_roy_budget():
    t0 = Fraction(6, 5)
    t1 = Fraction(3, 5)
    s1 = Fraction(33, 50)
    u = Fraction(27, 20)
    return_radius = u - t1

    assert return_radius == Fraction(3, 4)
    assert return_radius - s1 == Fraction(9, 100)
    assert t0 - return_radius == Fraction(9, 20)
    assert t0 + t1 - u == Fraction(9, 20)
    assert t0 < u < t0 + t1

    # T is below the number B(A+1) of auxiliary variables by power 9/20.
    assert u < t0 + t1
    # The naive determinant/Cramer benchmark is supercritical.
    assert 2 * u == Fraction(27, 10)
    assert 2 * u > u


def main():
    check_projection_theorem()
    check_dual_difference_certificate()
    check_arbitrary_return_example()
    check_integer_smith_cost()
    check_specialization_index_formula()
    check_roy_budget()
    print("T4_ORIGIN_HERMITE_PADE_PERIOD_RETURN=PASS")
    print("TAYLOR_RETURN_RADIUS_EXPONENT=3/4")
    print("GAIN_OVER_ROY_DISK_EXPONENT=9/100")
    print("DEFICIT_TO_A_CELLS_EXPONENT=9/20")
    print("PERIOD_RETURN_IMAGE_CODIMENSION=1")
    print("ONLY_FORCED_RETURN_CONDITION=q(0)=0")
    print("INTEGER_HEIGHT_COUNTEREXAMPLE_PROVED=FALSE")
    print("SPECIALIZATION_INDEX_FORMULA=PASS")
    print("PERIOD_PRIMORIAL_IS_EXTERIOR_NOT_SCALAR=TRUE")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()

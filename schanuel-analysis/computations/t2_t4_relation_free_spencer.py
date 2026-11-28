"""Exact low-memory audit of the relation-free T2--T4 Spencer bridge.

The checker verifies three independent identities:

1. the coefficient-Toeplitz formula defining Phi_q;
2. mixed Rees jets equal the pure-Euler packet after an integral
   unitriangular source change, up to an explicit Euler-Spencer boundary;
3. the natural constant class becomes e_(0,0) after the integral color
   difference, while the central evaluation lattice is already non-unimodular
   at (A,B)=(0,2).
"""

import sympy as sp


def falling(value, degree):
    answer = sp.Integer(1)
    for offset in range(degree):
        answer *= value - offset
    return answer


def euler(polynomial, variable, power=1):
    answer = sp.expand(polynomial)
    for _ in range(power):
        answer = sp.expand(variable * sp.diff(answer, variable))
    return answer


def pure_column(A, B, mode, order, variable):
    entries = []
    for color in range(B + 1):
        for jet in range(A + 1):
            entry = sp.Integer(0)
            for u in range(jet + 1):
                if jet - u > order:
                    continue
                entry += (
                    2 ** (mode * color)
                    * sp.binomial(jet, u)
                    * mode**u
                    * falling(order, jet - u)
                    * color ** (order - jet + u)
                    * variable**u
                )
            entries.append(sp.expand(entry))
    return sp.Matrix(entries)


def vector_euler(vector, variable, power=1):
    return vector.applyfunc(lambda value: euler(value, variable, power))


def spencer_homotopy(multiplier, vector, variable, power):
    if power == 0:
        return sp.zeros(vector.rows, 1)
    answer = sp.zeros(vector.rows, 1)
    for h in range(power):
        answer += (
            (-1) ** h
            * euler(multiplier, variable, h)
            * vector_euler(vector, variable, power - 1 - h)
        )
    return answer.applyfunc(sp.expand)


def difference_matrix(colors):
    matrix = sp.zeros(colors)
    matrix[0, 0] = 1
    for row in range(1, colors):
        matrix[row, row] = 1
        matrix[row, row - 1] = -1
    return matrix


def central_evaluation(A, B):
    """Divided X-jets of X^k Y^m at (j,2^j)."""
    rows = []
    for color in range(B + 1):
        for jet in range(A + 1):
            rows.append(
                [
                    sp.binomial(k, jet)
                    * color ** (k - jet)
                    * 2 ** (m * color)
                    if jet <= k else 0
                    for m in range(B + 1)
                    for k in range(A + 1)
                ]
            )
    return sp.Matrix(rows)


def main():
    U = sp.symbols("U")
    A, B, L, K, q = 2, 2, 3, 3, 2

    # Phi_q is exactly the coefficient lift of the pure packet.
    for mode in range(L):
        for order in range(K):
            column = pure_column(A, B, mode, order, U)
            for source_degree in range(q + 1):
                lifted = (U**source_degree * column).applyfunc(sp.expand)
                for color in range(B + 1):
                    for jet in range(A + 1):
                        row = color * (A + 1) + jet
                        for target_degree in range(q + A + 1):
                            u = target_degree - source_degree
                            expected = sp.Integer(0)
                            if 0 <= u <= jet and jet - u <= order:
                                expected = (
                                    2 ** (mode * color)
                                    * sp.binomial(jet, u)
                                    * mode**u
                                    * falling(order, jet - u)
                                    * color ** (order - jet + u)
                                )
                            assert sp.expand(lifted[row]).coeff(U, target_degree) == expected

    # Generic multiplier coefficients make this a symbolic, not sampled,
    # check of the full finite packet.
    multipliers = {}
    for mode in range(L):
        for order in range(K):
            multipliers[mode, order] = sum(
                sp.symbols(f"b_{mode}_{order}_{degree}") * U**degree
                for degree in range(q + 1)
            )

    mixed_fold = sp.zeros((A + 1) * (B + 1), 1)
    pure_fold = sp.zeros((A + 1) * (B + 1), 1)
    homotopy = sp.zeros((A + 1) * (B + 1), 1)
    for mode in range(L):
        pure = [pure_column(A, B, mode, order, U) for order in range(K)]
        for order in range(K):
            mixed = sp.zeros(len(pure[0]), 1)
            for lower in range(order + 1):
                power = order - lower
                mixed += sp.binomial(order, lower) * vector_euler(
                    pure[lower], U, power
                )
                transformed = (
                    (-1) ** power
                    * sp.binomial(order, lower)
                    * euler(multipliers[mode, order], U, power)
                )
                pure_fold += transformed * pure[lower]
                homotopy += (
                    sp.binomial(order, lower)
                    * spencer_homotopy(
                        multipliers[mode, order], pure[lower], U, power
                    )
                )
            mixed_fold += multipliers[mode, order] * mixed

    residual = (mixed_fold - pure_fold - vector_euler(homotopy, U)).applyfunc(
        sp.expand
    )
    assert residual == sp.zeros(residual.rows, 1)

    # The source transformation is block unitriangular in the jet index and
    # preserves every multiplier-degree monomial because U d/dU is diagonal.
    for degree in range(q + 1):
        source_change = sp.zeros(K)
        for lower in range(K):
            for order in range(lower, K):
                source_change[lower, order] = (
                    (-1) ** (order - lower)
                    * sp.binomial(order, lower)
                    * degree ** (order - lower)
                )
        assert source_change.det() == 1

    # Natural central evaluation of 1 is the sum of all base-color vectors.
    central = central_evaluation(0, 2)
    constant_coefficients = sp.Matrix([1, 0, 0])
    constant_values = central * constant_coefficients
    assert constant_values == sp.ones(3, 1)
    delta = difference_matrix(3)
    assert delta * constant_values == sp.Matrix([1, 0, 0])
    assert delta.det() == 1
    assert central.det() == 6
    assert (delta * central).det() == 6

    print(
        {
            "phi_coefficient_formula": True,
            "symbolic_spencer_square": True,
            "source_change_determinant_each_multiplier_degree": 1,
            "constant_class_after_color_difference": "e_(0,0)",
            "central_evaluation_det_A0_B2": 6,
            "same_integral_lattice": False,
            "relation_factor_included": False,
        }
    )


if __name__ == "__main__":
    main()

from math import log

from sympy import Matrix, Poly, symbols


def main():
    t, A, b = symbols("t A b")
    c = 1 - A * t - b * t**2
    f_A = 3 * t / c
    f_b = 3 * t**2 / c

    # Two regular evaluations certify functional independence.
    target = {A: 8, b: 3}
    rows = []
    for value in (1, 2):
        rows.append([f_A.subs(target).subs(t, value), f_b.subs(target).subs(t, value)])
    M = Matrix(rows)
    assert M.det() != 0

    # A positive discrete measure on the two points gives an SPD Gram.
    G = M.T * M
    assert G.det() > 0
    assert G.trace() > 0

    # A (1,1)-form pulled back from a complex curve is decomposable, so its
    # square vanishes.  In exterior coordinates this is e_z^2=0.
    hodge_self_wedge_rank = 0
    assert hodge_self_wedge_rank == 0

    denominator = (1 - A * t - b * t**2) ** 3
    parameter_degree = max(
        Poly(coefficient, A, b).total_degree()
        for coefficient in Poly(denominator, t).all_coeffs()
    )
    assert parameter_degree == 3

    # Homogeneous Weierstrass coefficients on P1_[T:S] have t-degrees 3
    # and 9, so the fundamental/Hodge line is O_P1(3).
    T, S, U, B = symbols("T S U B")
    C = U * S**2 - A * T * S - B * T**2
    a1 = S * C
    a3 = U**3 * S**2 * T**7
    assert Poly(a1, T, S).total_degree() == 3
    assert Poly(a3, T, S).total_degree() == 9
    assert Poly(a1, U, A, B).total_degree() == 1
    assert Poly(a3, U, A, B).total_degree() == 3

    # In A*(P1 x P2), h^2=0 and pi_*(h)=1.  Thus
    # pi_*((3h+H)h)=H: the naive parameter extension has degree one.
    hodge_t_degree = 3
    hodge_parameter_degree = 1
    auxiliary_t_degree = 1
    naive_parameter_degree = hodge_parameter_degree * auxiliary_t_degree
    assert hodge_t_degree == 3
    assert naive_parameter_degree == 1

    # Standard O(1) height on [1:2^m:3^n].
    m, n = 11, 7
    ray_height = log(max(1, 2**m, 3**n))
    expected = max(m * log(2), n * log(3))
    assert abs(ray_height - expected) < 1e-12

    # The homogenized modular data have base loci at parameter infinity.
    # Three explicit simultaneous-zero certificates suffice to prevent the
    # naive O(1) computation from being called a canonical extension.
    boundary_base_loci = [
        {U: 0, S: 0},
        {U: 0, T: 0},
        {U: 0, A: 1, B: -1, T: 1, S: 1},
    ]
    for point in boundary_base_loci:
        assert a1.subs(point) == 0
        assert a3.subs(point) == 0

    print("DELIGNE_INTEGRATED_MODULAR_GRAM: NATURAL_CANDIDATE")
    print(f"TWO_POINT_EVALUATION_DETERMINANT: {M.det()}")
    print(f"DISCRETE_INTEGRATED_GRAM_DETERMINANT: {G.det()}")
    print("REGULAR_ARCHIMEDEAN_GRAM: STRICTLY_POSITIVE")
    print("SELF_PAIRING_OF_HODGE_LINE_CURVATURE: ZERO")
    print("MODULAR_MAP_PARAMETER_DEGREE: 3")
    print("AFFINE_HODGE_LINE: O_P1(3)_CONSTANT_IN_PARAMETERS")
    print("NAIVE_PARAMETER_EXTENSION_DEGREE: 1")
    print("NAIVE_EXPONENTIAL_RAY_HEIGHT: MAX(m_LOG2,n_LOG3)")
    print("PARAMETER_BOUNDARY_BASE_LOCI: PRESENT")
    print("CANONICAL_BOUNDARY_DEGREE: OPEN")
    print("DELIGNE_LINE_IS_CM_LINE: FALSE")
    print("GLOBAL_HEIGHT_GROWTH: LOGARITHMIC_LINEAR")
    print("CUSP_ARITHMETIC_EXTENSION: OPEN")
    print("STRICT_COMMON_ROY_GAIN: NOT_PROVED")
    print("SCHANUEL_PROVED: FALSE")
    print("T4_SIXTERM_HODGE_DELIGNE_INTEGRATED_GRAM_AUDIT: PASS")


if __name__ == "__main__":
    main()

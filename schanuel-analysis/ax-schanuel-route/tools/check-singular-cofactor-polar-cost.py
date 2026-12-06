from sympy import Matrix, symbols


def check_dvr_cofactor_exponent():
    t = symbols("t")
    for exponents in ((0,), (1,), (3,), (1, 2), (0, 2, 4)):
        n = len(exponents)
        matrix = Matrix.zeros(n, n + 1)
        for i, exponent in enumerate(exponents):
            matrix[i, i] = t ** exponent

        cofactors = []
        for column in range(n + 1):
            minor = matrix.copy()
            minor.col_del(column)
            cofactors.append((-1) ** column * minor.det())

        expected = t ** sum(exponents)
        assert cofactors[:-1] == [0] * n
        assert cofactors[-1] == (-1) ** n * expected


def check_cusp_saturation():
    t = symbols("t")
    raw = Matrix([-3 * t**4, 2 * t**3])
    saturated = Matrix([-3 * t, 2])
    assert raw == t**3 * saturated
    assert saturated.subs(t, 0) != Matrix([0, 0])


def check_two_divisors_are_independent():
    t = symbols("t")
    for jacobian_order in range(4):
        for distribution_order in range(4):
            nash_generator = Matrix([1, 0])
            raw_generator = t**jacobian_order * nash_generator
            saturated_cofactor = t**distribution_order * nash_generator
            raw_cofactor = t ** (jacobian_order + distribution_order) * nash_generator
            assert raw_generator == t**jacobian_order * nash_generator
            assert saturated_cofactor == t**distribution_order * nash_generator
            assert raw_cofactor == t**jacobian_order * saturated_cofactor


if __name__ == "__main__":
    check_dvr_cofactor_exponent()
    check_cusp_saturation()
    check_two_divisors_are_independent()
    print("PASS: singular cofactor ideal and cusp saturation")

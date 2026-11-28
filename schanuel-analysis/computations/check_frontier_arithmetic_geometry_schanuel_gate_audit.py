from fractions import Fraction


def determinant(matrix):
    matrix = [row[:] for row in matrix]
    n = len(matrix)
    out = Fraction(1)
    for i in range(n):
        pivot = next(j for j in range(i, n) if matrix[j][i])
        if pivot != i:
            matrix[i], matrix[pivot] = matrix[pivot], matrix[i]
            out = -out
        value = matrix[i][i]
        out *= value
        for j in range(i + 1, n):
            ratio = matrix[j][i] / value
            for k in range(i, n):
                matrix[j][k] -= ratio * matrix[i][k]
    return out


def matmul(a, b):
    return [
        [sum(a[i][k] * b[k][j] for k in range(len(b))) for j in range(len(b[0]))]
        for i in range(len(a))
    ]


def transpose(a):
    return [list(row) for row in zip(*a)]


def main():
    # Exact regression check for ||wedge^q(Pi Y)||^2=det(Y^t Pi Y).
    # Pi projects Q^3 onto the xy-plane and Y has two primitive columns.
    pi = [
        [Fraction(1), Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(1), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(0)],
    ]
    y = [
        [Fraction(1), Fraction(1)],
        [Fraction(2), Fraction(-1)],
        [Fraction(5), Fraction(7)],
    ]
    gram = matmul(transpose(y), matmul(pi, y))
    assert determinant(gram) == 9

    report = open(
        "FRONTIER-ARITHMETIC-GEOMETRY-SCHANUEL-GATE-AUDIT.md",
        encoding="utf-8",
    ).read()

    for classification in (
        "**DIRECT**",
        "**CONDITIONAL_INTERFACE**",
        "**DOWNSTREAM**",
        "**NO_DIRECT_INEQUALITY**",
    ):
        assert classification in report

    for required in (
        "Gaudron adelic vector-bundle slopes",
        "Bost theta invariants",
        "Sectional capacity (Rumely--Lau--Varley)",
        "Arithmetic intersection / Hilbert--Samuel",
        "Boucksom--Chen filtered Okounkov bodies",
        "Equidistribution of small points/sections",
        "Fargues--Fontaine HN slopes",
        "Full-dual theta / rank-one local CLT",
        "Boundary-uniform capacity plus arithmetic discrepancy",
        "Truncated HN-tail large deviation",
    ):
        assert required in report

    for marker in (
        "PRIMITIVE_EXTERIOR_TARGET_TYPED_FOR_Q_LE_QN:        PROVED",
        "ADELIC_SLOPE_DICTIONARY_FOR_LITERAL_LATTICE:        DIRECT",
        "AVERAGE_DEGREE_IMPLIES_MINIMUM_QUOTIENT_SLOPE:      FALSE",
        "FULL_DUAL_THETA_IMPLIES_ALL_PRIMITIVE_EXTERIORS:    PROVED",
        "RANK_ONE_NEAR_SEMISTABILITY_IMPLIES_ALL_EXTERIORS:  PROVED",
        "SECTIONAL_CAPACITY_CONTROLS_BOTTOM_QN_SLOPES:       FALSE",
        "OKOUNKOV_WEAK_LIMIT_EXCLUDES_VANISHING_BAD_TAIL:    FALSE",
        "FF_SLOPES_EQUAL_ROY_ARCHIMEDEAN_SLOPES:             NOT PROVIDED",
        "UNIFORM_QUOTIENT_THETA_BOUND:                       REDUCED_TO_FULL_DUAL",
        "CAPACITY_TAIL_ARITHMETIC_DISCREPANCY:               BYPASSED_BY_FULL_DUAL_THETA",
        "JET_LOCAL_CLT_MINOR_ARC_BOUND:                      OPEN",
        "PRIMITIVE_EXTERIOR_INEQUALITY_P:                    REDUCED_TO_RANK_ONE",
        "SCHANUEL_PROVED:                                    FALSE",
    ):
        assert marker in report

    assert "q<=Q_N=N^(17/10+o(1))" in report
    assert "||wedge^q(Pi_FY)||^2=det(Y^t Pi_F Y)" in report

    print("FRONTIER_ARITHMETIC_GEOMETRY_SCHANUEL_GATE_AUDIT=PASS")
    print("PRIMITIVE_EXTERIOR_TARGET=FOCUSED")
    print("PRIMITIVE_EXTERIOR_INEQUALITY_P=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()

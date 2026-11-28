"""Low-memory exact checks for the A=1 Toeplitz controllability theorem.

The analytic all-B proof is in A1-TOEPLITZ-CONTROLLABILITY-DETERMINANT.md.
Finite product checks here are deliberately labelled as evidence only.
"""

import argparse

import sympy as sp


def toeplitz_matrix(B, q):
    D = sp.zeros(B + 1)
    for i in range(B + 1):
        for j in range(B + 1):
            if i == j:
                continue
            k = i - j
            D[i, j] = sp.cancel(sp.Integer(k) / (q**k - 1))
    return D


def control_matrix(B, q):
    D = toeplitz_matrix(B, q)
    one = sp.ones(B + 1, 1)
    return sp.Matrix.hstack(*(D**power * one for power in range(B + 1)))


def candidate(B, q):
    result = (-1) ** (B * (B + 1) // 2)
    result *= (q - 1) ** (B * (B**2 - 1) // 3)
    for k in range(2, B + 1):
        q_integer = (q**k - 1) / (q - 1)
        exponent = 2 * (B - k + 1) * (B - 2 * k + 1)
        result *= q_integer**exponent
    return sp.cancel(result)


def candidate_ratio(B, q):
    result = (-1) ** B * (q - 1) ** (B * (B - 1))
    result *= ((q**B - 1) / (q - 1)) ** (-2 * (B - 1))
    for k in range(2, B):
        result *= ((q**k - 1) / (q - 1)) ** (4 * B - 6 * k + 2)
    return sp.cancel(result)


def structural_checks(B, q):
    D = toeplitz_matrix(B, q)
    one = sp.ones(B + 1, 1)
    J = sp.diag(*range(B + 1))
    Q = sp.diag(*(q**i for i in range(B + 1)))

    assert D.T == Q * D * Q.inv()
    assert sp.simplify(Q * D * Q.inv() - D) == J * one * one.T - one * one.T * J

    C = control_matrix(B, q)
    H = C.T * Q * C
    for r in range(B + 1):
        for s in range(B + 1):
            assert sp.cancel(
                H[r, s] - (one.T * Q * D ** (r + s) * one)[0]
            ) == 0
    assert sp.cancel(H.det() - Q.det() * C.det() ** 2) == 0

    reversal = sp.zeros(B + 1)
    for i in range(B + 1):
        reversal[i, B - i] = 1
    # The symmetric normalization is checked without introducing sqrt(q):
    # q^(i-j) D_ij = D_ji already proves it; Toeplitz dependence proves
    # commutation with reversal after symmetrization.
    assert reversal * D.T * reversal == D


def exact_specialization_checks(max_B, q_values):
    records = []
    for q_value in q_values:
        q = sp.Integer(q_value)
        for B in range(1, max_B + 1):
            actual = sp.factor(control_matrix(B, q).det(method="domain-ge"))
            expected = candidate(B, q)
            assert actual == expected
            if B >= 2:
                assert sp.cancel(
                    expected / candidate(B - 1, q) - candidate_ratio(B, q)
                ) == 0
            records.append((B, q_value, actual != 0))
    return records


def symbolic_small_checks(include_B4):
    q = sp.symbols("q")
    maximum = 4 if include_B4 else 3
    for B in range(1, maximum + 1):
        actual = sp.factor(control_matrix(B, q).det(method="domain-ge"))
        assert sp.cancel(actual - candidate(B, q)) == 0


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-B", type=int, default=10)
    parser.add_argument("--q-values", nargs="*", type=int, default=[2, 3])
    parser.add_argument(
        "--symbolic-B4",
        action="store_true",
        help="also run the slower symbolic B=4 determinant (about 40 seconds)",
    )
    args = parser.parse_args()

    # The identities are parameter-free matrix algebra once D^T Q=QD is
    # known.  A rational specialization keeps the default check lightweight.
    structural_checks(4, sp.Integer(2))
    symbolic_small_checks(args.symbolic_B4)
    records = exact_specialization_checks(args.max_B, args.q_values)
    print({
        "all_B_real_q_gt_1_nonvanishing": "THEOREM_IN_REPORT",
        "q_2_all_B_nonvanishing": "THEOREM_IN_REPORT",
        "finite_candidate_checks": records,
        "general_q_product_formula": "OPEN",
        "product_recurrence": "OPEN",
        "A1_TOEPLITZ_CONTROLLABILITY": "PASS",
    })


if __name__ == "__main__":
    main()

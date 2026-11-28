from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "COMMONROY-SECOND-MOMENT-SELECTOR-TRANSFER-AUDIT.md"


def fixed_metric_solution_space(B: int):
    """Solve A^T H A=H for symmetric H at U=0."""
    A = sp.diag(*(sp.Integer(2) ** j for j in range(B + 1)))
    variables = {}
    H = sp.zeros(B + 1)
    for i in range(B + 1):
        for j in range(i, B + 1):
            x = sp.Symbol(f"h_{i}_{j}")
            variables[i, j] = x
            H[i, j] = x
            H[j, i] = x
    equations = list(A.T * H * A - H)
    solution = sp.linsolve(equations, list(variables.values()))
    return H, variables, solution


def check_fixed_metric_no_go():
    for B in range(1, 6):
        H, variables, solution = fixed_metric_solution_space(B)
        point = next(iter(solution))
        solved = H.subs(dict(zip(variables.values(), point)))
        # Only the colour-zero entry can survive, hence every invariant
        # symmetric form is singular once a positive colour is present.
        assert solved.rank() <= 1
        for i in range(B + 1):
            for j in range(B + 1):
                if i + j > 0:
                    assert solved[i, j] == 0


def check_scalar_normalization_no_go():
    # A scalar c_m cancels from every component ratio.  Exact samples make
    # the change with m explicit for every pair of distinct colours.
    for B in range(1, 6):
        for i in range(B + 1):
            for j in range(i + 1, B + 1):
                ratios = [sp.Integer(2) ** (2 * m * (j - i)) for m in range(3)]
                assert len(set(ratios)) == 3


def check_unipotent_does_not_change_spectrum():
    U = sp.Symbol("U")
    for A_degree in range(1, 4):
        size = A_degree + 1
        N = sp.zeros(size)
        for i in range(size - 1):
            N[i, i + 1] = i + 1
        exp_un = sum(
            ((U * N) ** k / sp.factorial(k) for k in range(size)),
            sp.zeros(size),
        )
        for colour in range(4):
            block = sp.Integer(2) ** colour * exp_un
            lam = sp.Symbol("lambda")
            assert sp.expand(
                block.charpoly(lam).as_expr()
                - (lam - sp.Integer(2) ** colour) ** size
            ) == 0


def check_report_contract():
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "ROY MULTIPLIER ORBIT UNITARY IN A FIXED POSITIVE METRIC     FALSE",
        "SCALAR-NORMALIZED UNITARY ORBIT                              FALSE",
        "VERBATIM RH SECOND-MOMENT SELECTOR TRANSFER                  REFUTED",
        "RATIONAL WEIGHTED-FRAME REPLACEMENT                          DEFINED",
        "WEIGHTED FRAME HEIGHT / SMITH OWNER                          OPEN",
        "G1 / CRC-1 / GATE I / SCHANUEL                               OPEN",
    ):
        assert token in text, token


def main():
    check_fixed_metric_no_go()
    check_scalar_normalization_no_go()
    check_unipotent_does_not_change_spectrum()
    check_report_contract()
    print({
        "fixed_positive_metric_unitarization": False,
        "scalar_normalized_unitary_orbit": False,
        "verbatim_rh_second_moment_transfer": False,
        "replacement": "RationalWeightedRoyFrame",
        "replacement_proved": False,
        "SCHANUEL_PROVED": False,
        "COMMONROY_SECOND_MOMENT_SELECTOR_TRANSFER": "PASS",
    })


if __name__ == "__main__":
    main()

"""Symbolic checks for the finite-jet translation boundary identity."""

import sympy as sp


def audit(order: int) -> dict[str, object]:
    a = sp.symbols("a")
    tau = sp.Matrix(
        order + 1,
        order + 1,
        lambda row, column: (
            sp.binomial(column, row) * a ** (column - row)
            if row <= column
            else 0
        ),
    )
    lowering = sp.zeros(order + 1)
    for row in range(1, order + 1):
        lowering[row, row - 1] = 1

    endpoint = sp.zeros(order + 1)
    for row in range(order + 1):
        endpoint[row, order] = (
            (-1) ** (order - row)
            * sp.binomial(order + 1, row)
            * a ** (order + 1 - row)
        )

    defect = sp.simplify(
        tau.inv() * lowering * tau
        - (lowering - a * sp.eye(order + 1))
    )
    assert defect == endpoint
    assert defect.rank(iszerofunc=lambda value: value == 0) <= 1
    power_checks = []
    for power in range(1, order + 2):
        power_defect = sp.simplify(
            tau.inv() * lowering**power * tau
            - (lowering - a * sp.eye(order + 1)) ** power
        )
        assert power_defect.rank(iszerofunc=lambda value: value == 0) <= power
        first_allowed = max(0, order - power + 1)
        assert power_defect[:, :first_allowed] == sp.zeros(
            order + 1, first_allowed
        )
        power_checks.append(power)
    return {
        "A": order,
        "identity": True,
        "defect_rank_at_most_one": True,
        "support": "top input jet",
        "power_boundary_checks": power_checks,
    }


def weighted_endpoint_audit(order: int, B: int, shift: int) -> None:
    c = sp.Integer(B + 1)
    weighted_norm = sum(
        c ** (row - order)
        * sp.binomial(order + 1, row)
        * sp.Integer(shift) ** (order + 1 - row)
        for row in range(order + 1)
    )
    expected = c * ((1 + sp.Rational(shift, c)) ** (order + 1) - 1)
    assert sp.cancel(weighted_norm - expected) == 0
    assert weighted_norm <= c * 2 ** (order + 1)


if __name__ == "__main__":
    for A in range(0, 9):
        print(audit(A), flush=True)
        for B in range(1, 6):
            for a in range(B + 1):
                weighted_endpoint_audit(A, B, a)

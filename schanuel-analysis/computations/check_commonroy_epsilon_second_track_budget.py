"""Exact constant-memory budget audit for the epsilon production track."""

from fractions import Fraction as F
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / "COMMONROY-EPSILON-SECOND-PRODUCTION-TRACK-BUDGET.md"

# An affine expression c0+c1*epsilon.
Affine = tuple[F, F]


def add(*items: Affine) -> Affine:
    return (sum((x[0] for x in items), F(0)), sum((x[1] for x in items), F(0)))


def sub(left: Affine, right: Affine) -> Affine:
    return (left[0] - right[0], left[1] - right[1])


def mul(c: F, item: Affine) -> Affine:
    return (c * item[0], c * item[1])


def value(item: Affine, epsilon: F) -> F:
    return item[0] + item[1] * epsilon


def positive_on_open_interval(item: Affine, upper: F) -> bool:
    """Check an affine function is positive for every 0<e<upper."""
    at_zero = item[0]
    at_upper = value(item, upper)
    if item[1] >= 0:
        return at_zero >= 0 and not (at_zero == 0 and item[1] == 0)
    return at_upper >= 0 and not (at_upper == 0 and item[1] == 0)


def negative_on_open_interval(item: Affine, upper: F) -> bool:
    return positive_on_open_interval(mul(F(-1), item), upper)


def main() -> None:
    upper = F(8, 29)
    t0: Affine = (F(1), F(0))
    t1: Affine = (F(0), F(1))
    s0: Affine = (F(1), F(1, 4))
    s1: Affine = (F(1, 2), F(1, 8))
    u: Affine = (F(1), F(3, 8))

    # Basic dimensions and Roy margins.
    columns = add(t0, t1)
    full_rows = add(s0, s1)
    coherent_rows = add(t1, s0)
    assert sub(full_rows, columns) == (F(1, 2), F(-5, 8))
    assert positive_on_open_interval(sub(full_rows, columns), upper)
    assert sub(coherent_rows, columns) == (F(0), F(1, 4))
    assert sub(u, s0) == (F(0), F(1, 8))
    assert add((F(1), F(0)), t0, t1, mul(F(-2), u)) == (F(0), F(1, 4))

    # Named coherent-kernel costs, represented by exact affine exponents.
    costs: dict[str, Affine] = {
        "B2": mul(F(2), t1),
        "BM": add(t1, s1),
        "A_log_A": t0,
        "A_plus_B": t0,  # t0>t1 throughout this interval.
        "J": s0,
        "max_type": s0,  # max(A,B^2,J)=J throughout this interval.
        "AB": add(t0, t1),
        "AB2": add(t0, mul(F(2), t1)),
        "AB_squared": mul(F(2), add(t0, t1)),
    }
    expected_margins = {
        "B2": (F(1), F(-13, 8)),
        "BM": (F(1, 2), F(-3, 4)),
        "A_log_A": (F(0), F(3, 8)),
        "A_plus_B": (F(0), F(3, 8)),
        "J": (F(0), F(1, 8)),
        "max_type": (F(0), F(1, 8)),
        "AB": (F(0), F(-5, 8)),
        "AB2": (F(0), F(-13, 8)),
        "AB_squared": (F(-1), F(-13, 8)),
    }
    for name, cost in costs.items():
        assert sub(u, cost) == expected_margins[name]
    for name in ("B2", "BM", "A_log_A", "A_plus_B", "J", "max_type"):
        assert positive_on_open_interval(expected_margins[name], upper), name
    for name in ("AB", "AB2", "AB_squared"):
        assert negative_on_open_interval(expected_margins[name], upper), name

    # B^4 is precisely what fixes the upper endpoint 8/29.
    b4_margin = sub(u, mul(F(4), t1))
    assert b4_margin == (F(1), F(-29, 8))
    assert value(b4_margin, upper) == 0
    assert positive_on_open_interval(b4_margin, upper)

    # Generic A^alpha B^beta J^gamma M^delta exponent formula.
    def monomial(alpha: F, beta: F, gamma: F, delta: F) -> Affine:
        return add(mul(alpha, t0), mul(beta, t1), mul(gamma, s0), mul(delta, s1))

    assert sub(u, monomial(F(1), F(3, 8), F(0), F(0))) == (F(0), F(0))
    assert sub(u, monomial(F(0), F(1, 8), F(1), F(0))) == (F(0), F(0))

    # Raw production endpoint and stable Schur recurrences.
    source_rank = add(t0, s1, s0)
    target_rank = add(t0, t1, t0)
    assert source_rank == (F(5, 2), F(3, 8))
    assert target_rank == (F(2), F(1))
    assert positive_on_open_interval(sub(source_rank, target_rank), upper)
    raw_hadamard = add(target_rank, s0)
    collar = source_rank
    assert sub(u, raw_hadamard) == (F(-2), F(-7, 8))
    assert sub(u, collar) == (F(-3, 2), F(0))
    assert negative_on_open_interval(sub(u, raw_hadamard), upper)
    assert negative_on_open_interval(sub(u, collar), upper)

    recurrence_order = add(s0, s1)
    y_colour = add(s0, mul(F(2), s1))
    y_jet = recurrence_order
    assert recurrence_order == (F(3, 2), F(3, 8))
    assert positive_on_open_interval(sub(recurrence_order, t0), upper)
    assert positive_on_open_interval(sub(recurrence_order, t1), upper)
    assert sub(u, y_colour) == (F(-1), F(-1, 8))
    assert sub(u, y_jet) == (F(-1, 2), F(0))

    # Rank-condenser and transverse diagnostics.
    delta_aux = sub(mul(F(2), u), add(t0, t1))
    assert delta_aux == (F(1), F(-1, 4))
    assert sub(delta_aux, s1) == (F(1, 2), F(-3, 8))
    assert positive_on_open_interval(sub(delta_aux, s1), upper)

    # Representative exact rational points exercise all strict comparisons.
    for epsilon in (F(1, 100), F(1, 20), F(1, 10), F(1, 4)):
        assert epsilon < upper
        assert value(sub(u, s0), epsilon) > 0
        assert value(b4_margin, epsilon) > 0
        assert value(sub(u, costs["AB"]), epsilon) < 0
        assert value(sub(u, y_colour), epsilon) < 0

    text = DOC.read_text(encoding="utf-8")
    for anchor in (
        "A B^beta is subcritical iff beta<3/8",
        "MAX_TYPE_COHERENT_KERNEL_BUDGET                = FEASIBLE BUT FULL FRAME FALSE",
        "CURRENT_RELATION_QUOTIENT_ESCAPE               = TYPE-INVALID",
        "CORRECTED_CERTIFICATE_RESULTANT_ENDPOINT        = OPEN",
        "RELATION_BASIS_METRIC                          = OPEN",
        "LITERAL_STABLE_SCHUR_ENDPOINT                  = UNAVAILABLE AND SUPERCRITICAL",
        "SCHANUEL                                       = NOT CLAIMED",
    ):
        assert anchor in text, anchor

    print(
        {
            "epsilon_interval": "(0,8/29)",
            "max_type_budget_subcritical": True,
            "full_AB_loss_subcritical": False,
            "relation_basis_supplier": "OPEN",
            "growing_A_selector_supplier": "OPEN",
            "literal_schur_endpoint": "UNAVAILABLE_AND_SUPERCRITICAL",
            "peak_dynamic_storage": "O(1)",
            "completion_claim": False,
            "COMMONROY_EPSILON_SECOND_TRACK_BUDGET": "PASS",
        }
    )


if __name__ == "__main__":
    main()

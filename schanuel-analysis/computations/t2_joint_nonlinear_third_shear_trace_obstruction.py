"""Universal trace obstruction to a square-zero nonlinear third T2 shear."""

from __future__ import annotations

import pickle
from pathlib import Path

import sympy as sp


CACHE = Path(__file__).with_name("t2_joint_third_shear_coeff_cache.pkl")


def cyclic_normal_form(word: tuple[str, ...]) -> tuple[str, ...] | None:
    """Normalize a trace word; return None when cyclicity exposes Y^2."""
    if len(word) >= 2:
        rotations = tuple(word[k:] + word[:k] for k in range(len(word)))
        if any(any(r[j] == r[(j + 1) % len(r)] == "Y" for j in range(len(r)))
               for r in rotations):
            return None
        return min(rotations)
    return word


def reduce_trace(terms):
    result = {}
    for coefficient, word in terms:
        normal = cyclic_normal_form(word)
        if normal is not None:
            result[normal] = sp.cancel(result.get(normal, 0) + coefficient)
    return {word: value for word, value in result.items() if value != 0}


def main() -> None:
    with CACHE.open("rb") as source:
        data = pickle.load(source)
    a, c, d = data["A1p"], data["A0p"], data["Am1p"]
    assert (a.rank(), c.rank(), d.rank()) == (4, 9, 10)
    assert sp.trace(a) == -12

    # E=A+[C,Y]+2YA+2YCY-YDY is the exact order-one coefficient
    # after imposing Y^2=0 and cancelling the higher orders.
    trace_e = reduce_trace((
        (1, ("A",)), (1, ("C", "Y")), (-1, ("Y", "C")),
        (2, ("Y", "A")), (2, ("Y", "C", "Y")),
        (-1, ("Y", "D", "Y")),
    ))
    trace_y_e = reduce_trace((
        (1, ("Y", "A")), (1, ("Y", "C", "Y")),
        (-1, ("Y", "Y", "C")), (2, ("Y", "Y", "A")),
        (2, ("Y", "Y", "C", "Y")), (-1, ("Y", "Y", "D", "Y")),
    ))
    assert trace_e == {("A",): 1, ("A", "Y"): 2}
    assert trace_y_e == {("A", "Y"): 1}

    # E=0 first gives tr(YA)=0 from tr(YE)=0, then tr(A)=0 from
    # tr(E)=0, contradicting the extracted value tr(A)=-12.
    forced_trace_y_a = 0
    forced_trace_a = -2 * forced_trace_y_a
    assert forced_trace_a == 0
    assert sp.trace(a) != forced_trace_a

    print({
        "trace_A1_prime": sp.trace(a),
        "rank_Aminus1_prime": d.rank(),
        "trace_order_one_equation": "tr(A1')+2 tr(Y A1')",
        "trace_Y_times_equation": "tr(Y A1')",
        "square_zero_nonlinear_third_shear_exists": False,
        "obstruction": "tr(A1')=-12 != 0",
        "nilpotency_index_at_least_three_or_multicoefficient_gauge_required": True,
        "general_polynomial_gauge_excluded": False,
        "sectorial_or_weighted_metric_claim": False,
    })


if __name__ == "__main__":
    main()

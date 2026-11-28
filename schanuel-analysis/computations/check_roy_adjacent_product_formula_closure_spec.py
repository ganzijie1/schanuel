"""Exact exponent audit for the Roy adjacent closure specification."""

from __future__ import annotations

from fractions import Fraction as Q


def run() -> None:
    t0 = Q(6, 5)
    t1 = Q(1, 2)
    s0 = Q(5, 4)
    s1 = Q(7, 10)
    u = Q(13, 10)
    kappa = Q(49, 40)
    mu = Q(3, 5)

    assert t0 < kappa < min(u, s0)
    assert t1 < mu < s1
    assert mu + t1 < kappa
    assert max(Q(1), s0, s1 + t1) < u
    assert u < (Q(1) + t0 + t1) / 2

    ell = t0 + t1 - kappa
    assert ell == Q(19, 40)
    entry = max(Q(1), kappa, ell + t1)
    assert entry == kappa

    costs = {
        "multiplier_evaluation": t0,
        "entry_height": entry,
        "factorial_K": kappa,
        "spectral_discriminant": 2 * t1,
        "orbit_collision": 2 * ell,
        "fixed_curve_normal_form": t0,
        "graph_metric_transfer": entry,
        "coefficient_height_if_dropped": Q(1),
    }
    structural = max(costs.values())
    assert structural == kappa
    assert u - structural == Q(3, 40)

    rank_times_entry = t0 + entry
    bk_cost = t1 + kappa
    assert rank_times_entry == Q(97, 40) > u
    assert bk_cost == Q(69, 40) > u
    assert u - s0 == Q(1, 20)

    # Exact abstract closure test: upper plus evaluation is dominated by the
    # larger power, and both powers are strictly below the Roy gain.
    rho = structural
    eval_exp = t0
    assert max(rho, eval_exp) < u

    # At the critical exponent, exponent data alone cannot decide constants.
    assert max(u, eval_exp) == u

    commonroy = {
        "t0": Q(6, 5),
        "t1": Q(3, 5),
        "s0": Q(32, 25),
        "s1": Q(33, 50),
        "u": Q(27, 20),
    }
    assert commonroy["t1"] != t1
    assert commonroy["s0"] != s0
    assert commonroy["s1"] != s1
    assert commonroy["u"] != u

    print("standard exponents:")
    print(
        f"  ell={ell}, entry={entry}, structural={structural}, "
        f"Roy={u}, margin={u-structural}"
    )
    for name, exponent in costs.items():
        print(f"  {name:31s} {exponent}")
    print(f"fatal rank*entry exponent={rank_times_entry}")
    print(f"fatal BK exponent={bk_cost}")
    print(f"full derivative alternative margin={u-s0}")
    print("CommonRoy track is distinct from the standard 13/10 track")
    print("all Roy adjacent product-formula closure checks passed")


if __name__ == "__main__":
    run()

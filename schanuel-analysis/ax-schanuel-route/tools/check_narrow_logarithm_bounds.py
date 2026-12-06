"""Exact rational certificates for the narrow log(2), log(3) bounds.

For 0<t<1,

    log((1+t)/(1-t)) = 2 sum_{k>=0} t^(2k+1)/(2k+1).

The omitted positive tail after k=N is less than

    2 t^(2N+3) / ((2N+3)(1-t^2)).
"""

from __future__ import annotations

from fractions import Fraction


def partial_and_tail(t: Fraction, order: int) -> tuple[Fraction, Fraction]:
    partial = 2 * sum(
        (t ** (2 * k + 1) / (2 * k + 1) for k in range(order + 1)),
        Fraction(0),
    )
    tail = (
        2
        * t ** (2 * order + 3)
        / ((2 * order + 3) * (1 - t * t))
    )
    return partial, tail


def certify(
    name: str,
    t: Fraction,
    lower: Fraction,
    upper: Fraction,
    order: int,
) -> None:
    partial, tail = partial_and_tail(t, order)
    assert lower < partial
    assert partial + tail < upper
    print(
        name,
        f"order={order}",
        f"lower_slack={partial-lower}",
        f"upper_slack={upper-partial-tail}",
        flush=True,
    )


def main() -> None:
    certify(
        "log(2)",
        Fraction(1, 3),
        Fraction(693147180, 10**9),
        Fraction(693147181, 10**9),
        10,
    )
    certify(
        "log(3)",
        Fraction(1, 2),
        Fraction(1098612288, 10**9),
        Fraction(1098612289, 10**9),
        16,
    )
    print("narrow logarithm bounds: accepted", flush=True)


if __name__ == "__main__":
    main()

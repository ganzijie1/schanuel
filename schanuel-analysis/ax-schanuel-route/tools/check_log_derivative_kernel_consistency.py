"""Regression between direct and Euler Wronskians for the reciprocal kernel.

This guards the sign in

    (r d/dr) exp(a*i*r+b*j/r) / exp(...) = i*x-j*y,

where x=a*r and y=b/r.
"""

from __future__ import annotations

import sympy as sp

try:
    from . import check_reciprocal_ferrers as direct
    from .explore_reciprocal_ferrers_lambda3 import (
        PAIRS,
        a,
        b,
        log_wronskian_for_pairs,
        r,
        x,
        y,
    )
except ImportError:
    import check_reciprocal_ferrers as direct
    from explore_reciprocal_ferrers_lambda3 import (
        PAIRS,
        a,
        b,
        log_wronskian_for_pairs,
        r,
        x,
        y,
    )


def main() -> None:
    direct_substitution = {direct.r: r, direct.a: a, direct.b: b}
    for size in range(1, 7):
        euler = log_wronskian_for_pairs(PAIRS[:size]).subs({x: a * r, y: b / r})
        ordinary = direct.normalized_wronskian(size).subs(direct_substitution)
        row_factor = r ** (size * (size - 1) // 2)
        assert sp.factor(euler - row_factor * ordinary) == 0
        print(f"size {size}: direct/Euler identity accepted", flush=True)
    print("reciprocal kernel derivative-sign regression: accepted", flush=True)


if __name__ == "__main__":
    main()

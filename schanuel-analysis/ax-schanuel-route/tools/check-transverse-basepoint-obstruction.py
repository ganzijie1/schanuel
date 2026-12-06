#!/usr/bin/env python3
"""Exact toy checks for the transverse base-point specialization barrier."""

from __future__ import annotations

import sympy as sp


def audit(max_order: int = 10):
    u, v, a, b, xi, eta = sp.symbols("u v a b xi eta")
    infinite = v - b
    assert infinite.subs(v, b) == 0
    assert infinite.subs({u: xi, v: eta}) == eta - b

    rows = []
    for order in range(1, max_order + 1):
        auxiliary = (u - a) ** order + (v - b)
        leaf = sp.expand(auxiliary.subs(v, b))
        for derivative in range(order):
            assert sp.diff(leaf, u, derivative).subs(u, a) == 0
        leading = sp.diff(leaf, u, order).subs(u, a)
        assert leading == sp.factorial(order)
        frozen = sp.expand(auxiliary.subs({u: xi, v: eta}))
        assert sp.expand(frozen - ((xi - a) ** order + eta - b)) == 0
        rows.append((order, str(leading), str(frozen)))

    return {
        "infinite_leaf_order_value": str(eta - b),
        "finite_order_models": rows,
        "required_balance": "|eta-b| << |xi-a|^T",
    }


if __name__ == "__main__":
    print(audit())
    print("PASS: transverse error survives arbitrary leafwise order")

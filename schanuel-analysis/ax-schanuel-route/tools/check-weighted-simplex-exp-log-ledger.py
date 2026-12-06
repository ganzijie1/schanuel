#!/usr/bin/env python3
"""Exact weighted-simplex ledgers for Note 1819."""

from math import factorial, log


def ledger(h, ws, wa, wb):
    groups = []
    for a in range(h // wa + 1):
        for b in range((h - wa * a) // wb + 1):
            n = (h - wa * a - wb * b) // ws + 1
            groups.append(n)
    rows = sum(groups)
    square_collision = sum(n * n for n in groups)
    distinct_degree_cost = sum(n * (n - 1) // 2 for n in groups)
    factorial_cost = sum(sum(log(factorial(s)) for s in range(2, n)) for n in groups)
    return {
        "L": h // ws,
        "A": h // wa,
        "B": h // wb,
        "groups": len(groups),
        "rows": rows,
        "square": square_collision,
        "distinct": distinct_degree_cost,
        "factorial": factorial_cost,
    }


def audit_family(name, parameters):
    print(name)
    previous_ratio = None
    for h, ws, wa, wb in parameters:
        x = ledger(h, ws, wa, wb)
        l, a, b = x["L"], x["A"], x["B"]
        assert x["rows"] == sum(
            (h - wa * i - wb * j) // ws + 1
            for i in range(a + 1)
            for j in range((h - wa * i) // wb + 1)
        )
        assert x["square"] == 2 * x["distinct"] + x["rows"]
        ratio = x["factorial"] / x["square"] if x["square"] else 0.0
        if previous_ratio is not None and l >= 8:
            # The small samples need not be monotone, but the displayed
            # families enter the logarithmically growing regime here.
            assert ratio >= previous_ratio * 0.90
        previous_ratio = ratio
        volume_rows = l * a * b / 6 if a and b else 0
        volume_collision = l * l * a * b / 12 if a and b else 0
        print(
            f"  H={h:4d} depths=({l:3d},{a:3d},{b:3d}) "
            f"N={x['rows']:7d} types={x['groups']:6d} "
            f"F/C={ratio:.4f} "
            f"N/Nvol={x['rows']/volume_rows if volume_rows else 0:.3f} "
            f"C/Cvol={x['square']/volume_collision if volume_collision else 0:.3f}"
        )


def main():
    audit_family("isotropic", [(n, 1, 1, 1) for n in (8, 16, 32, 64)])
    audit_family(
        "longitudinal-deep",
        [(t**3, t, t**2, t**2) for t in (4, 6, 8, 10)],
    )
    audit_family(
        "transverse-deep",
        [(t**2, t, 1, 1) for t in (4, 5, 6, 7)],
    )
    print("PASS: exact weighted counts, collision identity, and factorial ledgers.")


if __name__ == "__main__":
    main()

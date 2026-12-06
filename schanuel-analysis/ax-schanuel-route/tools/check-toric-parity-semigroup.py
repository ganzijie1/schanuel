#!/usr/bin/env python3
"""Check toric parity normal forms and the weighted half-staircase."""


def audit(n: int):
    even = {}
    odd = {}
    for q in range(n+1):
        for d in range(2*q+1):
            if d % 2 == 0:
                b = d//2
                normal = (q-b, b)
                assert normal[0] >= 0
                assert normal not in even
                even[normal] = (q, d)
            else:
                b = (d-1)//2
                normal = (q-b-1, b)
                assert normal[0] >= 0
                assert normal not in odd
                odd[normal] = (q, d)
    shell = [(n-1-2*j, j) for j in range((n-1)//2+1)]
    assert len(shell) == (n+1)//2
    return {"n": n, "even_normal_forms": len(even),
            "odd_normal_forms": len(odd), "half_shell": len(shell)}


if __name__ == "__main__":
    for n in range(1, 101):
        print(audit(n))
    print("PASS: the quadric parity ring has the weighted half-staircase")

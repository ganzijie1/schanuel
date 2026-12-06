"""Compute the local Smith invariants of the confluent order-torus jet."""

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def nilpotents():
    n_eps = sp.Matrix([
        [0, 0, 0, 0],
        [1, 0, 0, 0],
        [0, 0, 0, 0],
        [0, 0, 1, 0],
    ])
    n_delta = sp.Matrix([
        [0, 0, 0, 0],
        [0, 0, 0, 0],
        [1, 0, 0, 0],
        [0, 1, 0, 0],
    ])
    return n_eps, n_delta


def audit(prime, alpha, beta):
    n_eps, n_delta = nilpotents()
    left = prime**alpha * n_eps
    right = prime**beta * n_delta
    d1 = left.row_join(right)
    smith = smith_normal_form(d1, domain=ZZ)
    invariants = sorted(abs(int(smith[i, i])) for i in range(4) if smith[i, i])
    expected = sorted([prime**alpha, prime**beta, prime**min(alpha, beta)])
    assert invariants == expected

    d2 = (-right).col_join(left)
    assert d1 * d2 == sp.zeros(4)
    assert d1.rank() == d2.rank() == 3
    return prime, alpha, beta, invariants


def main():
    records = [
        audit(7, 1, 1),
        audit(11, 1, 2),
        audit(31, 1, 1),
        audit(5, 3, 4),
    ]
    print("p, alpha, beta, nonzero Smith invariants of d1")
    for record in records:
        print(*record)
    print("PASS: the confluent mixed jet contributes p^min(alpha,beta) beyond the two edge invariants")


if __name__ == "__main__":
    main()

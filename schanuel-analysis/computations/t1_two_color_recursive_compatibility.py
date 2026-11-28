"""Exact audit of one anti-Monge color-elimination step.

For two colors, test whether a target at the first color can be solved by
its assigned consecutive mode pair while the induced output at the other
color belongs to the image of the other assigned pair.  Every U coefficient
through A+q is retained.
"""

from math import comb, factorial

import sympy as sp


def falling(k: int, r: int) -> int:
    return factorial(k) // factorial(k-r) if r <= k else 0


def block(A: int, q: int, color: int, modes: tuple[int, int]) -> sp.Matrix:
    rows = (A+q+1)*(A+1)
    cols = 2*(q+1)*(A+1)
    M = sp.zeros(rows, cols)
    for pair, mode in enumerate(modes):
        for a in range(q+1):
            for k in range(A+1):
                col = (pair*(q+1)+a)*(A+1)+k
                for s in range(A+1):
                    t = a+s
                    if t > A+q:
                        continue
                    for r in range(s, A+1):
                        if r-s <= k:
                            M[t*(A+1)+r, col] = (
                                sp.Integer(2)**(color*mode)
                                * comb(r,s)*mode**s*falling(k,r-s)
                                * color**(k-r+s)
                            )
    return M


def constant_targets(A: int, q: int) -> sp.Matrix:
    T = sp.zeros((A+q+1)*(A+1), A+1)
    T[:A+1, :] = sp.eye(A+1)
    return T


def audit(A: int, first_color: int, first_pair: tuple[int, int],
          other_color: int, other_pair: tuple[int, int]) -> dict[str, object]:
    q = A//2
    diagonal = block(A,q,first_color,first_pair)
    spill = block(A,q,other_color,first_pair)
    receiver = block(A,q,other_color,other_pair)
    zero = sp.zeros(diagonal.rows, receiver.cols)
    coupled = diagonal.row_join(zero).col_join(spill.row_join(-receiver))
    targets = constant_targets(A,q).col_join(
        sp.zeros(spill.rows, A+1)
    )
    result = {
        "A": A, "q": q,
        "first_color": first_color, "first_pair": first_pair,
        "other_color": other_color, "other_pair": other_pair,
        "coupled_rank": coupled.rank(),
        "all_targets_compatible": coupled.row_join(targets).rank() == coupled.rank(),
    }
    print(result, flush=True)
    return result


if __name__ == "__main__":
    # Symbolic ranks grow quickly; this bounded grid is only discovery and
    # regression evidence for the exact statement, not its proof.
    for A in range(1,4):
        audit(A, 1, (0,1), 0, (2,3))
        audit(A, 0, (2,3), 1, (0,1))

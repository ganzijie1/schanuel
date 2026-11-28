"""Compare complete local output spaces of consecutive mode pairs.

At one color (centered at X=0), a mode m sends P(U,X) to
exp(m U X) P(U,X) modulo X^(A+1).  Rows retain every U coefficient through
A+q, so equality of column spaces includes all tail equations.
"""

from math import comb, factorial

import sympy as sp


def local_pair(A: int, q: int, m: int) -> sp.Matrix:
    rows = (A + q + 1) * (A + 1)
    cols = 2 * (q + 1) * (A + 1)
    M = sp.zeros(rows, cols)
    for pair in range(2):
        mode = m + pair
        for a in range(q + 1):
            for k in range(A + 1):
                col = (pair * (q + 1) + a) * (A + 1) + k
                for s in range(A - k + 1):
                    t = a + s
                    r = k + s
                    row = t * (A + 1) + r
                    M[row, col] = sp.Rational(mode**s, factorial(s))
    return M


def audit(A: int, maximum_mode: int = 5) -> dict[str, object]:
    q = A // 2
    base = local_pair(A, q, 0)
    rank = base.rank()
    comparisons = []
    for m in range(1, maximum_mode + 1):
        other = local_pair(A, q, m)
        comparisons.append((m, other.rank(), base.row_join(other).rank()))
    result = {"A": A, "q": q, "base_rank": rank, "comparisons": comparisons}
    print(result, flush=True)
    return result


if __name__ == "__main__":
    for A in range(1, 8):
        audit(A)

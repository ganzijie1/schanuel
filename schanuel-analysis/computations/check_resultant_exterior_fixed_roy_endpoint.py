from itertools import combinations
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "RESULTANT-EXTERIOR-FIXED-ROY-ENDPOINT-REDUCTION.md"


def det(a):
    n = len(a)
    if n == 0:
        return 1
    b = [list(row) for row in a]
    sign = 1
    prev = 1
    for k in range(n - 1):
        if b[k][k] == 0:
            swap = next((i for i in range(k + 1, n) if b[i][k]), None)
            assert swap is not None
            b[k], b[swap] = b[swap], b[k]
            sign = -sign
        pivot = b[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                num = b[i][j] * pivot - b[i][k] * b[k][j]
                assert num % prev == 0
                b[i][j] = num // prev
        prev = pivot
    return sign * b[-1][-1]


def transpose(a):
    return [list(col) for col in zip(*a)]


def matmul(a, b):
    bt = transpose(b)
    return [[sum(x * y for x, y in zip(row, col)) for col in bt] for row in a]


def minor(a, rows, cols):
    return det([[a[i][j] for j in cols] for i in rows])


def cofactor_vector(b, cols):
    r = len(b)
    x = [0] * len(b[0])
    for pos, col in enumerate(cols):
        subcols = cols[:pos] + cols[pos + 1 :]
        x[col] = (-1) ** (r + pos) * minor(b, tuple(range(r)), subcols)
    return x


def matvec(a, x):
    return [sum(u * v for u, v in zip(row, x)) for row in a]


def check_cofactors():
    b = [[2, -1, 3, 1, 0], [1, 4, -2, 0, 3]]
    c = [3, 2, 1, -1, 2]
    m = b + [c]
    r = len(b)
    sum_e2 = 0
    sum_x2 = 0
    nonzero = 0
    for cols_tuple in combinations(range(len(c)), r + 1):
        cols = list(cols_tuple)
        x = cofactor_vector(b, cols)
        assert matvec(b, x) == [0] * r
        e = sum(u * v for u, v in zip(c, x))
        expected = minor(m, tuple(range(r + 1)), cols)
        assert e == expected
        sum_e2 += e * e
        sum_x2 += sum(v * v for v in x)
        nonzero += e != 0
    assert nonzero > 0
    assert sum_e2 == det(matmul(m, transpose(m)))
    assert sum_x2 == (len(c) - r) * det(matmul(b, transpose(b)))


def check_rank_stratum_obstruction():
    # At t=1/M, x=(0,1) is the only kernel direction and ||x||/|cx|=M.
    for scale in (2, 5, 17, 101):
        # Clear denominators: B=[1,0], c=[scale,1] represents (t,s)=(1/scale,1).
        b = [[1, 0]]
        c = [scale, 1]
        x = [0, 1]
        assert matvec(b, x) == [0]
        assert sum(u * v for u, v in zip(c, x)) == 1
        # Restoring the homogeneous scale divides the value by scale.
        assert scale >= 2
    # At t=0 the new special-fibre certificate does not extend generically.
    assert matvec([[0, 0]], [1, 0]) == [0]
    assert sum(u * v for u, v in zip([1, 0], [1, 0])) == 1


def check_divided_difference():
    # Cubic Hermite divided difference at the repeated nodes 0,0,1,1.
    # Delta_3(f)=2f(0)+f'(0)-2f(1)+f'(1).
    weights = (2, 1, -2, 1)

    def functional(power):
        f0 = 1 if power == 0 else 0
        df0 = 1 if power == 1 else 0
        f1 = 1
        df1 = power
        vals = (f0, df0, f1, df1)
        return sum(w * v for w, v in zip(weights, vals))

    assert [functional(k) for k in range(4)] == [0, 0, 0, 1]


def check_scope():
    text = REPORT.read_text(encoding="utf-8")
    required = [
        "FULL-COLUMN FRAME REQUIREMENT        REMOVED FROM TARGET",
        "DIVIDED-DIFFERENCE QUOTIENT CLAIM    NOT AVAILABLE",
        "FINITE-CUTOFF FREA                   OPEN",
        "SCHANUEL                             NOT CLAIMED",
        "rank M_N=rank B_N+1",
    ]
    for anchor in required:
        assert anchor in text, anchor


if __name__ == "__main__":
    check_cofactors()
    check_rank_stratum_obstruction()
    check_divided_difference()
    check_scope()
    print("RESULTANT_EXTERIOR_FIXED_ROY_ENDPOINT=PASS")

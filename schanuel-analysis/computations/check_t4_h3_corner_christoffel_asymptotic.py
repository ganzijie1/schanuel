"""Exact small-s and controlled high-precision corner Christoffel checks."""

from pathlib import Path

import mpmath as mp
import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-H3-CORNER-CHRISTOFFEL-ASYMPTOTIC-AUDIT.md"


def exact_matrix(s: int) -> tuple[sp.Matrix, sp.Matrix, sp.Matrix]:
    order = s * s // 2
    columns = []
    corner = None
    for j in range(s):
        for r in range(s):
            column = sp.Matrix(
                [
                    0 if h < r else sp.prod(h - k for k in range(r)) * j ** (h - r)
                    for h in range(order)
                ]
            )
            if (j, r) == (s - 1, s - 1):
                corner = column
            else:
                columns.append(column)
    return sp.Matrix.hstack(*columns), corner, sp.Matrix([s**h for h in range(order)])


def exact_checks() -> None:
    for s in range(2, 5):
        c, a, b = exact_matrix(s)
        qgram = c * c.T
        gram = qgram + a * a.T
        q = sp.cancel(qgram.det() / gram.det())
        u = (a.T * qgram.inv() * a)[0]
        t = (a.T * qgram.inv() * b)[0]
        assert q == sp.cancel(1 / (1 + u))
        assert sp.cancel((a.T * gram.inv() * b)[0]) == sp.cancel(t / (1 + u))

        matrix = c.row_join(a)
        # Exhaustive maximal-minor enumeration grows rapidly; s <= 3 is enough
        # to check the exact Cauchy--Binet/volume-sampling implementation.
        if s <= 3:
            total = 0
            excluded = 0
            for selection in sp.utilities.iterables.combinations(
                range(matrix.cols), matrix.rows
            ):
                value = matrix[:, selection].det() ** 2
                total += value
                if matrix.cols - 1 not in selection:
                    excluded += value
            assert sp.cancel(excluded / total) == q

        projector_column = sp.eye(matrix.cols)[:, -1] - matrix.T * gram.inv() * a
        normalized = projector_column / q
        assert matrix * normalized == sp.zeros(matrix.rows, 1)
        assert normalized[-1] == 1
        assert sp.cancel((normalized.T * normalized)[0]) == sp.cancel(1 / q)


def high_precision_value(s: int, digits: int) -> tuple[mp.mpf, mp.mpf, mp.mpf]:
    mp.mp.dps = digits
    order = s * s // 2
    qgram = mp.matrix(order)
    corner = mp.matrix(order, 1)
    endpoint = mp.matrix([mp.mpf(1) for _ in range(order)])
    falling = [[mp.mpf(0)] * s for _ in range(order)]
    for h in range(order):
        falling[h][0] = 1
        for r in range(1, s):
            falling[h][r] = falling[h][r - 1] * (h - r + 1) if h >= r else 0

    for j in range(s):
        for r in range(s):
            column = [
                falling[h][r] * mp.power(j, h - r) / mp.power(s, h)
                if h >= r
                else mp.mpf(0)
                for h in range(order)
            ]
            if (j, r) == (s - 1, s - 1):
                corner = mp.matrix(column)
                continue
            for row in range(order):
                value = column[row]
                for col in range(row + 1):
                    qgram[row, col] += value * column[col]
    for row in range(order):
        for col in range(row):
            qgram[col, row] = qgram[row, col]

    solve_a = mp.cholesky_solve(qgram, corner)
    solve_b = mp.cholesky_solve(qgram, endpoint)
    u = mp.fdot(corner, solve_a)
    t = mp.fdot(corner, solve_b)
    q = 1 / (1 + u)
    w = t / (1 + u)
    return mp.log(mp.sqrt(q)) / (s * s), mp.log(abs(w)) / (s * s), w


def numerical_checks() -> None:
    expected = {
        11: (-0.16799828836243105, -0.04852717559349027, 0.002817829850614766),
        12: (-0.16961719319909596, -0.044539840698865414, 0.0016388884183572501),
    }
    for s, target in expected.items():
        low = high_precision_value(s, 130)
        high = high_precision_value(s, 160)
        for left, right in zip(low, high):
            assert abs(left - right) < mp.mpf("1e-25")
        for value, wanted in zip(high, target):
            assert abs(value - wanted) < mp.mpf("1e-12")
        print(s, *(mp.nstr(value, 16) for value in high))


def report_checks() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "CORNER_GRAM_RATIO_ALL_S:                            PROVED",
        "CORNER_VOLUME_SAMPLING_IDENTITY_ALL_S:              PROVED",
        "CORNER_UNCONDITIONAL_LOWER_BOUND:                   EXP_MINUS_BIG_O_S4_LOG_S",
        "CORNER_EXP_MINUS_C_S2_UPPER_BOUND:                  PROVED_IN_MULTIPLICITY_REPORT",
        "CORNER_WEIGHT_EVENTUALLY_IN_ZERO_HALF:              OPEN",
        "SCHANUEL_PROVED:                                    FALSE",
    ):
        assert marker in text, marker


def main() -> None:
    exact_checks()
    numerical_checks()
    report_checks()
    print("PASS: corner Christoffel asymptotic audit")


if __name__ == "__main__":
    main()

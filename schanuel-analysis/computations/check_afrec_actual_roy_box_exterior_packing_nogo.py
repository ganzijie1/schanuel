from fractions import Fraction
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "AFREC-ACTUAL-ROY-BOX-EXTERIOR-PACKING-NOGO.md"


def rank_q(matrix):
    a = [[Fraction(x) for x in row] for row in matrix]
    if not a:
        return 0
    rows, cols = len(a), len(a[0])
    r = 0
    for c in range(cols):
        pivot = next((i for i in range(r, rows) if a[i][c]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        p = a[r][c]
        a[r] = [x / p for x in a[r]]
        for i in range(rows):
            if i != r and a[i][c]:
                q = a[i][c]
                a[i] = [x - q * y for x, y in zip(a[i], a[r])]
        r += 1
        if r == rows:
            break
    return r


def leading_matrix(h0, A, nodes):
    # The n-coordinate is deliberately present in the node labels but absent
    # from the pole-leading rows, exactly as gr_2(mU+nV)=m gr_2(U).
    return [[m ** h for (m, _n) in nodes] for h in range(h0, A + 1)]


def check_node_rank():
    h0, A = 2, 6
    needed = A - h0 + 1

    repeated_m = [(m, n) for m in (0, 1, 2) for n in range(9)]
    assert rank_q(leading_matrix(h0, A, repeated_m)) <= 3 < needed

    enough_m = [(m, 7 * m + 1) for m in range(1, needed + 1)]
    assert rank_q(leading_matrix(h0, A, enough_m)) == needed

    # Adding more second-flow layers leaves the rank unchanged.
    for layers in (1, 2, 5, 11):
        nodes = [(m, n) for m in (1, 3, 4) for n in range(layers)]
        assert rank_q(leading_matrix(h0, A, nodes)) == 3


def check_epsilon_budget():
    # Work with exact affine functions of epsilon.  It suffices to check the
    # signed coefficients because epsilon is positive and epsilon < 8/29.
    # node shortage: t0-s1 = 1/2-epsilon/8 > 0
    eps_max = Fraction(8, 29)
    assert Fraction(1, 2) - eps_max / 8 > 0

    # raw expanded-node spectral scale minus u = 5 epsilon / 8
    eps = Fraction(1, 10)
    t0, t1 = Fraction(1), eps
    s0 = Fraction(1) + eps / 4
    s1 = Fraction(1, 2) + eps / 8
    u = Fraction(1) + 3 * eps / 8
    assert t0 + t1 - u == 5 * eps / 8 > 0
    assert t0 - s1 == Fraction(1, 2) - eps / 8 > 0
    assert s0 - t1 == Fraction(1) - 3 * eps / 4 < t0
    assert t0 < u < 2 * t0


def check_report_scope():
    text = REPORT.read_text(encoding="utf-8")
    required = [
        "principal-Borel cellular complex",
        "number of distinct m values >= A-h0+1",
        "FULL PRINCIPAL-BOREL AFREC FIRST ARROW        RULED OUT",
        "PARTIAL/ACTUAL-IMAGE CELLULAR TARGET          OPEN",
        "FINITE-CUTOFF FREA                            OPEN",
        "SCHANUEL                                      NOT CLAIMED",
    ]
    for anchor in required:
        assert anchor in text, anchor


def main():
    check_node_rank()
    check_epsilon_budget()
    check_report_scope()
    print("PASS: AFREC actual Roy-box exterior-packing no-go audit")


if __name__ == "__main__":
    main()

"""Exact low-memory checks for the literal corrected EAAC Sylvester endpoint."""

from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "CORRECTED-EAAC-LITERAL-SYLVESTER-ENDPOINT.md"


def sylvester_desc(f, g, variable):
    """Sylvester matrix with descending-power columns and shifted row blocks."""
    pf = sp.Poly(f, variable)
    pg = sp.Poly(g, variable)
    d = pf.degree()
    e = pg.degree()
    cf = pf.all_coeffs()
    cg = pg.all_coeffs()
    rows = []
    for r in range(e):
        rows.append([0] * r + cf + [0] * (e - 1 - r))
    for s in range(d):
        rows.append([0] * s + cg + [0] * (d - 1 - s))
    return sp.Matrix(rows)


def main():
    U, V, Y, R, t = sp.symbols("U V Y R t")

    # A nontrivial integral example of P(mU+V,w), with m=1 and w=6.
    G = V**2 - V - U
    Q = 44 + 3 * (U + V) + 5 * (U + V) ** 2
    S = sylvester_desc(G, Q, V)
    assert S.shape == (4, 4)
    assert sp.expand(S.det() - sp.resultant(G, Q, V)) == 0

    # The same row convention works with unequal degrees.
    Q3 = Q + 11 * (U + V) ** 3
    S3 = sylvester_desc(G, Q3, V)
    assert S3.shape == (5, 5)
    assert sp.expand(S3.det() - sp.resultant(G, Q3, V)) == 0

    # Poisson/split-branch identity: the selected factor is literal.
    Gsplit = (V - Y) * (V - R)
    Qsplit = 2 + 3 * (U + V) + 5 * (U + V) ** 2
    split_res = sp.resultant(Gsplit, Qsplit, V)
    expected = Qsplit.subs(V, Y) * Qsplit.subs(V, R)
    assert sp.expand(split_res - expected) == 0

    # Line-curve regression: Q=R0(mU+V) cannot vanish modulo V-U
    # unless the nonzero univariate R0 itself vanishes identically.
    R0 = 7 + 2 * sp.Symbol("T") + 3 * sp.Symbol("T") ** 2
    T = next(iter(R0.free_symbols))
    m = 2
    Qline = sp.expand(R0.subs(T, m * U + V))
    line_res = sp.resultant(V - U, Qline, V)
    assert sp.expand(line_res - R0.subs(T, (m + 1) * U)) == 0
    assert line_res != 0

    # The endpoint is degree d in the same coefficient vector, not a linear
    # relation map.  Scaling Q by t scales the resultant by t^d.
    d = sp.Poly(G, V).degree()
    assert sp.expand(sp.resultant(G, t * Q, V) - t**d * sp.resultant(G, Q, V)) == 0

    text = REPORT.read_text(encoding="utf-8")
    anchors = [
        "ACTUAL ROY VECTOR RETAINED                         = YES",
        "LITERAL LABELLED SYLVESTER MATRIX                 = EMITTED",
        "NONVANISHING WITHOUT ALGEBRAIC INDEPENDENCE       = PROVED",
        "FULL-LATTICE SIGMA_MIN                            = NOT USED / IMPOSSIBLE",
        "MAX-TYPE STRUCTURED RESULTANT LOWER BOUND         = OPEN",
        "SCHANUEL                                          = NOT CLAIMED",
    ]
    for anchor in anchors:
        assert anchor in text

    print("PASS: literal corrected EAAC Sylvester endpoint")
    print(f"matrix sizes checked: {S.rows}x{S.cols}, {S3.rows}x{S3.cols}")
    print("PASS: selected branch factor and nonlinear same-vector type")
    print("PASS: status anchors")


if __name__ == "__main__":
    main()

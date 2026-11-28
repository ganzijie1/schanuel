from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "ANCHORED-RELATION-RANK-DEFECT-SMALL-BLOCK-AUDIT.md"


def main() -> None:
    U, V, t, X = sp.symbols("U V t X")
    G = V**2 - (U + 1)

    labels = []
    residuals = []
    for m in range(3):
        w = 3 * 2**m
        q_hasse = m * U + V + t + w * sp.exp(t)
        norm = sp.resultant(G, q_hasse, V)
        for k in range(2):
            labels.append((m, k))
            residuals.append(sp.expand(sp.diff(norm, t, k).subs(t, 0)))

    expected = [
        8 - U,
        24,
        U**2 + 11 * U + 35,
        14 * U + 84,
        4 * U**2 + 47 * U + 143,
        52 * U + 312,
    ]
    assert labels == [(0, 0), (0, 1), (1, 0), (1, 1), (2, 0), (2, 1)]
    assert all(sp.expand(a - b) == 0 for a, b in zip(residuals, expected))

    coeff = sp.Matrix(
        [[sp.expand(f).coeff(U, j) for j in range(3)] for f in residuals]
    )
    assert coeff.rank() == 3

    relations = sp.Matrix(
        [
            [84, -49, 0, 6, 0, 0],
            [24, -9, -32, 0, 8, 0],
            [156, -91, 0, 0, 0, 3],
        ]
    )
    assert relations.rank() == 3
    assert relations * coeff == sp.zeros(3, 3)

    anchored = [sp.expand(f.subs(U, X)) for f in residuals]
    anchor_coeff = sp.Matrix(
        [[f.coeff(X, j) for j in range(3)] for f in anchored]
    )
    assert anchor_coeff == coeff
    assert anchor_coeff.rank() == 3
    assert relations * anchor_coeff == sp.zeros(3, 3)

    # The first labelled class survives the exact relation quotient because
    # its synthesis image and its formal anchored value are both nonzero.
    endpoint = residuals[0]
    assert endpoint != 0
    assert sp.expand(endpoint.subs(U, X)) == 8 - X
    e0 = sp.Matrix([[1, 0, 0, 0, 0, 0]])
    assert e0 * coeff != sp.zeros(1, 3)

    # A small rational approximation is not an exact polynomial relation.
    q = sp.Rational(693147, 1_000_000)
    approx_coeff = sp.Matrix([[1, 0], [-q, 1]])
    assert approx_coeff.rank() == 2
    assert sp.Poly(X - q, X) != sp.Poly(0, X)
    assert abs(float(sp.log(2) - q)) < 2e-7

    text = REPORT.read_text(encoding="utf-8")
    required = [
        "EXACT BASED RELATIONS = ANCHORED RATIONAL RELATIONS   PROVED",
        "ORDINARY SCALAR ANCHOR-RANK DEFECT                    ZERO",
        "SELECTED SYLVESTER ENDPOINT SURVIVES RELATION QUOTIENT PROVED",
        "NUMERICAL ROY SMALLNESS IS AN EXACT RELATION           FALSE",
        "POSITIVE METRIC/EXTERIOR DEFECT                        OPEN",
        "ANCHORED ADELIC COMPARISON                             OPEN",
        "TWO-LOGARITHM SCHANUEL CASE                            OPEN",
        "SCHANUEL                                                NOT CLAIMED",
    ]
    for token in required:
        assert token in text, token

    print("anchored relation-rank small-block audit: PASS")


if __name__ == "__main__":
    main()

from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "ANCHORED-ADELIC-COMPARISON-CONSERVATION-AUDIT.md"


def main():
    x, scale = sp.symbols("x scale", positive=True)

    # Evaluation is one unit-determinant row in every coefficient dimension.
    for degree in range(1, 7):
        chart = sp.eye(degree + 1)
        chart[0, :] = sp.Matrix(1, degree + 1, [x**j for j in range(degree + 1)])
        assert sp.factor(chart.det()) == 1

        anchored = sp.diag(scale, *([1] * degree)) * chart
        assert sp.factor(anchored.det()) == scale
        assert sp.factor(anchored.inv().det()) == 1 / scale

        # k components at the same x still contribute k anchored rows.
        if degree <= 3:
            for components in range(1, 5):
                block = sp.diag(*([anchored] * components))
                assert sp.factor(block.det()) == scale**components

    # A quadratic unit gives exact distinguished/other-place compensation.
    eta = sp.sqrt(2) - 1
    eta_conjugate = -sp.sqrt(2) - 1
    for n in range(1, 9):
        norm = sp.expand(eta**n * eta_conjugate**n)
        assert sp.simplify(abs(norm)) == 1
        small = float(abs(eta**n))
        large = float(abs(eta_conjugate**n))
        assert small < 1 < large
        assert abs(small * large - 1.0) < 1e-10

    # Coefficients reflect zero and preserve every nonzero polynomial.
    U = sp.symbols("U")
    polys = [1, U - 2, 3 * U**2 - U + 7, U**4 + 2 * U + 1]
    for poly in polys:
        coeff = [sp.expand(poly).coeff(U, j) for j in range(sp.degree(poly, U) + 1)]
        assert any(c != 0 for c in coeff)
        rebuilt = sum(c * U**j for j, c in enumerate(coeff))
        assert sp.expand(rebuilt - poly) == 0

    # A degree larger than the cutoff makes algebraic specialization injective.
    alpha_minpoly = U**5 - 2
    for a0 in range(-1, 2):
        for a1 in range(-1, 2):
            for a2 in range(-1, 2):
                for a3 in range(-1, 2):
                    poly = a0 + a1 * U + a2 * U**2 + a3 * U**3
                    rem = sp.rem(poly, alpha_minpoly, domain=sp.QQ)
                    assert (rem == 0) == (a0 == a1 == a2 == a3 == 0)

    text = REPORT.read_text(encoding="utf-8")
    anchors = [
        "COEFFICIENT ZERO REFLECTION                         PROVED",
        "ONE-DIRECTION ARAKELOV DEGREE CHARGE               EXACTLY lambda",
        "INTEGER TRANSFERENCE REMOVES ANCHOR CHARGE          FALSE",
        "POSITIVE FUNCTION-FIELD ATOM IS FREE                FALSE",
        "STANDARD CANDIDATES HAVE POSITIVE ANCHOR-RANK DEFECT NO",
        "RELATION-CONDITIONED ANCHOR-RANK DEFECT              OPEN",
        "ANCHORED ADELIC COMPARISON                           OPEN",
        "SCHANUEL                                             NOT CLAIMED",
    ]
    for anchor in anchors:
        assert anchor in text

    print("anchored adelic comparison conservation audit: PASS")
    print("unit determinant chart, exact anchor charge, polarity: verified")
    print("quadratic-unit compensation and zero reflection: verified")


if __name__ == "__main__":
    main()

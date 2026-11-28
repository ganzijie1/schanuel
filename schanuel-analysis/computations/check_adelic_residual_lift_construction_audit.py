from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "ADELIC-RESIDUAL-LIFT-CONSTRUCTION-AUDIT.md"


def main():
    U, V = sp.symbols("U V")

    # A finite branch norm over Q(U) remains a nonconstant polynomial in U.
    G = V**2 - U - 1
    Q = V + U
    resultant = sp.factor(sp.resultant(G, Q, V))
    assert resultant == U**2 - U - 1
    assert sp.degree(resultant, U) == 2

    # Low-degree algebraic specialization is not zero-reflecting.
    alpha = sp.sqrt(2)
    minpoly = U**2 - 2
    assert sp.simplify(minpoly.subs(U, alpha)) == 0
    assert minpoly != 0

    # Degree larger than the residual cutoff is zero-reflecting.  Reduction
    # modulo a cubic minimal polynomial fixes every polynomial of degree <3.
    cubic = U**3 - 2
    for a in range(-2, 3):
        for b in range(-2, 3):
            for c in range(-2, 3):
                R = a + b * U + c * U**2
                remainder = sp.rem(R, cubic, domain=sp.QQ)
                assert (remainder == 0) == (a == b == c == 0)

    # Primitive coefficient size and a small irrational value move in
    # opposite directions.  Convergents to sqrt(2) give an exact model.
    convergents = [(1, 1), (3, 2), (7, 5), (17, 12), (41, 29), (99, 70)]
    errors = []
    heights = []
    x = sp.sqrt(2)
    for p, q in convergents:
        errors.append(abs(float(q * x - p)))
        heights.append(max(p, q))
    assert all(errors[i + 1] < errors[i] for i in range(len(errors) - 1))
    assert all(heights[i + 1] > heights[i] for i in range(len(heights) - 1))

    # No fixed rational replacement a/b=1 can dominate evaluation at x.
    ratios = [abs(q - p) / abs(float(q * x - p)) for p, q in convergents]
    assert ratios[-1] > ratios[-2] > 100

    text = REPORT.read_text(encoding="utf-8")
    anchors = [
        "BRANCH NORM REMOVES V BUT NOT U                      PROVED",
        "BRANCH FIELD AT log(2) IS A NUMBER FIELD             FALSE",
        "EXACT ALGEBRAIC exp(alpha)=2 SPECIALIZATION           IMPOSSIBLE",
        "CURRENT RESULTANT DATA EMITS ADELIC RESIDUAL LIFT     NO",
        "ANCHORED ADELIC COMPARISON                            OPEN",
        "SCHANUEL                                               NOT CLAIMED",
    ]
    for anchor in anchors:
        assert anchor in text

    print("adelic residual lift construction audit: PASS")
    print(f"function-field norm={resultant}")
    print("specialization injectivity threshold and coefficient/value separation: verified")


if __name__ == "__main__":
    main()

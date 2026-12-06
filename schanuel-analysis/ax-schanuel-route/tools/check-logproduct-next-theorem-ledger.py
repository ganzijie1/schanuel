"""Exact ledger checks for Note 1598's log-product next theorem."""

from pathlib import Path
from sympy import symbols, diff, exp, log, simplify, limit, oo


ROOT = Path(__file__).resolve().parents[1]


# Source size and a fixed unsaturated quadratic-order choice.
for L in range(2, 50):
    C = (L + 1) ** 2 * (2 * L + 1) ** 2
    T = L**2
    raw_rows = T * (2 * L + T)
    assert raw_rows < C


# The radial derivation is differentiation along the standard exponential
# path.  Check it on one generic Laurent monomial.
t, a, b = symbols("t a b", nonzero=True)
i, j, u, v = 2, 3, -2, 4
f = (t * a) ** i * (t * b) ** j * exp(u * t * a + v * t * b)
radial = (
    (i + j) * (t * a) ** i * (t * b) ** j * exp(u * t * a + v * t * b)
    + (u * t * a + v * t * b) * f
)
assert simplify(diff(f, t) - radial / t) == 0


# The decisive Jensen coefficient is -L^2 log L; every fixed O(L^2)
# charge is eventually dominated.
x, fixed_charge = symbols("x fixed_charge", positive=True)
jensen_ratio = (-x**2 * log(x) + fixed_charge * x**2) / (x**2 * log(x))
assert limit(jensen_ratio, x, oo) == -1


# Audit that the cited finite evidence and the two p-adic scope warnings
# are present in the repository rather than silently promoted to theorems.
required = {
    "notes/1327-the-one-center-jensen-inequality-forces-log2-log3-transcendental.md": (
        "RETRACTED",
        "conditional",
    ),
    "notes/1328-the-stable-source-wall-invalidates-the-one-page-quadratic-order.md": (
        "GLOBAL SINGLE-CENTER POINTED KRYLOV",
        "log\\|P_L\\|_1=O(L^2)",
    ),
    "notes/1333-local-rgl-does-not-index-the-global-periods-and-the-terminal-gap-is-a-pure-drain.md": (
        "GLOBAL TAIL INJECTIVITY",
        "does **not** prove GTI",
    ),
    "notes/1338-the-top-face-lex-determinant-is-exactly-a-newton-prefix-coefficient.md": (
        "NEWTON PREFIX QUOTIENT",
        "remains open for general",
    ),
    "notes/1340-l5-forces-a-two-level-amplitude-tower.md": (
        "MULTILEVEL AMPLITUDE-TOWER NPQ",
        "4237<4240",
    ),
    "notes/1354-the-l6-single-top-face-newton-tower-is-nonsingular.md": (
        "rank}_{\\mathbf F_{1000003}}=8167",
        "nonzero over `Q`",
    ),
    "notes/1542-grid-spacing-Rees-degeneration-is-diagonal-and-does-not-prove-prefix-predictability.md": (
        "tail injectivity",
        "remains viable",
    ),
    "notes/1591-artin-hasse-zero-curvature-pays-a-nonsummable-descent-coordinate.md": (
        "standard rank-one splittings",
        "not for every",
    ),
    "notes/1595-high-rank-artin-hasse-cancellation-either-loses-the-anchor-or-only-hides-a-lattice-slope.md": (
        "determinant line",
        "not exclude",
    ),
}

for relative, needles in required.items():
    text = (ROOT / relative).read_text(encoding="utf-8")
    for needle in needles:
        assert needle in text, (relative, needle)


print("PASS: pointed height-controlled log-product Ferrers-tail ledger")

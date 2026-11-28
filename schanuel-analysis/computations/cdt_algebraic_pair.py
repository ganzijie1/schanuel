"""Exact checks for the CDT logarithm pair encoding log(2) log(3).

The degree-ten polynomial is extracted from the archived arXiv LaTeX source so
that the computation stays tied to the published formula rather than a retyped
copy.  All polynomial gcd calculations are performed over Q(sqrt(2), sqrt(3)).
"""

from pathlib import Path
import re

import sympy as sp
from sympy.parsing.sympy_parser import (
    convert_xor,
    implicit_multiplication_application,
    parse_expr,
    standard_transformations,
)


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "literature" / "cdt-source" / "L2chi.tex"


def extract_r10() -> sp.Expr:
    source = SOURCE.read_text(encoding="utf-8")
    start_marker = "4 a^2 b^2 + 9 y"
    end_marker = "- 32 b^4 y^{10}."
    start = source.index(start_marker)
    end = source.index(end_marker, start) + len(end_marker)
    latex = source[start:end]
    latex = latex.replace("\\\\", " ").replace("\\", " ").replace("&", " ")
    latex = re.sub(r"\^\{(\d+)\}", r"^\1", latex)
    latex = latex.replace(".", " ")
    latex = re.sub(r"\s+", " ", latex).strip()
    transformations = standard_transformations + (
        implicit_multiplication_application,
        convert_xor,
    )
    return sp.expand(
        parse_expr(
            latex,
            local_dict={"a": a, "b": b, "y": y},
            transformations=transformations,
        )
    )


a, b, y = sp.symbols("a b y")
s2, s3 = sp.sqrt(2), sp.sqrt(3)
# The quadratic pair is the main candidate.  The quartic pair is retained as
# a comparison because it encodes both logarithms through square roots.
PAIRS = {
    "rational": (sp.Integer(3), sp.Integer(2), sp.Integer(4)),
    "quadratic": (sp.Integer(3), 2 + s3, (1 + s3) ** 2),
    "quartic": (3 + 2 * s2, 2 + s3, ((s2 - 1) * (s3 - 1)) ** 2),
}

R4 = sp.expand(
    1
    + 4 * y
    - 8 * a**2 * y
    - 4 * a * b * y
    - 8 * b**2 * y
    + 16 * a**2 * b**2 * y
    + 4 * y**2
    - 12 * a**2 * y**2
    + 16 * a**4 * y**2
    + 20 * a * b * y**2
    - 16 * a**3 * b * y**2
    - 12 * b**2 * y**2
    - 16 * a * b**3 * y**2
    + 16 * b**4 * y**2
    - 8 * a**2 * y**3
    + 16 * a * b * y**3
    - 16 * a**3 * b * y**3
    - 8 * b**2 * y**3
    + 32 * a**2 * b**2 * y**3
    - 16 * a * b**3 * y**3
    + 4 * a**2 * y**4
    - 8 * a * b * y**4
    + 4 * b**2 * y**4
)


def main() -> None:
    r10 = extract_r10()
    print("R10 total terms =", len(sp.Poly(r10, y).terms()))
    print("R10 degree in y =", sp.degree(r10, y))

    for label, (a0, b0, _) in PAIRS.items():
        print(f"\n[{label}]")
        print("(a+1)/(a-1) =", sp.simplify((a0 + 1) / (a0 - 1)))
        print("(b+1)/(b-1) =", sp.simplify((b0 + 1) / (b0 - 1)))

        generators = [rad for rad in (s2, s3) if a0.has(rad) or b0.has(rad)]
        field = sp.QQ if not generators else sp.QQ.algebraic_field(*generators)
        r4_pair = sp.Poly(R4.subs({a: a0, b: b0}), y, domain=field)
        r10_pair = sp.Poly(r10.subs({a: a0, b: b0}), y, domain=field)
        checks = {
            "R4 irreducible": r4_pair.is_irreducible,
            "gcd(R4, dR4) degree": sp.degree(sp.gcd(r4_pair, r4_pair.diff())),
            "gcd(R10, dR10) degree": sp.degree(sp.gcd(r10_pair, r10_pair.diff())),
            "gcd(R10, R4) degree": sp.degree(sp.gcd(r10_pair, r4_pair)),
            "R10(0) nonzero": r10_pair.eval(0) != 0,
            "R10(4) nonzero": r10_pair.eval(4) != 0,
        }
        for name, value in checks.items():
            print(f"{name} = {value}")

        print("primary x-singularities")
        xa = [a0 - sp.sqrt(a0**2 - 1), a0 + sp.sqrt(a0**2 - 1)]
        xb = [b0 - sp.sqrt(b0**2 - 1), b0 + sp.sqrt(b0**2 - 1)]
        for value in sorted([sp.N(u * v, 18) for u in xa for v in xb], key=float):
            print(value)

        print("R4 roots in the y-coordinate")
        roots = sp.nroots(r4_pair.as_expr(), n=18, maxsteps=200)
        for value in sorted(roots, key=lambda z: (float(sp.re(z)), float(sp.im(z)))):
            print(value)

    print("\nCaratheodory necessary upper bounds")
    embeddings = {
        "rational": [(sp.Integer(3), sp.Integer(2), sp.Integer(4), True)],
        "quadratic": [
            (sp.Integer(3), 2 + e3, (1 + e3) ** 2, e3 == s3)
            for e3 in (s3, -s3)
        ],
        "quartic": [
            (3 + 2 * e2, 2 + e3, ((e2 - 1) * (e3 - 1)) ** 2, e2 == s2 and e3 == s3)
            for e2 in (s2, -s2)
            for e3 in (s3, -s3)
        ],
    }
    for label, places in embeddings.items():
        bounds = []
        for aa, bb, gamma, is_primary in places:
            roots = list(sp.nroots(R4.subs({a: aa, b: bb}), n=20, maxsteps=200))
            if is_primary:
                roots.pop(min(range(len(roots)), key=lambda k: abs(complex(roots[k]))))
            scaled_distances = [abs(complex(4 / gamma))]
            scaled_distances.extend(abs(complex(root / gamma)) for root in roots)
            delta = min(scaled_distances)
            bounds.append(16 * delta)
        average_log_bound = sum(sp.log(value) for value in bounds) / len(bounds)
        print(label, "place bounds =", bounds)
        print(label, "average log bound =", sp.N(average_log_bound, 15))
        print(label, "geometric-mean derivative bound =", sp.N(sp.exp(average_log_bound), 15))

    # This bound does not use the unique-zero/local-leaf restriction.  For the
    # rational pair, remove the primary overconvergent root and use the nearest
    # remaining negative and positive genuine R4 punctures after y -> 4y.
    rational_r4 = sp.Poly(R4.subs({a: 3, b: 2}), y, domain=sp.QQ)
    rational_roots = sorted(
        [sp.re(root) for root in sp.nroots(rational_r4.as_expr(), n=30)],
        key=float,
    )
    alpha = rational_roots[0] / 4
    beta = rational_roots[2] / 4
    separation = beta - alpha
    print("\nrational two-puncture bound")
    print("alpha =", sp.N(alpha, 16), "beta =", sp.N(beta, 16))
    print("pi*(beta-alpha) =", sp.N(sp.pi * separation, 16))
    print("log upper bound =", sp.N(sp.log(sp.pi * separation), 16))


if __name__ == "__main__":
    main()

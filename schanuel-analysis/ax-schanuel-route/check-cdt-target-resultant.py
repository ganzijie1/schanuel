from fractions import Fraction
from pathlib import Path
import re
import sys


def trim(poly):
    while len(poly) > 1 and poly[-1] == 0:
        poly.pop()
    return poly


def divmod_poly(left, right):
    left = [Fraction(x) for x in left]
    right = trim([Fraction(x) for x in right])
    quotient = [Fraction(0)] * max(1, len(left) - len(right) + 1)
    while len(left) >= len(right) and any(left):
        degree = len(left) - len(right)
        factor = left[-1] / right[-1]
        quotient[degree] = factor
        for index, value in enumerate(right):
            left[index + degree] -= factor * value
        trim(left)
    return trim(quotient), trim(left)


def gcd_poly(left, right):
    left = [Fraction(x) for x in left]
    right = [Fraction(x) for x in right]
    while any(right):
        _, remainder = divmod_poly(left, right)
        left, right = right, remainder
    lead = left[-1]
    return trim([value / lead for value in left])


def exponent(term, variable):
    match = re.search(
        rf"\b{variable}(?:\^(?:\{{(\d+)\}}|(\d+)))?(?![A-Za-z0-9_^])",
        term,
    )
    if not match:
        return 0
    return int(match.group(1) or match.group(2) or 1)


def specialized_r10(tex):
    start = tex.index("4 a^2 b^2 + 9 y")
    end_marker = "- 32 b^4 y^{10}."
    end = tex.index(end_marker, start) + len(end_marker)
    expression = tex[start:end]
    expression = expression.replace("\\\\", " ").replace("&", " ")
    expression = re.sub(r"\s+", " ", expression)
    expression = expression.replace("-", "+-")

    coefficients = [0] * 11
    for raw_term in expression.split("+"):
        term = raw_term.strip().rstrip(".")
        if not term:
            continue
        match = re.match(r"(-?)\s*(\d+)", term)
        if not match:
            raise ValueError(f"Cannot parse term: {term!r}")
        coefficient = int(match.group(2))
        if match.group(1):
            coefficient = -coefficient
        coefficient *= 3 ** exponent(term, "a")
        coefficient *= 2 ** exponent(term, "b")
        coefficients[exponent(term, "y")] += coefficient
    return trim(coefficients)


def main():
    source = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(
        r"E:\schanuel\tmp\cdt-source\L2chi.tex"
    )
    r10 = specialized_r10(source.read_text(encoding="utf-8"))
    r4 = [1, 452, 272, -104, 4]
    gcd = gcd_poly(r4, r10)
    derivative = [degree * r10[degree] for degree in range(1, len(r10))]
    squarefree_gcd = gcd_poly(r10, derivative)

    print("R4 low-to-high:", r4)
    print("R10 low-to-high:", r10)
    print("gcd(R4, R10) over Q:", gcd)
    print("gcd(R10, R10') over Q:", squarefree_gcd)
    print("R10(0):", r10[0])
    print("R10(4):", sum(value * 4**degree for degree, value in enumerate(r10)))

    if gcd != [Fraction(1)] or squarefree_gcd != [Fraction(1)] or r10[0] == 0 or sum(
        value * 4**degree for degree, value in enumerate(r10)
    ) == 0:
        raise SystemExit(1)


if __name__ == "__main__":
    main()

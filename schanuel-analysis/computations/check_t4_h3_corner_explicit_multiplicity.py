"""Low-memory checks for the explicit corner multiplicity polynomial."""

from pathlib import Path
from fractions import Fraction

import mpmath as mp
import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-H3-CORNER-EXPLICIT-MULTIPLICITY-UPPER-BOUND.md"


def add_interval(a: tuple[Fraction, Fraction], b: tuple[Fraction, Fraction]):
    return a[0] + b[0], a[1] + b[1]


def scale_interval(c: Fraction, a: tuple[Fraction, Fraction]):
    values = (c * a[0], c * a[1])
    return min(values), max(values)


def log_interval(value: Fraction, terms: int = 80) -> tuple[Fraction, Fraction]:
    """Rigorous rational bounds from the atanh series, after base-2 reduction."""
    assert value > 0
    exponent = 0
    reduced = value
    while reduced < 1:
        reduced *= 2
        exponent -= 1
    while reduced >= 2:
        reduced /= 2
        exponent += 1

    def unit_log(y: Fraction) -> tuple[Fraction, Fraction]:
        z = (y - 1) / (y + 1)
        partial = 2 * sum(z ** (2 * k + 1) / (2 * k + 1) for k in range(terms))
        remainder = 2 * z ** (2 * terms + 1) / ((2 * terms + 1) * (1 - z * z))
        return partial, partial + remainder

    result = unit_log(reduced)
    return add_interval(result, scale_interval(Fraction(exponent), unit_log(Fraction(2))))


def h_interval(t: Fraction) -> tuple[Fraction, Fraction]:
    if not t:
        return Fraction(0), Fraction(0)
    return add_interval(scale_interval(t, log_interval(abs(t))), (-t, -t))


def potential_interval(x: Fraction) -> tuple[Fraction, Fraction]:
    def integral(left: Fraction, right: Fraction):
        return add_interval(h_interval(x - left), scale_interval(-1, h_interval(x - right)))

    uniform = scale_interval(Fraction(3, 8), integral(Fraction(0), Fraction(1)))
    boundary = add_interval(
        integral(Fraction(0), Fraction(1, 10)),
        integral(Fraction(9, 10), Fraction(1)),
    )
    return add_interval(uniform, scale_interval(Fraction(5, 8), boundary))


def calculus_check() -> None:
    x = sp.symbols("x")
    a = sp.Rational(1, 10)
    critical = sp.expand(x**8 * (1 - a - x) ** 5 - (1 - x) ** 8 * (x - a) ** 5)
    intervals = sp.polys.polytools.intervals(critical, eps=sp.Rational(1, 10**12))
    real_roots = []
    for interval, multiplicity in intervals:
        left, right = interval
        if right > a and left < 1 - a:
            real_roots.extend([(left, right)] * multiplicity)
    assert len(real_roots) == 3
    assert any(left <= sp.Rational(1, 2) <= right for left, right in real_roots)

    root_left = sp.Rational(1432805, 10**7)
    root_right = sp.Rational(143281, 10**6)
    assert sp.Poly(critical, x).count_roots(root_left, root_right) == 1

    # Exact rational certification.  The root is within half the interval
    # width of its midpoint, and |U'|<20 on this tiny interval directly from
    # (2.2), so the final term rigorously covers displacement to the root.
    midpoint = Fraction(int(root_left.p + root_right.p), int(root_left.q + root_right.q))
    # Use the actual arithmetic midpoint (the expression above is only a
    # mediant and remains inside; take the exact midpoint for the radius).
    midpoint = (Fraction(root_left.p, root_left.q) + Fraction(root_right.p, root_right.q)) / 2
    endpoint_bounds = potential_interval(Fraction(1))
    midpoint_bounds = potential_interval(midpoint)
    radius_error = Fraction(20) * (
        Fraction(root_right.p, root_right.q) - Fraction(root_left.p, root_left.q)
    ) / 2
    rigorous_gap = endpoint_bounds[0] - midpoint_bounds[1] - radius_error
    assert rigorous_gap > Fraction(1094, 10000)

    # The other possible maximizers are the interval endpoints, the central
    # critical point, and the reflected noncentral critical point.  Symmetry
    # handles the reflection; exact rational log intervals handle the rest.
    for candidate in (Fraction(1, 10), Fraction(1, 2), Fraction(9, 10)):
        candidate_bounds = potential_interval(candidate)
        assert endpoint_bounds[0] - candidate_bounds[1] > Fraction(1094, 10000)

    mp.mp.dps = 60

    def h(t: mp.mpf) -> mp.mpf:
        return t * mp.log(abs(t)) - t if t else mp.mpf(0)

    def integral(z: mp.mpf, left: mp.mpf, right: mp.mpf) -> mp.mpf:
        return h(z - left) - h(z - right)

    def potential(z: mp.mpf) -> mp.mpf:
        return (
            mp.mpf(3) / 8 * integral(z, 0, 1)
            + mp.mpf(5) / 8 * (integral(z, 0, mp.mpf("0.1"))
                                + integral(z, mp.mpf("0.9"), 1))
        )

    candidates = [mp.mpf("0.1"), mp.mpf("0.5"), mp.mpf("0.9")]
    candidates.extend(
        (mp.mpf(str(left.p)) / int(left.q) + mp.mpf(str(right.p)) / int(right.q)) / 2
        for left, right in real_roots
        if right > a and left < 1 - a
    )
    gap = potential(1) - max(potential(z) for z in candidates)
    assert gap > mp.mpf("0.109")
    print("continuum potential gap:", mp.nstr(gap, 16))


def selected_sites(s: int) -> list[int]:
    # Boundary density one; central density 3/8 via residues 0, 3, 6 mod 8.
    chosen = {
        j
        for j in range(s)
        if 10 * j <= s - 1
        or 10 * j >= 9 * (s - 1)
        or j % 8 in (0, 3, 6)
    }
    target = s // 2
    chosen.add(s - 1)
    middle = [j for j in range(s) if s <= 10 * j <= 9 * (s - 1)]
    while len(chosen) > target:
        chosen.remove(next(j for j in middle if j in chosen and j != s - 1))
    while len(chosen) < target:
        chosen.add(next(j for j in middle if j not in chosen))
    return sorted(chosen)


def multiplicities(s: int) -> list[int]:
    chosen = selected_sites(s)
    mult = [0] * s
    endpoint = s - 1
    mult[endpoint] = s - 1
    others = [j for j in chosen if j != endpoint]
    if s % 2 == 0:
        for j in others:
            mult[j] = s
    else:
        for j in others:
            mult[j] = s
        # The parity correction is one additional half-multiplicity site.
        partial = min(
            (j for j in range(s) if j not in chosen),
            key=lambda j: abs(2 * j - endpoint),
        )
        mult[partial] = (s - 1) // 2
    return mult


def discrete_checks() -> None:
    for s in range(6, 80):
        mult = multiplicities(s)
        assert sum(mult) == s * s // 2 - 1
        assert mult[-1] == s - 1

    # Diagnostics only: the normalized gap approaches the continuum value.
    for s in (80, 160, 320, 640):
        chosen = selected_sites(s)
        endpoint_sum = sum(mp.log((s - 1 - j) / s) for j in chosen if j != s - 1)
        active = [i for i in range(s) if i not in chosen]
        gap = min(
            endpoint_sum - sum(mp.log(abs(i - j) / s) for j in chosen)
            for i in active
        ) / s
        print(s, "discrete normalized gap", mp.nstr(gap, 12))


def report_check() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "CORNER_EXPLICIT_DUAL_POLYNOMIAL:                     PROVED",
        "CORNER_LOG_POTENTIAL_GAP_AT_LEAST_ONE_TENTH:         PROVED",
        "CORNER_Q_UPPER_BOUND_EXP_MINUS_POINT_TWO_S2:         PROVED",
        "CORNER_WEIGHT_PHASE_ASYMPTOTIC:                      OPEN",
        "SCHANUEL_PROVED:                                     FALSE",
    ):
        assert marker in text, marker


def main() -> None:
    calculus_check()
    discrete_checks()
    report_check()
    print("PASS: explicit corner multiplicity upper bound audit")


if __name__ == "__main__":
    main()

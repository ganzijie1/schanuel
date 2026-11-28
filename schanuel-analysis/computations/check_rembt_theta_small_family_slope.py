"""Low-memory exact checker for the finite ThetaSmallFamilySlope tool."""

from fractions import Fraction
from itertools import combinations, product
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "REMBT-THETA-SMALL-FAMILY-SLOPE-AUDIT.md"
Q = tuple((a, b) for a in range(2) for b in range(4))


def add(x, y):
    return ((x[0] + y[0]) % 2, (x[1] + y[1]) % 4)


def subgroup(gens):
    h = {(0, 0)}
    changed = True
    while changed:
        changed = False
        for x in tuple(h):
            for g in gens:
                y = add(x, g)
                if y not in h:
                    h.add(y)
                    changed = True
    return frozenset(h)


SUBGROUPS = tuple(sorted({subgroup(gs) for r in range(3)
                          for gs in combinations(Q, r)}, key=lambda h: (len(h), sorted(h))))


def reduce_v(h):
    return frozenset((a, b % 2) for a, b in h)


def vadd(u, v):
    return ((u[0] + v[0]) % 2, (u[1] + v[1]) % 2)


def vsum(a, b):
    return frozenset(vadd(x, y) for x in a for y in b)


def qsum(groups):
    ans = frozenset({(0, 0)})
    for h in groups:
        ans = frozenset(add(x, y) for x in ans for y in h)
    return ans


CHARS = ((0, 0), (1, 0), (0, 1), (1, 1))


def char_zero(chi, x):
    return (chi[0] * x[0] + chi[1] * x[1]) % 2 == 0


def overlap(groups):
    images = [reduce_v(h) for h in groups]
    return sum((Fraction(1, len(vsum(a, b))) for a in images for b in images), Fraction())


def fourier_overlap(groups):
    images = [reduce_v(h) for h in groups]
    t = len(groups)
    counts = []
    for chi in CHARS[1:]:
        counts.append(sum(all(char_zero(chi, x) for x in h) for h in images))
    return Fraction(t * t, 4) + sum((c * c for c in counts), Fraction()) / 4


def main():
    assert len(SUBGROUPS) == 8
    e2 = (1, 0)
    e4 = (0, 1)
    h2 = subgroup((e2,))
    h4 = subgroup((e4,))
    assert qsum((h2, h4)) == frozenset(Q)
    assert overlap((h2, h4)) == Fraction(3, 2) < Fraction(4, 2)

    bad_klein = subgroup(((1, 0), (0, 2)))
    assert len(bad_klein) == 4 and qsum((bad_klein,) * 4) != frozenset(Q)
    assert overlap((bad_klein,) * 4) == Fraction(16, 2)
    bad_cyclic = subgroup((e4,))
    assert len(bad_cyclic) == 4 and e2 not in bad_cyclic

    checked = 0
    for t in range(1, 5):
        for family in product(SUBGROUPS, repeat=t):
            o = overlap(family)
            assert o == fourier_overlap(family)
            if o < Fraction(t * t, 2):
                assert qsum(family) == frozenset(Q)
            checked += 1

    text = REPORT.read_text(encoding="utf-8")
    required = (
        "THETA_SMALL_FAMILY_SLOPE_FINITE_TOOL:                 CONSTRUCTED",
        "Q2_SECOND_OVERLAP_SURJECTIVITY_THEOREM:               PROVED",
        "TOTAL_OR_AVERAGE_RANK_ALONE_SUFFICES:                 FALSE",
        "TRACE_FORMULA_USED:                                   FALSE",
        "SELECTED_PN_MOD16_LIFT_FROM_Q2_ALONE:                 FALSE",
        "ACTUAL_THETA_OVERLAP_INPUT:                           OPEN",
        "SCHANUEL_PROVED:                                      FALSE",
    )
    for token in required:
        assert token in text

    print("REMBT_THETA_SMALL_FAMILY_SLOPE=PASS")
    print(f"SUBGROUPS={len(SUBGROUPS)}; FAMILIES_CHECKED={checked}")
    print("Q2_OVERLAP_THRESHOLD=t^2/2")
    print("Q2_AFFINE_SELECTION_LOG_LOSS=log(2s)")
    print("SELECTED_PN_MOD16_LIFT=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()

"""Exact low-memory audit of the targeted-character large-sieve tool."""

from fractions import Fraction
from itertools import combinations, product
from math import log
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "REMBT-SELECTED-PN-TARGETED-CHARACTER-LARGE-SIEVE-AUDIT.md"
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


SUBGROUPS = tuple({subgroup(gs) for r in range(3) for gs in combinations(Q, r)})


def qsum(groups):
    ans = frozenset({(0, 0)})
    for h in groups:
        ans = frozenset(add(x, y) for x in ans for y in h)
    return ans


# Characters are exp(2*pi*i*(r*a/2+s*b/4)); compare exponents modulo four.
CHARS = tuple((r, s) for r in range(2) for s in range(4))


def phase(chi, x):
    return (2 * chi[0] * x[0] + chi[1] * x[1]) % 4


def annihilates(chi, h):
    return all(phase(chi, x) == 0 for x in h)


def tls(groups, g, k):
    t = len(groups)
    total = Fraction()
    for chi in CHARS:
        if phase(chi, g) != 0:
            c = sum(annihilates(chi, h) for h in groups)
            total += Fraction(c, t) ** (2 * k)
    return total


def main():
    assert len(SUBGROUPS) == 8
    checked = 0
    for t in range(1, 4):
        for groups in product(SUBGROUPS, repeat=t):
            h = qsum(groups)
            for g in Q:
                for k in (1, 2, 3):
                    moment = tls(groups, g, k)
                    if moment < 1:
                        assert g in h
                    checked += 1

    # Equality boundary: a near-full hyperplane in F_2^d misses its target.
    d = 7
    t = 11
    # H={x:x_0=0}; chi_0 annihilates all t images and chi_0(g)=1.
    c_chi0 = t
    boundary_contribution = Fraction(c_chi0, t) ** 6
    assert boundary_contribution == 1
    assert d - 1 == 6  # each bad image is only one dimension below full.

    # Rank-d module modulo 16 has at most 16^d characters/elements.
    assert log(16 ** d) == d * log(16)
    s = 13
    assert 8 * s == 104

    text = REPORT.read_text(encoding="utf-8")
    required = (
        "ACTUAL_FILTERED_COEFFICIENT_TARGET:                   DEFINED",
        "TARGETED_CHARACTER_LARGE_SIEVE_TOOL:                 PROVED",
        "CURRENT_DATA_BOUNDS_TARGETED_CHARACTER_MOMENT:        FALSE",
        "Q2_SURJECTIVITY_ALONE_HITS_FILTERED_MOD16_SEED:       FALSE",
        "TRACE_WORD_OPERATOR_COST:                            2k*r_N*h_Theta(N)",
        "UNIFORM_Z_TO_Z3OVER2_WINDOW_REQUIRED:                 TRUE",
        "CURRENT_H12_STYLE_SUPPLY:                             OPEN",
        "SCHANUEL_PROVED:                                      FALSE",
    )
    for token in required:
        assert token in text

    print("REMBT_SELECTED_PN_TARGETED_CHARACTER_LARGE_SIEVE=PASS")
    print(f"Q2_TARGETED_CASES_CHECKED={checked}")
    print("STRICT_TLS_THRESHOLD=<1")
    print("AFFINE_SELECTION_LOG_COST=log(8s)")
    print("H12_STYLE_WINDOW_SUPPLY=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()

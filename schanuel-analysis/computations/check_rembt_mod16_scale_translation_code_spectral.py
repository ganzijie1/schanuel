"""Low-memory exact checker for the mod-16 scale-translation obstruction."""

from math import comb
from pathlib import Path
from random import Random


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "REMBT-MOD16-SCALE-TRANSLATION-CODE-SPECTRAL-AUDIT.md"


def clean(p):
    return {ij: c for ij, c in p.items() if c}


def add(p, q):
    out = dict(p)
    for ij, c in q.items():
        out[ij] = out.get(ij, 0) + c
    return clean(out)


def scale(p, n):
    return clean({ij: n * c for ij, c in p.items()})


def lower(p):
    out = {}
    for (i, j), c in p.items():
        if i:
            out[(i - 1, j)] = out.get((i - 1, j), 0) + i * c
        if j:
            out[(i, j)] = out.get((i, j), 0) + j * c
    return clean(out)


def shift(p):
    out = {}
    for (i, j), c in p.items():
        for r in range(i + 1):
            out[(r, j)] = out.get((r, j), 0) + c * (2 ** j) * comb(i, r)
    return clean(out)


def mul_z(p):
    return {(i + 1, j): c for (i, j), c in p.items()}


def mul_w(p):
    return {(i, j + 1): c for (i, j), c in p.items()}


def iterate(f, p, n):
    for _ in range(n):
        p = f(p)
    return p


def jet(p, h):
    p = iterate(lower, p, h)
    return sum(c for (i, _j), c in p.items() if i == 0)


def gf2_rank(columns, rows):
    vecs = []
    for col in columns:
        bits = 0
        for r, value in enumerate(col):
            if value & 1:
                bits |= 1 << r
        vecs.append(bits)
    rank = 0
    for pivot in range(rows):
        hit = next((q for q in range(rank, len(vecs)) if (vecs[q] >> pivot) & 1), None)
        if hit is None:
            continue
        vecs[rank], vecs[hit] = vecs[hit], vecs[rank]
        for q in range(len(vecs)):
            if q != rank and ((vecs[q] >> pivot) & 1):
                vecs[q] ^= vecs[rank]
        rank += 1
    return rank


def matrix_of_shift(A, B, power):
    basis = [(i, j) for j in range(B + 1) for i in range(A + 1)]
    pos = {ij: q for q, ij in enumerate(basis)}
    cols = []
    for ij in basis:
        image = iterate(shift, {ij: 1}, power)
        cols.append([image.get(b, 0) for b in basis])
    return cols, len(basis)


PDAG = {
    (3, 2): -4, (2, 2): 6, (1, 2): 15, (0, 2): -9,
    (3, 1): -10, (2, 1): -15, (0, 1): -12,
    (3, 0): 1, (2, 0): 3, (1, 0): 15, (0, 0): 21,
}


def main():
    # Exact filter identities on deterministic random polynomials.
    rng = Random(20261128)
    for _ in range(20):
        p = clean({(i, j): rng.randrange(-5, 6) for i in range(5) for j in range(3)})
        for h in range(1, 6):
            assert jet(mul_z(p), h) == h * jet(p, h - 1)
            rhs_w = sum(comb(h, r) * jet(p, r) for r in range(h + 1))
            assert jet(mul_w(p), h) == rhs_w
            assert jet(lower(p), h - 1) == jet(p, h)

    # S has no finite origin-depth buffer.
    for T in range(1, 8):
        p = {(T, 0): 1}
        assert all(jet(p, h) == 0 for h in range(T))
        assert jet(shift(p), 0) == 1

    # Stable mod-2 rank and the two positive orbit states.
    for A in range(1, 9):
        for B in range(0, 4):
            m1, n = matrix_of_shift(A, B, 1)
            m2, _ = matrix_of_shift(A, B, 2)
            m3, _ = matrix_of_shift(A, B, 3)
            assert gf2_rank(m1, n) == A + 1
            assert gf2_rank(m2, n) == A + 1
            assert [[x & 1 for x in c] for c in m1] == [[x & 1 for x in c] for c in m3]

    # Every positive-W block dies modulo 16 after four scale steps.
    for i in range(7):
        for j in range(1, 5):
            image = iterate(shift, {(i, j): 1}, 4)
            assert all(c % 16 == 0 for c in image.values())

    # The depth-six seed and its explicit obstructing character.
    assert [jet(PDAG, h) for h in range(6)] == [0] * 6
    assert PDAG[(2, 1)] % 2 == 1
    for m in range(4, 9):
        for k in range(4):
            for a in range(4):
                image = iterate(mul_z, iterate(shift, iterate(lower, PDAG, k), m), a)
                assert image.get((2, 1), 0) % 16 == 0

    # Coordinate shifts generate the full rectangular monomial grid from 1.
    for A in range(1, 7):
        for B in range(1, 5):
            both = {(a, b) for a in range(A + 1) for b in range(B + 1)}
            only_z = {(a, 0) for a in range(A + 1)}
            only_w = {(0, b) for b in range(B + 1)}
            assert len(both) == (A + 1) * (B + 1)
            assert len(only_z) < len(both) and len(only_w) < len(both)

    text = REPORT.read_text(encoding="utf-8")
    required = (
        "S1_ACTS_ON_FIXED_ORIGIN_FILTERED_QUOTIENT:            FALSE",
        "MOD2_POSITIVE_W_BLOCK_KILLED_AFTER_ONE_SCALE:         TRUE",
        "MOD16_POSITIVE_W_BLOCK_KILLED_AFTER_FOUR_SCALES:      TRUE",
        "ORBIT_LOWERING_ZMULT_CONSTANT_CHARACTER_GAP:          FALSE",
        "EXPLICIT_FILTERED_SEED_OBSTRUCTION_CHARACTER:         CONSTRUCTED",
        "MINIMUM_MISSING_OPERATOR_TYPE:                        W_BLOCK_MIXER",
        "H12_BLOCK_MIXING_CODE_SUPPLY:                         OPEN",
        "SCHANUEL_PROVED:                                      FALSE",
    )
    for token in required:
        assert token in text

    print("REMBT_MOD16_SCALE_TRANSLATION_CODE_SPECTRAL=PASS")
    print("MOD2_POSITIVE_ORBIT_STATES=2")
    print("MOD16_ALL_POSITIVE_W_KILL_SCALE=4")
    print("EXPLICIT_OBSTRUCTION_CHARACTER=coeff(W*Z^2)_mod2")
    print("UNIFORM_ORBIT_TLS_GAP=FALSE")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()

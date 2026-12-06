import math
from fractions import Fraction

import sympy as sp


# Fixed algebraic centres can see nonzero integers while the value at a
# generic Liouville point is smaller than every prescribed height power.
partial = Fraction(0, 1)
liouville_rows = []
for N in range(1, 7):
    partial += Fraction(1, 10 ** math.factorial(N))
    Q = 10 ** math.factorial(N)
    p = partial * Q
    assert p.denominator == 1
    p = p.numerator

    # P_N(0) and P_N(1) are nonzero integers because 0 < p/Q < 1.
    assert p != 0
    assert Q - p != 0
    assert abs(-p) >= 1 and abs(Q - p) >= 1

    # Q * tail < 2 Q^(-N), since the first omitted term is
    # 10^(-(N+1)!) and the remaining tail is less than twice that term.
    lhs_exponent = math.factorial(N) - math.factorial(N + 1)
    rhs_exponent = -N * math.factorial(N)
    assert lhs_exponent == rhs_exponent
    liouville_rows.append((N, len(str(Q)) - 1, rhs_exponent))


# Collision ledger.  Splitting a fixed row budget over J unrelated centres
# loses J; replicating the full budget preserves collision per row but makes
# a product over centres rather than a value at the target.
collision_rows = []
for m in range(1, 5):
    for H in range(2, 11):
        M = H ** (m + 1)
        G = H**m
        one_centre = Fraction(M * M, G)
        assert one_centre == M * H
        for J in range(1, 7):
            split = Fraction(M * M, J * G)
            assert split == Fraction(M * H, J)

            replicated_rows = J * M
            replicated_types = J * G
            replicated = Fraction(replicated_rows**2, replicated_types)
            assert replicated == J * M * H
            assert replicated / replicated_rows == H
            collision_rows.append((m, H, J))


# Exact positive boundary: complete polynomial jets are transported by a
# triangular unipotent Taylor matrix, so their determinant is centre-free.
z, c, q = sp.symbols("z c q")
for rank in range(1, 8):
    basis = [z**j for j in range(rank)]
    Jc = sp.Matrix(
        [
            [sp.diff(poly, z, derivative).subs(z, c) for poly in basis]
            for derivative in range(rank)
        ]
    )
    Jq = sp.Matrix(
        [
            [sp.diff(poly, z, derivative).subs(z, q) for poly in basis]
            for derivative in range(rank)
        ]
    )
    translation = sp.zeros(rank)
    for derivative in range(rank):
        for higher in range(derivative, rank):
            translation[derivative, higher] = (
                (q - c) ** (higher - derivative)
                / math.factorial(higher - derivative)
            )

    assert (Jq - translation * Jc).applyfunc(sp.simplify) == sp.zeros(rank)
    assert sp.simplify(translation.det()) == 1
    factorial_det = math.prod(math.factorial(j) for j in range(rank))
    assert sp.simplify(Jc.det()) == factorial_det
    assert sp.simplify(Jq.det()) == factorial_det


print(
    {
        "liouville_checks": liouville_rows,
        "collision_cases": len(collision_rows),
        "largest_complete_jet_rank": 7,
    }
)
print(
    "PASS: algebraic centres transfer qualitative nonvanishing only; "
    "unrelated centres dilute collision, while complete unipotent jet "
    "transport is the exceptional centre-free case"
)

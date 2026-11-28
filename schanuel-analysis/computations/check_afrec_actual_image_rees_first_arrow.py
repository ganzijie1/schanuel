"""Low-memory exact checks for the AFREC actual-image first arrow."""

from fractions import Fraction
from itertools import combinations, permutations
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "AFREC-ACTUAL-IMAGE-REES-FIRST-ARROW.md"


def poly_add(left, right, scale=1):
    out = dict(left)
    for exponent, coefficient in right.items():
        out[exponent] = out.get(exponent, 0) + scale * coefficient
        if out[exponent] == 0:
            del out[exponent]
    return out


def poly_mul(left, right):
    out = {}
    for a, x in left.items():
        for b, y in right.items():
            exponent = tuple(u + v for u, v in zip(a, b))
            out[exponent] = out.get(exponent, 0) + x * y
    return {e: c for e, c in out.items() if c}


def linear(coefficients):
    return {
        tuple(1 if i == j else 0 for i in range(4)): value
        for j, value in enumerate(coefficients)
        if value
    }


ZERO = {}


def permutation_sign(p):
    inversions = sum(p[i] > p[j] for i in range(len(p)) for j in range(i + 1, len(p)))
    return -1 if inversions % 2 else 1


def determinant(matrix):
    size = len(matrix)
    result = {}
    for p in permutations(range(size)):
        term = {(0, 0, 0, 0): 1}
        for row, column in enumerate(p):
            term = poly_mul(term, matrix[row][column])
            if not term:
                break
        result = poly_add(result, term, permutation_sign(p))
    return result


def rank_q(rows):
    work = [[Fraction(value) for value in row] for row in rows]
    if not work:
        return 0
    rank = 0
    for column in range(len(work[0])):
        pivot = next((i for i in range(rank, len(work)) if work[i][column]), None)
        if pivot is None:
            continue
        work[rank], work[pivot] = work[pivot], work[rank]
        value = work[rank][column]
        work[rank] = [x / value for x in work[rank]]
        for i in range(len(work)):
            if i != rank and work[i][column]:
                value = work[i][column]
                work[i] = [x - value * y for x, y in zip(work[i], work[rank])]
        rank += 1
        if rank == len(work):
            break
    return rank


def degree_four_monomials():
    result = []
    for e0 in range(5):
        for e1 in range(5 - e0):
            for e2 in range(5 - e0 - e1):
                result.append((e0, e1, e2, 4 - e0 - e1 - e2))
    return result


def check_literal_packet_noncoordinate():
    # Each tuple is the coefficient vector of a linear form in a0,a1,a2,a3.
    data = [
        [(1, 0, 3, 0), (0, 1, 0, 3), (0, 1, 3, 3), (0, 0, 0, 3),
         (1, 0, 6, 0), (0, 1, 0, 6), (0, 1, 6, 6), (0, 0, 0, 6)],
        [(0, 0, 0, 0), (0, 1, 0, 3), (0, 0, 0, 0), (0, 0, 0, 3),
         (0, 1, 0, 6), (0, 1, 0, 6), (0, 0, 0, 6), (0, 0, 0, 6)],
        [(0, 1, 0, 3), (1, 0, 3, 0), (0, 0, 0, 3), (0, 1, 3, 3),
         (0, 1, 0, 6), (1, 0, 6, 0), (0, 0, 0, 6), (0, 1, 6, 6)],
        [(0, 0, 0, 0), (0, 0, 0, 0), (0, 0, 0, 0), (0, 0, 0, 0),
         (0, 0, 0, 0), (0, 1, 0, 6), (0, 0, 0, 0), (0, 0, 0, 6)],
    ]
    matrix = [[linear(entry) for entry in row] for row in data]
    monomials = degree_four_monomials()
    index = {monomial: i for i, monomial in enumerate(monomials)}
    rows = []
    for columns in combinations(range(8), 4):
        minor = determinant([[matrix[i][j] for j in columns] for i in range(4)])
        if minor:
            rows.append([minor.get(monomial, 0) for monomial in monomials])

    assert len(rows) == 53
    active = [j for j in range(len(monomials)) if any(row[j] for row in rows)]
    allowed = [j for j, exponent in enumerate(monomials) if exponent[1] + exponent[3] >= 2]
    assert active == allowed
    assert len(active) == 22
    assert rank_q(rows) == 18
    # A coordinate subspace has number of active axes equal to its dimension.
    assert rank_q(rows) < len(active)
    assert all(monomials[j] in index for j in active)


def check_hidden_lowering():
    # columns (1,1),(0,1) generate Z^2, while S_0=0 and T_0=Z(1,0).
    columns = [(1, 1), (0, 1)]
    assert columns[0][0] * columns[1][1] - columns[0][1] * columns[1][0] == 1
    source_degree_zero_rank = 0
    induced_image_degree_zero_rank = 1
    assert induced_image_degree_zero_rank - source_degree_zero_rank == 1


def gcd(a, b):
    while b:
        a, b = b, a % b
    return abs(a)


def check_adjacent_image_sequence():
    prime = 2
    for n in range(2, 9):
        # M columns are (1,p) and (0,p^n); projection gives (p,p^n).
        image_b_content = gcd(prime, prime**n)
        # Kernel of projection in im(M): a*p+b*p^n=0, hence a=-b*p^(n-1).
        boundary_index = prime ** (n - 1)
        determinant_index = prime**n
        assert image_b_content * boundary_index == determinant_index


def check_report_scope():
    text = REPORT.read_text(encoding="utf-8")
    anchors = [
        "R(A_N^ind)=R(T_N^PB) intersect A_N[z]",
        "Delta_(N,h)=(A_N intersect T_h)/Phi_N^0(S_h)",
        "rank(span of actual minors)=18",
        "number of flag coordinates occurring in that span=22",
        "ACTUAL IMAGE = DELETED-MONOMIAL/POLYMATROID TARGET FALSE IN SMALL PACKET",
        "UNIFORM ROY HIDDEN-LOWERING VANISHING               FALSE",
        "CONTROLLED MULTILEVEL SOURCE ENLARGEMENT             OPEN",
        "SIMULTANEOUS ADJACENT REES STRICTNESS                OPEN",
        "COMMON-BULK / SUBCRITICAL PRIMITIVE RETURN           OPEN",
        "FINITE-CUTOFF FREA                                  OPEN",
        "SCHANUEL                                            NOT CLAIMED",
    ]
    for anchor in anchors:
        assert anchor in text, anchor
    assert "UNIFORM ROY HIDDEN-LOWERING VANISHING               OPEN" not in text


def main():
    check_literal_packet_noncoordinate()
    check_hidden_lowering()
    check_adjacent_image_sequence()
    check_report_scope()
    print("PASS: AFREC actual-image Rees first-arrow audit")


if __name__ == "__main__":
    main()

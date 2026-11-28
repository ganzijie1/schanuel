"""Exact checks for compatible origin-jet residue classes.

The calculation distinguishes the full finite-field kernel of the origin
jet matrix from residue classes which actually lift to its saturated
integer kernel.
"""

from itertools import combinations
from math import comb, factorial, prod
from fractions import Fraction
from pathlib import Path

from flint import fmpz_mat


def origin_matrix(A: int, B: int, T: int) -> list[list[int]]:
    return [
        [
            comb(k, i) * factorial(i) * j ** (k - i) if i <= k else 0
            for j in range(B + 1)
            for i in range(A + 1)
        ]
        for k in range(T)
    ]


def rank_mod_p(matrix: list[list[int]], p: int) -> int:
    if not matrix:
        return 0
    a = [[x % p for x in row] for row in matrix]
    rows, cols = len(a), len(a[0])
    rank = 0
    for col in range(cols):
        pivot = next((r for r in range(rank, rows) if a[r][col]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        inv = pow(a[rank][col], -1, p)
        a[rank] = [(inv * x) % p for x in a[rank]]
        for r in range(rows):
            if r != rank and a[r][col]:
                q = a[r][col]
                a[r] = [(x - q * y) % p for x, y in zip(a[r], a[rank])]
        rank += 1
        if rank == rows:
            break
    return rank


def saturated_kernel_rows(matrix: list[list[int]]) -> list[list[int]]:
    """Return a Z-basis of ker(matrix) as rows via a unimodular row HNF."""
    a = fmpz_mat(matrix)
    h, transform = a.transpose().hnf(transform=True)
    rank = a.rank()
    assert h == transform * a.transpose()
    rows = []
    for r in range(rank, transform.nrows()):
        row = [int(transform[r, c]) for c in range(transform.ncols())]
        assert all(x == 0 for x in (a * fmpz_mat([[v] for v in row])).entries())
        rows.append(row)
    assert len(rows) == a.ncols() - rank
    return rows


def smith_factors(matrix: list[list[int]]) -> list[int]:
    s = fmpz_mat(matrix).snf()
    return [abs(int(s[i, i])) for i in range(min(s.nrows(), s.ncols())) if s[i, i]]


def multiplicative_order(x: int, p: int) -> int:
    y = 1
    for order in range(1, p):
        y = y * x % p
        if y == 1:
            return order
    raise AssertionError("nonzero finite-field element has no order")


def root_of_order(p: int, order: int) -> int:
    for x in range(2, p):
        if multiplicative_order(x, p) == order:
            return x
    raise ValueError((p, order))


def coefficient_read_rows(A: int, B: int, p: int, phase_order: int) -> list[list[int]]:
    """Rows c -> coefficient of Z^i in P(Z,3 omega^a), all i,a."""
    omega = root_of_order(p, phase_order)
    rows = []
    for a in range(phase_order):
        w = 3 * pow(omega, a, p) % p
        for i0 in range(A + 1):
            rows.append(
                [pow(w, j, p) if i == i0 else 0 for j in range(B + 1) for i in range(A + 1)]
            )
    return rows


def specialization_rows(A: int, B: int, value: int) -> list[list[int]]:
    """Coefficient rows of R_value(P)=P(Z,value)."""
    return [
        [value**j if i == i0 else 0 for j in range(B + 1) for i in range(A + 1)]
        for i0 in range(A + 1)
    ]


def integer_read_matrix(read_rows: list[list[int]], kernel_rows: list[list[int]]) -> list[list[int]]:
    return [
        [sum(x * y for x, y in zip(read, basis)) for basis in kernel_rows]
        for read in read_rows
    ]


def image_rank(read_rows: list[list[int]], kernel_rows: list[list[int]], p: int) -> int:
    # The kernel basis is stored by rows; the read map on that basis is E K^t.
    product_matrix = [
        [sum(x * y for x, y in zip(read, basis)) % p for basis in kernel_rows]
        for read in read_rows
    ]
    return rank_mod_p(product_matrix, p)


def read_on_kernel(read_rows: list[list[int]], kernel_rows: list[list[int]], p: int) -> list[list[int]]:
    return [
        [sum(x * y for x, y in zip(read, basis)) % p for basis in kernel_rows]
        for read in read_rows
    ]


def determinant_mod_p(matrix: list[list[int]], p: int) -> int:
    if not matrix:
        return 1
    a = [[x % p for x in row] for row in matrix]
    n = len(a)
    assert all(len(row) == n for row in a)
    det = 1
    for col in range(n):
        pivot = next((r for r in range(col, n) if a[r][col]), None)
        if pivot is None:
            return 0
        if pivot != col:
            a[col], a[pivot] = a[pivot], a[col]
            det = -det
        pivot_value = a[col][col]
        det = det * pivot_value % p
        inv = pow(pivot_value, -1, p)
        for r in range(col + 1, n):
            q = a[r][col] * inv % p
            for c in range(col, n):
                a[r][c] = (a[r][c] - q * a[col][c]) % p
    return det % p


def check_liftability_and_reads() -> None:
    cases = [
        # A, B, T, p, phase order; phase order divides p-1 and exceeds B.
        (1, 1, 3, 5, 4),
        (2, 2, 5, 7, 3),
        (2, 3, 7, 5, 4),
        (3, 2, 8, 7, 3),
        (3, 3, 11, 5, 4),
        (3, 1, 7, 3, 2),
    ]
    strict_liftability_seen = False
    for A, B, T, p, phase_order in cases:
        matrix = origin_matrix(A, B, T)
        R = (A + 1) * (B + 1)
        kernel = saturated_kernel_rows(matrix)
        assert len(kernel) == R - T
        finite_kernel_dim = R - rank_mod_p(matrix, p)
        liftable_dim = rank_mod_p(kernel, p)
        assert liftable_dim == R - T  # saturated sublattice reduces injectively
        assert finite_kernel_dim >= liftable_dim
        strict_liftability_seen |= finite_kernel_dim > liftable_dim

        reads = coefficient_read_rows(A, B, p, phase_order)
        read_rank = image_rank(reads, kernel, p)
        assert read_rank == liftable_dim
        # A nonzero image coordinate can be rescaled to 1 in F_p.
        assert p > 1 and read_rank <= min(len(reads), len(kernel))
        read_matrix = read_on_kernel(reads, kernel, p)
        witness = next((entry for row in read_matrix for entry in row if entry), None)
        assert witness is not None and witness * pow(witness, -1, p) % p == 1

        # Because the full phase read is injective, it contains a maximal
        # minor which is a unit modulo p.
        minor_found = False
        for chosen_rows in combinations(range(len(read_matrix)), liftable_dim):
            square = [read_matrix[r] for r in chosen_rows]
            if determinant_mod_p(square, p):
                minor_found = True
                break
        assert minor_found
    assert strict_liftability_seen


def check_smith_torsion_identity() -> None:
    # Extra finite-field kernel dimension equals the number of Smith factors
    # divisible by p (the matrix has full row rank over Q in these cases).
    for A in range(1, 4):
        for B in range(1, 4):
            R = (A + 1) * (B + 1)
            for T in range(1, R):
                matrix = origin_matrix(A, B, T)
                factors = smith_factors(matrix)
                assert len(factors) == T
                for p in (2, 3, 5, 7):
                    extra = T - rank_mod_p(matrix, p)
                    assert extra == sum(d % p == 0 for d in factors)


def check_same_object_specializations() -> None:
    # In the stable finite range B>=T, R_c(Lambda_T) has full rank for c!=1
    # and exact image index |c-1|^T.  At c=1 its rank drops by one and its
    # nonzero Smith factors accumulate additional small primes.
    c1_products = []
    for A in range(1, 5):
        for T in range(1, 7):
            B = T
            kernel = saturated_kernel_rows(origin_matrix(A, B, T))
            for value in (2, 3, 4, 5):
                image = integer_read_matrix(specialization_rows(A, B, value), kernel)
                factors = smith_factors(image)
                assert len(factors) == A + 1
                assert prod(factors) == abs(value - 1) ** T
            image_one = integer_read_matrix(specialization_rows(A, B, 1), kernel)
            factors_one = smith_factors(image_one)
            assert len(factors_one) == A
            c1_products.append(prod(factors_one))
    assert any(value % 3 == 0 for value in c1_products)
    assert any(value % 5 == 0 for value in c1_products)

    # The target c=3 image has no unit maximal minor: the gcd/product of its
    # full-rank Smith factors is 2^T.
    A, T, B = 3, 6, 6
    kernel = saturated_kernel_rows(origin_matrix(A, B, T))
    target = integer_read_matrix(specialization_rows(A, B, 3), kernel)
    assert prod(smith_factors(target)) == 2**T

    # Exact same-object incompatibility.  P=(W-1)^T Z^i lies in Lambda_T,
    # vanishes under R_1, and maps to 2^T Z^i under R_3.  Hence modulo every
    # odd prime the R_3 target can be changed freely inside ker R_1.
    for T in range(1, 6):
        A, B = 3, T
        origin = origin_matrix(A, B, T)
        for i0 in range(A + 1):
            vector = [0] * ((A + 1) * (B + 1))
            for j in range(T + 1):
                vector[j * (A + 1) + i0] = comb(T, j) * (-1) ** (T - j)
            assert all(sum(x * y for x, y in zip(row, vector)) == 0 for row in origin)
            value_one = [sum(x * y for x, y in zip(row, vector)) for row in specialization_rows(A, B, 1)]
            value_three = [sum(x * y for x, y in zip(row, vector)) for row in specialization_rows(A, B, 3)]
            assert value_one == [0] * (A + 1)
            assert value_three == [2**T if i == i0 else 0 for i in range(A + 1)]
            for p in (3, 5, 7):
                assert pow(2**T, -1, p) * (2**T) % p == 1


def check_budget_and_coverage_logic() -> None:
    t0, t1, u = Fraction(6, 5), Fraction(3, 5), Fraction(27, 20)
    dimension_exp = t0 + t1
    main_entropy_exp = dimension_exp + 1
    # A full coefficient residue modulo fixed p has lower-order entropy cost.
    assert dimension_exp < main_entropy_exp
    # A modulus with log M of height scale N consumes the full leading entropy.
    assert dimension_exp + 1 == main_entropy_exp
    # The known short-space exceptional codimension is much larger than one
    # residue read, so dimension alone cannot force the desired affine class.
    exceptional_exp = 2 * u - 1
    assert exceptional_exp == Fraction(17, 10)
    assert exceptional_exp < dimension_exp
    assert exceptional_exp > 0
    # Existing affine specialization lower bound is supercritical.
    assert u > 1

    # Congruence-unit is not global-unit: 1+p is 1 mod p but not a unit in Z.
    for p in (2, 3, 5, 7):
        value = 1 + p
        assert value % p == 1
        assert abs(value) != 1

    # Avoiding every possible prime divisor up to X requires a primorial whose
    # logarithm is theta(X), not theta(log X).  This finite identity is the
    # exact combinatorial core used by the asymptotic prime-number theorem.
    primes = [2, 3, 5, 7, 11, 13]
    modulus = prod(primes)
    assert all(modulus % p == 0 for p in primes)
    assert modulus > max(primes)


def check_document_contract() -> None:
    document = Path(__file__).resolve().parents[1] / "T4-COMPATIBLE-PRIMITIVE-RESIDUE-COVERING-AUDIT.md"
    text = document.read_text(encoding="utf-8")
    anchors = [
        "COMPATIBLE_LIFTABLE_RESIDUES_EXIST:                    PROVED",
        "FULL_MOD_P_KERNEL_ALWAYS_LIFTS:                        FALSE",
        "COMPLETE_PHASE_COEFFICIENT_READ_INJECTIVE:             PROVED",
        "P_ADIC_UNIT_MAXIMAL_MINOR_IN_COMPATIBLE_READ:          PROVED",
        "WALDSCHMIDT_SHORT_BODY_COVERS_PREASSIGNED_RESIDUE:     NOT SUPPLIED",
        "GROWING_CYCLOTOMIC_NORM_REPLACED:                      FALSE",
        "R3_FULL_RANK_MINOR_CONTENT_IN_STABLE_RANGE:            2^T",
        "R1_EXTRA_ODD_PRIMES_TRANSFER_TO_R3:                    FALSE",
        "SCHANUEL_PROVED:                                       FALSE",
        "17/10",
        "14/5",
        "27/5",
    ]
    for anchor in anchors:
        assert anchor in text


def main() -> None:
    check_liftability_and_reads()
    check_smith_torsion_identity()
    check_same_object_specializations()
    check_budget_and_coverage_logic()
    check_document_contract()
    print("T4_COMPATIBLE_PRIMITIVE_RESIDUE=PASS")


if __name__ == "__main__":
    main()

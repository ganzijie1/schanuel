"""Exact audit of growing c=3^n top-Smith rank-one reads.

The checker keeps three different objects separate:

* the full determinant/index of R_c(ker O_T);
* a primitive character realizing its largest Smith invariant;
* the explicit last-jet character obtained by division by exp(z)-c.

In particular, no exterior index is treated as scalar content.
"""

from functools import reduce
from math import factorial, gcd

import sympy as sp
from flint import fmpz_mat


def origin_matrix(A: int, B: int, T: int) -> list[list[int]]:
    return [
        [
            0 if i > k else factorial(k) // factorial(k - i) * j ** (k - i)
            for j in range(B + 1)
            for i in range(A + 1)
        ]
        for k in range(T)
    ]


def saturated_kernel_rows(matrix: list[list[int]]) -> list[list[int]]:
    a = fmpz_mat(matrix)
    h, transform = a.transpose().hnf(transform=True)
    assert h == transform * a.transpose()
    rank = a.rank()
    rows = [
        [int(transform[r, c]) for c in range(transform.ncols())]
        for r in range(rank, transform.nrows())
    ]
    assert all(
        all(v == 0 for v in (a * fmpz_mat([[x] for x in row])).entries())
        for row in rows
    )
    return rows


def specialization_rows(A: int, B: int, c: int) -> list[list[int]]:
    return [
        [c**j if i == i0 else 0 for j in range(B + 1) for i in range(A + 1)]
        for i0 in range(A + 1)
    ]


def read_on_kernel(reads: list[list[int]], kernel: list[list[int]]) -> list[list[int]]:
    return [[sum(x * y for x, y in zip(read, basis)) for basis in kernel] for read in reads]


def smith_factors(matrix: list[list[int]]) -> list[int]:
    s = fmpz_mat(matrix).snf()
    return [
        abs(int(s[i, i]))
        for i in range(min(s.nrows(), s.ncols()))
        if s[i, i]
    ]


def column_hnf_basis(matrix: list[list[int]], rank: int) -> sp.Matrix:
    """A column basis for the image lattice of a rank-by-many matrix."""
    h = fmpz_mat(matrix).transpose().hnf()
    return sp.Matrix([[int(h[i, j]) for i in range(rank)] for j in range(rank)])


def top_smith_character(matrix: list[list[int]]) -> tuple[int, list[int], sp.Matrix]:
    """Return D and a primitive ell with gcd(ell*image)=D.

    The last row of D H^{-1} works in every audited growing-level case.  The
    assertion below verifies that it really realizes the largest invariant;
    this is not inferred merely from the determinant.
    """
    q = len(matrix)
    factors = smith_factors(matrix)
    assert len(factors) == q
    D = factors[-1]
    h = column_hnf_basis(matrix, q)
    dual = D * h.inv()
    assert all(x.q == 1 for x in dual)
    row = [int(x) for x in dual.row(q - 1)]
    common = reduce(gcd, (abs(x) for x in row))
    ell = [x // common for x in row]
    values = [sum(ell[i] * matrix[i][j] for i in range(q)) for j in range(len(matrix[0]))]
    assert reduce(gcd, (abs(x) for x in values)) == D
    return D, ell, h


def eulerian_numerator(r: int, c: int) -> int:
    """E_r(c), where (1/(exp z-c))^(r)(0)=-E_r(c)/(c-1)^(r+1)."""
    if r == 0:
        return 1
    coefficients = [1]
    for n in range(2, r + 1):
        nxt = [0] * n
        for k in range(n):
            nxt[k] = (k + 1) * (coefficients[k] if k < len(coefficients) else 0)
            if k:
                nxt[k] += (n - k) * coefficients[k - 1]
        coefficients = nxt
    return sum(value * c**k for k, value in enumerate(coefficients))


def raw_last_jet_character(A: int, T: int, c: int) -> list[int]:
    k = T - 1
    d = c - 1
    return [
        factorial(k) // factorial(k - i) * d**i * eulerian_numerator(k - i, c)
        for i in range(A + 1)
    ]


def divided_difference_last_rows(A: int, B: int, T: int) -> list[list[int]]:
    """Coefficient rows of S_P(c)=D^(T-1)Q_c(0,1), degree <= B-1."""
    k = T - 1
    rows = []
    for r in range(B):
        rows.append(
            [
                0
                if j <= r
                else factorial(k) // factorial(k - i) * (j - 1 - r) ** (k - i)
                for j in range(B + 1)
                for i in range(A + 1)
            ]
        )
    return rows


def check_explicit_last_jet_identity() -> None:
    A, B, T = 2, 3, 8
    kernel = saturated_kernel_rows(origin_matrix(A, B, T))
    s_rows = divided_difference_last_rows(A, B, T)
    for vector in kernel:
        s_coefficients = [sum(x * y for x, y in zip(row, vector)) for row in s_rows]
        for c in (2, 3, 9, 27):
            q = [
                sum(vector[j * (A + 1) + i] * c**j for j in range(B + 1))
                for i in range(A + 1)
            ]
            lhs = sum(x * y for x, y in zip(raw_last_jet_character(A, T, c), q))
            rhs = (c - 1) ** T * sum(value * c**r for r, value in enumerate(s_coefficients))
            assert lhs == rhs

    # This nonzero polynomial has T exact origin jets but its last-jet
    # divided-difference polynomial vanishes identically.  Hence every c,
    # not merely finitely many levels, kills this explicit rank-one read.
    witness = [1701, 573, 55, -6636, -1620, -944, 5019, -2115, 361, -84, 12, 0]
    o = fmpz_mat(origin_matrix(A, B, T))
    assert all(x == 0 for x in (o * fmpz_mat([[x] for x in witness])).entries())
    assert all(sum(x * y for x, y in zip(row, witness)) == 0 for row in s_rows)
    assert any(witness)


def check_last_jet_is_not_top_smith() -> None:
    # A large gap: the explicit last-jet primitive content is only 4, while
    # the actual largest Smith invariant is 1536.  This prevents identifying
    # the convenient divided-difference read with the abstract top quotient.
    A, B, T, c = 3, 4, 14, 3
    kernel = saturated_kernel_rows(origin_matrix(A, B, T))
    image = read_on_kernel(specialization_rows(A, B, c), kernel)
    top = smith_factors(image)[-1]
    raw = raw_last_jet_character(A, T, c)
    common = reduce(gcd, (abs(x) for x in raw))
    primitive = [x // common for x in raw]
    values = [sum(primitive[i] * image[i][j] for i in range(A + 1)) for j in range(len(image[0]))]
    content = reduce(gcd, (abs(x) for x in values))
    assert top == 1536
    assert content == 4


def check_many_top_quotients_have_a_large_common_kernel() -> None:
    A, B, T = 3, 6, 6
    origin = origin_matrix(A, B, T)
    kernel = saturated_kernel_rows(origin)
    ambient_rank = (A + 1) * (B + 1)
    assert len(kernel) == ambient_rank - T == 22

    full_rows = list(origin)
    characters = {}
    hnf_bases = {}
    for n in range(1, B + 2):
        c = 3**n
        image = read_on_kernel(specialization_rows(A, B, c), kernel)
        D, ell, h = top_smith_character(image)
        characters[c] = (D, ell)
        hnf_bases[c] = h
        full_rows.append(
            [ell[i] * c**j for j in range(B + 1) for i in range(A + 1)]
        )

    # All seven selected top characters are independent on K in this case,
    # yet their exact common zero set still has rank 22-7=15.
    stacked = sp.Matrix(full_rows)
    assert stacked.rank() - T == B + 1
    assert ambient_rank - stacked.rank() == 15

    # A compact explicit witness already kills the c=3 and c=9 top reads,
    # while both returned polynomials remain nonzero.
    witness = [157, 218, 83, 12, -164, -68, 53, -13, 7] + [0] * 19
    assert sp.Matrix(origin) * sp.Matrix(witness) == sp.zeros(T, 1)
    for c in (3, 9):
        q = [
            sum(witness[j * (A + 1) + i] * c**j for j in range(B + 1))
            for i in range(A + 1)
        ]
        assert any(q)
        ell = characters[c][1]
        assert sum(x * y for x, y in zip(ell, q)) == 0

    # Divisibility of c-1 does not produce nested return lattices.  The
    # rational transition has a denominator already at 3 -> 9 and 9 -> 81.
    t39 = hnf_bases[3].inv() * hnf_bases[9]
    t981 = hnf_bases[9].inv() * hnf_bases[81]
    assert any(x.q != 1 for x in t39)
    assert any(x.q != 1 for x in t981)
    assert t39[3, 0] == sp.Rational(67, 2)
    assert t981[1, 0] == sp.Rational(-115, 8)


def check_rank_bound_and_active_budget() -> None:
    # For any predetermined L scalar quotient reads, rank-nullity alone gives
    # rank(common kernel) >= rank(K)-L.  At L=B+1 this retains the full AB
    # power in the active tuple.
    t0 = sp.Rational(6, 5)
    t1 = sp.Rational(3, 5)
    u = sp.Rational(27, 20)
    assert t0 + t1 == sp.Rational(9, 5)
    assert t1 < t0 + t1
    assert u > t0

    # If n is logarithmic, both the raw divisor (3^n-1)^T and the leading
    # Eulerian coefficient have logarithm of order T*n.  If n has B scale,
    # both have exponent u+t1.  Thus the explicit last-jet row does not give
    # an uncharged scalar surplus.
    assert u + t1 == sp.Rational(39, 20)


def main() -> None:
    check_explicit_last_jet_identity()
    check_last_jet_is_not_top_smith()
    check_many_top_quotients_have_a_large_common_kernel()
    check_rank_bound_and_active_budget()
    print("T4_GROWING_LEVEL_TOP_SMITH_RANKONE=PASS")
    print("EXPLICIT_LAST_JET_DIVIDED_DIFFERENCE_IDENTITY=PASS")
    print("EXPLICIT_LAST_JET_EQUALS_ABSTRACT_TOP_SMITH=FALSE")
    print("B_PLUS_ONE_TOP_QUOTIENTS_FORCE_SURVIVAL=FALSE")
    print("C3_C9_C81_RETURN_LATTICES_NEST=FALSE")
    print("TOP_QUOTIENT_COMMON_KERNEL_RANK_EXAMPLE=15")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()

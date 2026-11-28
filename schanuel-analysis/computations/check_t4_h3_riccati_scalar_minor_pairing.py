"""Exact audit of the scalar Riccati numerator and its signed minor sum."""

from __future__ import annotations

import itertools
from math import comb
from pathlib import Path

from flint import fmpq_mat, fmpz_mat

from check_t4_h3_corner_weight_central_binomial import jet_matrix


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-H3-RICCATI-SCALAR-MINOR-PAIRING-AUDIT.md"


def submatrix(a, rows, cols, rational=True):
    cls = fmpq_mat if rational else fmpz_mat
    return cls([[a[i, j] for j in cols] for i in rows])


def riccati_data(s: int):
    order = s * s // 2
    a = jet_matrix(s, order)
    old = fmpz_mat([[a[i, j] for j in range(s * (s - 1))] for i in range(order)])
    last = fmpz_mat(
        [[a[i, s * (s - 1) + r] for r in range(s)] for i in range(order)]
    )
    endpoint = fmpq_mat([[s**h] for h in range(order)])
    wgram = old * old.transpose()
    winv = wgram.inv()
    riccati = last.transpose() * winv * fmpq_mat(last)
    for i in range(s):
        riccati[i, i] += 1
    forcing = last.transpose() * winv * endpoint
    bmat = fmpq_mat(
        [[riccati[i, j] if j < s - 1 else forcing[i, 0] for j in range(s)] for i in range(s)]
    )
    leading = submatrix(riccati, range(s - 1), range(s - 1))
    numerator = bmat.det() / leading.det()
    weight = bmat.det() / riccati.det()
    direct = riccati.inv() * forcing
    assert weight == direct[s - 1, 0]
    assert numerator > 0
    return a, wgram, riccati, forcing, bmat, numerator, weight


def sign(value) -> int:
    return (value > 0) - (value < 0)


def riccati_checks() -> None:
    for s in range(3, 11):
        _, _, riccati, _, bmat, numerator, weight = riccati_data(s)
        assert weight > 0
        assert comb(s, s // 2) * weight >= 1

        one_signs = {sign(bmat[i, j]) for i in range(s) for j in range(s)}
        two_signs = set()
        for rows in itertools.combinations(range(s), 2):
            for cols in itertools.combinations(range(s), 2):
                two_signs.add(sign(submatrix(bmat, rows, cols).det()))

        solid_signs = {}
        for size in range(1, s + 1):
            signs = set()
            for row0 in range(s - size + 1):
                for col0 in range(s - size + 1):
                    rows = range(row0, row0 + size)
                    cols = range(col0, col0 + size)
                    signs.add(sign(submatrix(bmat, rows, cols).det()))
            solid_signs[size] = tuple(sorted(signs))

        # The final adjacent Desnanot--Jacobi diamond.  The identity is exact,
        # but its right side is a difference of two nonzero products.
        n = s - 1
        core = submatrix(bmat, range(s - 2), range(s - 2)).det()
        d00 = submatrix(bmat, range(s - 1), range(s - 1)).det()
        d11 = submatrix(bmat, list(range(s - 2)) + [n], list(range(s - 2)) + [n]).det()
        d01 = submatrix(bmat, range(s - 1), list(range(s - 2)) + [n]).det()
        d10 = submatrix(bmat, list(range(s - 2)) + [n], range(s - 1)).det()
        assert bmat.det() * core == d00 * d11 - d01 * d10
        assert d00 * d11 > 0 and d01 * d10 > 0
        assert any(-1 in solid_signs[size] for size in range(1, s))
        print(
            f"s={s} sign(n_s)={sign(numerator):+d} "
            f"signs(B entries)={sorted(one_signs)} signs(2x2)={sorted(two_signs)} "
            f"solid={solid_signs} "
            f"DodgsonProducts=({sign(d00*d11):+d},{sign(d01*d10):+d})"
        )


def integer_column_matrix(a: fmpz_mat, columns: tuple[int, ...], extra: list[int]) -> fmpz_mat:
    rows = a.nrows()
    return fmpz_mat([[a[h, c] for c in columns] + [extra[h]] for h in range(rows)])


def mixed_minor_checks() -> None:
    # Full enumeration is deliberately stopped at s=4.
    expected_counts = {
        2: (2, 0, 2, 2, 0, 2),
        3: (39, 1, 44, 38, 0, 46),
        4: (5877, 132, 5431, 2690, 0, 8750),
    }
    for s in range(2, 5):
        order = s * s // 2
        a = jet_matrix(s, order)
        endpoint = [s**h for h in range(order)]
        corner = s * s - 1
        corner_column = [a[h, corner] for h in range(order)]
        terms: dict[tuple[int, ...], int] = {}
        total = 0
        positive = negative = zero = 0
        witness = None
        for selection in itertools.combinations(range(s * s), order - 1):
            left = integer_column_matrix(a, selection, endpoint).det()
            right = integer_column_matrix(a, selection, corner_column).det()
            term = int(left * right)
            terms[selection] = term
            total += term
            if term > 0:
                positive += 1
            elif term < 0:
                negative += 1
                witness = witness or selection
            else:
                zero += 1

        _, wgram, _, _, bmat, _, _ = riccati_data(s)
        assert total == int(wgram.det() * bmat.det())
        assert total > 0

        same = opposite = other = not_closed = 0
        for selection, term in terms.items():
            reflected = tuple(sorted((s - 1 - c // s) * s + c % s for c in selection))
            if reflected not in terms:
                not_closed += 1
            elif terms[reflected] == term:
                same += 1
            elif terms[reflected] == -term:
                opposite += 1
            else:
                other += 1
        if s >= 3:
            assert positive and negative
            assert other or not_closed
            assert witness is not None
        assert (positive, negative, zero, same, opposite, other) == expected_counts[s]
        print(
            f"mixed s={s} signs=(+{positive},-{negative},0:{zero}) "
            f"reflection=(same:{same},opposite:{opposite},other:{other},open:{not_closed}) "
            f"negative_witness={witness}"
        )


def report_checks() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "SCALAR_NUMERATOR_DETERMINANT_RATIO:         PROVED",
        "MIXED_CAUCHY_BINET_MINOR_SUM:               PROVED",
        "NUMERATOR_POSITIVE_S_LE_10:                 VERIFIED_EXACTLY",
        "REFLECTION_SIGN_REVERSING_INVOLUTION:       FALSE_AS_NATURAL_PAIRING",
        "DODGSON_POSITIVITY_CLOSURE:                 FALSE_AS_STATED",
        "LGV_UNSIGNED_MINOR_SUM:                     FALSE_AS_STATED",
        "NUMERATOR_POSITIVE_ALL_S:                   OPEN",
        "EXP_MINUS_o_S2_LOWER_BOUND:                 OPEN",
    ):
        assert marker in text, marker


def main() -> None:
    riccati_checks()
    mixed_minor_checks()
    report_checks()
    print("PASS: Riccati scalar numerator/minor-pairing audit")


if __name__ == "__main__":
    main()

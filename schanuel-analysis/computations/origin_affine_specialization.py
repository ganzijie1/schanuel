"""Exact HNF model for origin jets plus the affine condition P(Z,c)=1."""

from __future__ import annotations

from math import factorial

from flint import fmpz_mat


def matrices(a_degree: int, b_degree: int, jets: int, value: int):
    columns = [
        (i, j)
        for j in range(b_degree + 1)
        for i in range(a_degree + 1)
    ]
    origin = fmpz_mat(
        [
            [
                factorial(k) // factorial(k - i) * j ** (k - i)
                if i <= k
                else 0
                for i, j in columns
            ]
            for k in range(jets)
        ]
    )
    specialization = fmpz_mat(
        [
            [value**j if row == i else 0 for i, j in columns]
            for row in range(a_degree + 1)
        ]
    )
    return columns, origin, specialization


def primitive_kernel_rows(matrix: fmpz_mat) -> fmpz_mat:
    transposed_hnf, transform = matrix.transpose().hnf(transform=True)
    zero_rows = [
        row
        for row in range(transposed_hnf.nrows())
        if all(
            transposed_hnf[row, column] == 0
            for column in range(transposed_hnf.ncols())
        )
    ]
    return fmpz_mat(
        [
            [transform[row, column] for column in range(transform.ncols())]
            for row in zero_rows
        ]
    )


def diagnostic(
    a_degree: int,
    b_degree: int,
    jets: int,
    value: int,
    expect_saturated: bool,
) -> None:
    columns, origin, specialization = matrices(a_degree, b_degree, jets, value)
    kernel = primitive_kernel_rows(origin)
    image_generators = kernel * specialization.transpose()
    image_hnf, transform = image_generators.hnf(transform=True)
    nonzero_rows = [
        row
        for row in range(image_hnf.nrows())
        if any(image_hnf[row, column] for column in range(image_hnf.ncols()))
    ]
    image_basis = fmpz_mat(
        [
            [image_hnf[row, column] for column in range(image_hnf.ncols())]
            for row in nonzero_rows
        ]
    )

    diagonal = [
        abs(int(image_basis[i, i]))
        for i in range(min(image_basis.nrows(), image_basis.ncols()))
    ]
    print(
        f"A={a_degree} B={b_degree} T={jets} c={value} "
        f"ambient={len(columns)} kernel={kernel.nrows()} "
        f"image_rank={image_basis.rank()} diagonal={diagonal}"
    )
    assert image_basis.rank() == a_degree + 1
    if expect_saturated:
        assert diagonal == [1] * (a_degree + 1)
    else:
        assert any(factor > 1 for factor in diagonal)
        index = 1
        for factor in diagonal:
            index *= factor
        assert index % (value - 1) == 0


def main() -> None:
    for case in [
        (2, 2, 3, 2, True),
        (2, 2, 5, 2, True),
        (3, 2, 5, 2, True),
        (3, 3, 8, 2, True),
        (4, 3, 10, 2, True),
        (4, 4, 15, 2, True),
        (2, 2, 3, 3, False),
        (3, 3, 8, 4, False),
        (4, 4, 15, 6, False),
    ]:
        diagnostic(*case)


if __name__ == "__main__":
    main()

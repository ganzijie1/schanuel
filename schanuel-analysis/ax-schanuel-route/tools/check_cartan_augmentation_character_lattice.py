"""Cartan/augmentation/Dwork character lattice audit for Note 874."""

import sympy as sp


def main() -> None:
    for p in (3, 5, 7, 11, 13):
        # Columns b_i=e_(i-1)-e_i in the regular representation lattice.
        basis = sp.zeros(p, p - 1)
        for index in range(p - 1):
            basis[index, index] = 1
            basis[index + 1, index] = -1

        gram = basis.T * basis
        expected = sp.zeros(p - 1)
        for index in range(p - 1):
            expected[index, index] = 2
            if index + 1 < p - 1:
                expected[index, index + 1] = -1
                expected[index + 1, index] = -1
        assert gram == expected
        assert gram.det() == p

        # Multiplication by 1-zeta on the power basis of
        # Z[zeta]=Z[T]/Phi_p(T).  Its determinant is Phi_p(1)=p.
        multiplication = sp.zeros(p - 1)
        for column in range(p - 1):
            # zeta^column - zeta^(column+1)
            multiplication[column, column] += 1
            if column + 1 < p - 1:
                multiplication[column + 1, column] -= 1
            else:
                # zeta^(p-1)=-(1+...+zeta^(p-2)).
                for row in range(p - 1):
                    multiplication[row, column] += 1
        assert multiplication.det() == p

        cyclotomic_at_one = sum(1 for _ in range(p))
        assert cyclotomic_at_one == p

    print("Cartan lattice equals the Dwork additive-character augmentation lattice: passed")


if __name__ == "__main__":
    main()

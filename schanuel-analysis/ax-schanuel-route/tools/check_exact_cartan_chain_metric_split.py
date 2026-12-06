"""Exact transverse/residual metric factorization for Note 879."""

import sympy as sp


def main() -> None:
    for blocks in range(1, 30):
        rows = sp.zeros(blocks, blocks + 1)
        for index in range(blocks):
            rows[index, index] = 7
            rows[index, index + 1] = 1

        gram_determinant = sp.factor((rows * rows.T).det())
        geometric_sum = sum(49**power for power in range(blocks + 1))
        assert gram_determinant == geometric_sum

        maximal_minors = []
        for omitted_column in range(blocks + 1):
            columns = [index for index in range(blocks + 1) if index != omitted_column]
            maximal_minors.append(abs(rows[:, columns].det()))
        assert sorted(maximal_minors) == sorted(7**power for power in range(blocks + 1))

        # ||v||^2=D_q/7^(2q), so transverse product times reciprocal kernel
        # norm is exactly 7^q at the level of squared quantities.
        residual_coefficient_squared = sp.Rational(7 ** (2 * blocks), geometric_sum)
        assert sp.simplify(gram_determinant * residual_coefficient_squared) == 7 ** (2 * blocks)

    print("exact Cartan-chain metric splits 7^q off the residual line: passed")


if __name__ == "__main__":
    main()

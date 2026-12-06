import random
import sympy as sp


def block(matrix, rows, cols):
    return matrix.extract(rows, cols)


def main():
    rng = random.Random(986)
    for r in (2, 4, 6):
        k = r // 2
        I = list(range(k))
        J = list(range(r - k, r))
        while True:
            f = sp.Matrix([[rng.randint(-5, 5) for _ in range(r)] for _ in range(r)])
            if f.det() and block(f, I, J).det():
                break
        b = sp.factor(block(f, I, J).det() ** 2 / f.det())
        for scalar in (-3, 2, 7):
            scaled = scalar * f
            b_scaled = sp.factor(block(scaled, I, J).det() ** 2 / scaled.det())
            assert b_scaled == b

        # Diagonal changes preserving the selected coordinate planes have
        # exactly the balanced determinant-line transition factors.
        left_diag = [sp.Integer(rng.randint(1, 5)) for _ in range(r)]
        right_diag = [sp.Integer(rng.randint(1, 5)) for _ in range(r)]
        g = sp.diag(*left_diag)
        h = sp.diag(*right_diag)
        transformed = g * f * h.inv()
        b_transformed = sp.factor(
            block(transformed, I, J).det() ** 2 / transformed.det()
        )
        expected_factor = sp.factor(
            (sp.prod(left_diag[i] for i in I) ** 2 / sp.prod(left_diag))
            / (sp.prod(right_diag[j] for j in J) ** 2 / sp.prod(right_diag))
        )
        assert sp.factor(b_transformed / b) == expected_factor

    for r in range(2, 20, 2):
        k = r // 2
        slopes = [i + sum(i // (7 ** a) for a in range(1, 8) if 7 ** a <= i) for i in range(r)]
        A = sum(slopes)
        A_top = sum(slopes[-k:])
        assert 2 * A_top - A == 2 * (A_top - sp.Rational(k, r) * A)

    print("canonical balanced middle line: PASS")


if __name__ == "__main__":
    main()


import itertools
import math
import random
import sympy as sp


def v_p(value, p):
    value = abs(int(value))
    out = 0
    while value and value % p == 0:
        out += 1
        value //= p
    return out


def main():
    rng = random.Random(989)
    for r in (2, 4, 6, 8):
        k = r // 2
        slopes = sorted(rng.randint(0, 6) for _ in range(r))
        K = sp.diag(*[7 ** a for a in slopes])
        adj = K.adjugate()
        while True:
            D = sp.Matrix([[rng.randint(-4, 4) for _ in range(r)] for _ in range(r)])
            if D.det() != 0 and D[:k, :k].det() != 0:
                break
        C = adj * D * adj
        b_C = sp.factor(C[:k, :k].det() ** 2 / C.det())
        b_D = sp.factor(D[:k, :k].det() ** 2 / D.det())
        quotient = sp.factor(b_C / b_D)
        A = sum(slopes)
        A_bottom = sum(slopes[:k])
        expected_degree = 2 * A - 4 * A_bottom
        assert v_p(sp.numer(quotient), 7) - v_p(sp.denom(quotient), 7) == expected_degree
        assert expected_degree == 4 * (sum(slopes[k:]) - sp.Rational(k, r) * A)

        # Central rescaling of K cancels from the balanced cross coefficient.
        for scalar in (2, 3):
            C_scaled = (scalar * K).adjugate() * D * (scalar * K).adjugate()
            b_scaled = sp.factor(C_scaled[:k, :k].det() ** 2 / C_scaled.det())
            assert b_scaled == b_C

    c_cross = 7 * math.log(7) / 12
    c_pade = 9 * math.log(3) / 4 - 3 * math.log(2)
    assert c_cross - c_pade > 0.74
    print("middle cross-adjugate surplus: PASS")
    print("strict formal margin:", c_cross - c_pade)


if __name__ == "__main__":
    main()


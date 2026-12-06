import itertools
import math

import sympy as sp


T = sp.symbols("T")


def multiplication_matrix(f, g):
    size = f.degree()
    matrix = sp.zeros(size)
    for k in range(size):
        remainder = sp.rem(sp.Poly(T**k, T) * g, f)
        for i in range(size):
            matrix[i, k] = remainder.nth(i)
    return matrix


def bottom_content_from_adjugate(f, g):
    size = f.degree()
    resultant = abs(int(sp.resultant(f, g, T)))
    inverse = sp.Poly(sp.invert(g, f) * resultant, T, domain=sp.ZZ).rem(f)
    q = [int(inverse.nth(i)) for i in range(size)]
    fc = [int(f.nth(i)) for i in range(size)]
    shifted = [
        (q[r - 1] if r else 0) - q[-1] * fc[r]
        for r in range(size)
    ]
    answer = 0
    for r, s in itertools.combinations(range(size), 2):
        minor = abs(q[r] * shifted[s] - q[s] * shifted[r])
        assert minor % resultant == 0
        answer = math.gcd(answer, minor // resultant)
    return answer


def quadratic_subresultant(f, g):
    candidates = [
        h for h in sp.subresultants(f, g, T)
        if sp.degree(h, T) <= 2
    ]
    assert candidates
    return sp.Poly(candidates[0], T, domain=sp.ZZ)


def strip_2_and_3(number):
    while number % 2 == 0:
        number //= 2
    while number % 3 == 0:
        number //= 3
    return number


def main():
    for size in range(3, 15):
        f = sp.Poly(sp.prod(T - 2**i for i in range(1, size + 1)), T, domain=sp.ZZ)
        g = sp.Poly(sp.prod(1 - 3**j * T for j in range(1, size + 1)), T, domain=sp.ZZ)
        bottom = bottom_content_from_adjugate(f, g)
        content = abs(int(quadratic_subresultant(f, g).content()))
        assert content % bottom == 0
        quotient = content // bottom
        assert strip_2_and_3(quotient) == 1
        assert sp.factorint(quotient).get(3, 0) == 3 * (size - 3)

    # A fixed counterexample: S_2 alone does not generate Fitt_2 in general.
    f = sp.Poly(T**4 - 2*T**3 - 3*T**2 + 3*T - 3, T, domain=sp.ZZ)
    g = sp.Poly(T**4 - 3*T**2 - 5*T - 2, T, domain=sp.ZZ)
    assert bottom_content_from_adjugate(f, g) == 1
    subresultant = quadratic_subresultant(f, g)
    assert subresultant.as_expr() == 4*T**2 - 22*T - 8
    assert abs(int(subresultant.content())) == 2

    print("note 2381 checks passed")


if __name__ == "__main__":
    main()

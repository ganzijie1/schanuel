"""Exact residue-channel reconstruction checks for Note 829."""

import sympy as sp


z = sp.symbols("z")


def channels(poly, p):
    outputs = [sp.Integer(0) for _ in range(p)]
    for (degree,), coefficient in sp.Poly(sp.expand(poly), z).terms():
        j = (-degree) % p
        outputs[j] += coefficient * z ** ((degree + j) // p)
    return [sp.expand(x) for x in outputs]


def reconstruct(outputs, p):
    total = 0
    for j, output in enumerate(outputs):
        # Undo psi(z^j f): exponent pk-j; the constant edge occurs only when
        # pk>=j, which is automatic for terms originating from a polynomial.
        for (degree,), coefficient in sp.Poly(output, z).terms():
            original_degree = p * degree - j
            if original_degree >= 0:
                total += coefficient * z**original_degree
    return sp.expand(total)


def main() -> None:
    p = 5
    a, pi = sp.symbols("a pi")
    S = pi * (z**3 + a*z - z ** (3 * p) - a**p * z**p)
    for m in range(1, 10):
        f = sp.expand(S**m)
        output = channels(f, p)
        assert any(x != 0 for x in output)
        assert sp.expand(reconstruct(output, p) - f) == 0

    print("all Dwork residue channels reconstruct the nonzero numerator: passed")


if __name__ == "__main__":
    main()


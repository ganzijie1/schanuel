"""Exact audits for Note 1745: collision Hermite--CRT reconstruction."""

import importlib.util
from pathlib import Path

import sympy as s


q, eps = s.symbols("q eps")


def load_note_1742_checker():
    source = Path(__file__).with_name(
        "check-clean-star-inverse-pole-compression.py")
    spec = importlib.util.spec_from_file_location("clean_inverse", source)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def multiplicities(m):
    return {
        d: (m - 1 if d == 0 else m - abs(d))
        for d in range(-(m - 1), m)
    }


def collision_polynomial(m):
    return s.prod((q - d) ** h for d, h in multiplicities(m).items())


def truncate_at(expression, d, h):
    shifted = s.Poly(s.expand(expression.subs(q, d + eps)), eps)
    return s.expand(sum(shifted.coeff_monomial(eps**j) * (q - d)**j
                        for j in range(h)))


def crt_remainder(expression, m):
    """Reconstruct expression modulo S from all collision jets."""
    modulus = s.Poly(collision_polynomial(m), q, domain=s.QQ)
    answer = s.Poly(0, q, domain=s.QQ)
    for d, h in multiplicities(m).items():
        local_modulus = s.Poly((q - d)**h, q, domain=s.QQ)
        complementary = s.div(modulus, local_modulus)[0]
        inverse = s.invert(complementary, local_modulus)
        assert s.rem(complementary * inverse, local_modulus).as_expr() == 1
        jet = s.Poly(truncate_at(expression, d, h), q, domain=s.QQ)
        local_value = s.rem(inverse * jet, local_modulus)
        answer += complementary * local_value
    return s.rem(answer, modulus).as_expr()


if __name__ == "__main__":
    checker = load_note_1742_checker()

    # Pure CRT identities and degree ledger in a wider range.
    for m in range(2, 13):
        hs = multiplicities(m)
        assert sum(hs.values()) == m*m - 1
        S = s.Poly(collision_polynomial(m), q, domain=s.QQ)
        assert S.degree() == m*m - 1
        for d, h in hs.items():
            local = s.Poly((q - d)**h, q, domain=s.QQ)
            Sd = s.div(S, local)[0]
            Td = s.invert(Sd, local)
            assert Td.degree() < h
            assert s.rem(Sd * Td, local).as_expr() == 1

    # Reconstruct the actual clean inverse numerator.  A polynomial of
    # degree D is its CRT remainder plus its leading coefficient times S.
    for m in range(1, 5):
        matrix = checker.coefficient_matrix(m, s.Integer(3))
        S = s.expand(collision_polynomial(m))
        numerator = (matrix.inv() * S).applyfunc(s.cancel)
        D = m*m - 1
        for entry in numerator:
            assert not s.denom(entry).has(q)
            remainder = crt_remainder(entry, m) if D else s.Integer(0)
            leading = s.Poly(entry, q).coeff_monomial(q**D)
            assert s.expand(entry - remainder - leading*S) == 0

    print("PASS: collision Hermite--CRT reconstructs the clean inverse")

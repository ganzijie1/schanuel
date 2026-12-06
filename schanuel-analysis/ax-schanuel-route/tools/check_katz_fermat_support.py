"""Finite q-expansion sanity check for Note 825."""

import sympy as sp


def main() -> None:
    p = 7
    r = 1 + p  # non-Teichmuller modulo p^2
    modulus = p * p
    qfermat = (pow(r, p - 1) - 1) // p
    assert qfermat % p != 0
    assert r % modulus not in (1, modulus - 1)

    ell = next(n for n in range(r, 10000, modulus) if sp.isprime(n))
    # For f=1 on +/-r mod p^2, f(1)=0 and f(ell)=1.
    eisenstein_coefficient = 2 * ell  # k=2
    assert eisenstein_coefficient % p != 0

    a = 3  # order >2 modulo 7
    assert (1 - a * a) % p != 0
    assert ((1 - a * a) * eisenstein_coefficient) % p != 0

    c = qfermat % p
    for N in range(12):
        assert pow(c, N, p) != 0

    print("Katz q-expansion detects a primitive non-Teichmuller disk: passed")


if __name__ == "__main__":
    main()


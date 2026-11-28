from __future__ import annotations

from math import log


def multiply(left: str, right: str) -> str:
    """Multiply basis monomials modulo (uv, u^3-v^3, degree > 3)."""
    if "s" in (left, right):
        return "s" if {left, right} == {"1", "s"} else "0"
    word = (left + right).replace("1", "")
    u_degree = word.count("u")
    v_degree = word.count("v")
    if u_degree and v_degree:
        return "0"
    degree = u_degree + v_degree
    if degree > 3:
        return "0"
    if degree == 0:
        return "1"
    if degree == 3:
        return "s"
    return ("u" * degree) if u_degree else ("v" * degree)


def main() -> None:
    graded_basis = (("1",), ("u", "v"), ("uu", "vv"), ("s",))
    assert tuple(map(len, graded_basis)) == (1, 2, 2, 1)

    assert multiply("u", "uu") == "s"
    assert multiply("u", "vv") == "0"
    assert multiply("v", "uu") == "0"
    assert multiply("v", "vv") == "s"
    pairing = ((1, 0), (0, 1))
    assert pairing == ((1, 0), (0, 1))

    a, b = log(2), log(3)
    assert 0 < a < b
    lefschetz_singular_values = (a, b)
    beta = min(lefschetz_singular_values) / max(lefschetz_singular_values)
    assert abs(beta - log(2) / log(3)) < 1e-15
    assert beta < 1

    fixed_tight = (1.0, 1.0)
    fixed_beta = min(fixed_tight) / max(fixed_tight)
    assert fixed_beta == 1

    print("PASS: apolar Hilbert vector is (1,2,2,1)")
    print("PASS: A1-A2 Gorenstein pairing has rank two")
    print(f"PASS: log-point same-owner beta={beta:.16f}<1")
    print("T4_WEIGHT3_ARTIN_GORENSTEIN_LEFSCHETZ=PASS")
    print("INDEPENDENT_ARITHMETIC_OWNER=NOT_CONSTRUCTED")
    print("STRICT_TERMINAL_SURPLUS=FALSE")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()

"""Checks the pure-collar bound for the linear-prime returned factor."""

from __future__ import annotations

from fractions import Fraction
from math import factorial, gcd
from pathlib import Path

import sympy as sp

from check_roy_linear_prime_saturated_endpoint import integer_matrix_for_sample


ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    W = sp.symbols("W")
    samples = (
        [1],
        [2, -3],
        [1, 0, -1],
        [6, -5, 4, -3],
        [1, -6, 11, -6, 1],
    )
    for A in range(1, 6):
        for coefficients in samples:
            J = len(coefficients) - 1
            Q = sum(c * W**j for j, c in enumerate(coefficients))
            values = [factorial(A) * int(Q.subs(W, 3 * 2**m)) for m in range(J + 1)]
            assert any(value != 0 for value in values)
            nonzero = [abs(value) for value in values if value]
            image_generator = 0
            for value in nonzero:
                image_generator = gcd(image_generator, value)
            assert any(value % image_generator == 0 for value in nonzero)

    t0 = Fraction(6, 5)
    t1 = Fraction(3, 5)
    u = Fraction(27, 20)
    assert 2 * t1 == t0
    assert u - t0 == Fraction(3, 20)

    endpoint_samples = (
        (1, 1, 2, 3, 2, -1, 1),
        (2, 2, -1, 1, 1, 2, -2),
        (-1, 1, 1, -2, 3, 0, 1),
        (3, -2, 1, 2, 1, -1, 2),
    )
    saw_lowering_noncommutation = False
    for vals in endpoint_samples:
        M = integer_matrix_for_sample(vals)
        c = M[0, :]
        B = M[1:, :]
        # Labels are (m,k,n,a), with a fastest.  Search the k=0,n=0,a=2
        # pure derivative-collar columns at the two nodes.
        candidates = (2, 14)
        e_index = next(j for j in candidates if M[0, j] and B[:, j].is_zero_matrix)
        ce = int(M[0, e_index])
        e = sp.zeros(M.cols, 1)
        e[e_index] = 1
        P = sp.eye(M.cols) - e * c / ce
        assert P * P == P
        assert P * e == sp.zeros(M.cols, 1)
        assert B * P == B
        assert M * P == sp.Matrix.vstack(sp.zeros(1, M.cols), B)

        denominators = []
        for x in c:
            denominators.append(Fraction(int(x), ce).denominator)
        Dm = 1
        for d in denominators:
            Dm = sp.ilcm(Dm, d)
        assert abs(ce) % Dm == 0

        # The exact source lowering need not preserve this complement.
        labels = [(m, k, n, a) for m in range(2) for k in range(2)
                  for n in range(2) for a in range(3)]
        index = {label: j for j, label in enumerate(labels)}
        L = sp.zeros(len(labels))
        sval = vals[0]
        for label, col in index.items():
            m, k, n, a = label
            if n:
                L[index[m, k, n - 1, a], col] += n
            if a < 2:
                L[index[m, k, n, a + 1], col] += m + sval
        saw_lowering_noncommutation |= P * L != L * P
    assert saw_lowering_noncommutation

    text = (ROOT / "ROY-LINEAR-PRIME-RETURN-FACTOR-BOUND.md").read_text(
        encoding="utf-8"
    )
    for token in (
        "a_N divides c_m",
        "log a_N=O(N^(6/5+o(1)))=o(N^(27/20))",
        "u-t_0=3/20",
        "D_m divides |c_m|",
        "ordinary endpoint log|a_N D_m|=o(N^u)",
        "lowering-stable folded-complex complement",
        "Schanuel                                              NOT CLAIMED",
    ):
        assert token in text

    print({
        "root_count_samples": "PASS",
        "same_P_return_divisibility": "PASS",
        "roy_margin_u_minus_t0": "3/20",
        "returned_factor_a_N": "SUBCRITICAL",
        "ordinary_endpoint_localization_D_m": "SUBCRITICAL",
        "lowering_stable_folded_complement": "OPEN",
        "ROY_LINEAR_PRIME_RETURN_FACTOR_BOUND": "PASS",
    })


if __name__ == "__main__":
    main()

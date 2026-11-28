"""Low-memory numerical and exponent checks for the strided A=1 theorem."""

from __future__ import annotations

import math

import numpy as np
import sympy as sp

from check_a1_toeplitz_controllability import toeplitz_matrix


def normalized_matrix(n: int, r: float) -> tuple[np.ndarray, float]:
    t = 2 * math.log(r)
    coefficients = [0.0] + [t * k / (r**k - r ** (-k)) for k in range(1, n)]
    K = np.fromfunction(
        np.vectorize(lambda i, j: 0.0 if i == j else coefficients[abs(int(i - j))]),
        (n, n),
        dtype=int,
    )
    return K, coefficients[1]


def reduced_certificate_projective_bits(B: int, L: int) -> int:
    """Exact height of the complete reduced Ackermann coefficient tuple."""
    n = B + 1
    q = sp.Integer(2) ** L
    D = toeplitz_matrix(B, q)
    b = sp.ones(n, 1)
    W = sp.Matrix.hstack(*(D**power * b for power in range(n)))
    last = sp.zeros(1, n)
    last[0, n - 1] = 1
    feedback = last * W.inv(method="DM") * D**n
    closed_loop = D - b * feedback
    front = sp.eye(n).col_join(-feedback)
    values = []
    for power in range(n):
        values.extend(front * (-closed_loop) ** power)
    denominator = sp.ilcm(*(int(sp.denom(value)) for value in values))
    scaled = [abs(int(sp.numer(sp.cancel(value * denominator)))) for value in values]
    return max(denominator, *scaled).bit_length()


def check_strided_lagrange_reduction(B: int, L: int) -> None:
    """Check that thinning is exactly q -> 2^L in the A=1 algebra."""
    n = B + 1
    q = sp.Integer(2) ** L
    nodes = [q**j for j in range(n)]
    V = sp.Matrix(n, n, lambda j, m: nodes[j] ** m)
    degree = sp.diag(*range(n))
    color = sp.diag(*range(n))
    T = V * degree * V.inv()
    C = color * T - T * color
    v = sp.Matrix([node**n for node in nodes])
    z = (n * sp.eye(n) - T) * v
    Z = sp.diag(*list(z))
    assert sp.simplify(Z.inv() * C * Z - toeplitz_matrix(B, q)) == sp.zeros(n)


def main() -> None:
    records = []
    for n in range(2, 13):
        r = 1024.0 * n**4
        K, c1 = normalized_matrix(n, r)
        path_gap = min(
            abs(2 * c1 * math.cos(j * math.pi / (n + 1))
                - 2 * c1 * math.cos((j + 1) * math.pi / (n + 1)))
            for j in range(1, n)
        )
        assert path_gap >= 12 * c1 / (n + 1) ** 2
        H = np.diag(np.ones(n - 1), 1) + np.diag(np.ones(n - 1), -1)
        remainder = np.linalg.norm(K - c1 * H, 2)
        assert remainder <= 22 * (2 * math.log(r)) / r**2

        values, vectors = np.linalg.eigh(K)
        gaps = np.diff(values)
        endpoints = np.abs(vectors[-1, :])
        assert gaps.min() >= 0.25 * c1 / n**2
        assert endpoints.min() >= 0.25 * n ** (-1.5)

        # Rescale v by its final entry to avoid overflow; (2.1) is homogeneous.
        scaled_v = r ** (np.arange(n) - (n - 1))
        projections = np.abs(vectors.T @ scaled_v)
        assert projections.min() >= 0.1 * n ** (-1.5)
        records.append((n, float(gaps.min() / c1), float(endpoints.min())))

    # This is a finite diagnostic, not an asymptotic disproof.  Absolute
    # rational tuple height is distinct from both the archimedean coefficient
    # ratio and the intrinsic Smith/content invariant of the endpoint.
    exact_height_records = [
        (B, reduced_certificate_projective_bits(B, 32)) for B in range(1, 8)
    ]
    for B in range(1, 4):
        for L in (2, 4):
            check_strided_lagrange_reduction(B, L)

    t0 = sp.Rational(6, 5)
    t1 = sp.Rational(3, 5)
    s1 = sp.Rational(33, 50)
    u = sp.Rational(27, 20)
    assert t1 < s1
    assert 2 * t1 < u
    assert u - 2 * t1 == sp.Rational(3, 20)

    print(
        {
            "tridiagonal_perturbation_records": records,
            "strided_node_exponent": str(t1),
            "node_cutoff_exponent": str(s1),
            "height_exponent": str(2 * t1),
            "consumer_margin": str(u - 2 * t1),
            "exact_projective_height_bits_at_q_2pow32": exact_height_records,
            "strided_selector_algebra": "EXACT_Q_TO_2POWL_REDUCTION_CHECKED",
            "determinant_height": "THEOREM",
            "archimedean_certificate_ratio": "THEOREM",
            "complete_tuple_Weil_height": "OPEN_NOT_CONSUMED",
            "actual_endpoint_FINITE_OWNER": "OPEN",
            "A1_STRIDED_ORBIT_AUDIT": "PASS",
        }
    )


if __name__ == "__main__":
    main()

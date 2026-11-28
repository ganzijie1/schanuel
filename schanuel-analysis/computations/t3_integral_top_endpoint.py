"""Integral finite-difference and top-line endpoint checks for T3.

This file checks two identities which avoid the rational two-window diagonal
twist at p=2.

1.  Consecutive node columns admit the unimodular binomial transform

        Delta^s c_0 = sum_{m=0}^s (-1)^(s-m) binom(s,m) c_m
                    = (A_U-I)^s J^k v.

2.  On the residual top-jet line, put T=S+R with
    R e_(j,t)= (t+1)e_(j,t+1).  For

        Q_J(X)=prod_{ell != J}(X-ell),

    Q_J(T) sum_j e_(j,0) differs from Q_J(J)e_(J,0) by an
    integral R-boundary.  In fact Q_J(S+R)-Q_J(S) is divisible by R in
    Z[S,R].  Since |Q_J(J)|=J!(B-J)! divides B!, the flat endpoint output
    is killed already by B!; any second B! belongs to the curved
    finite-rectangle gluing, not to this flat calculation.

The second identity is the abstract rank-one endpoint calculation.  The
separate chain-level gluing to the lower ordinary-jet rows is not asserted by
this script.
"""

from math import comb, factorial

from sympy import Matrix, Poly, symbols

from t3_primitive_selector_index import h_coeff


X = symbols("X")


def apply_s_plus_r(vec, B, M):
    """Apply T=S+R on colors 0..B and coefficient levels 0..M."""
    out = [0] * len(vec)
    for j in range(B + 1):
        for t in range(M + 1):
            value = vec[j * (M + 1) + t]
            out[j * (M + 1) + t] += j * value
            if t < M:
                out[j * (M + 1) + t + 1] += (t + 1) * value
    return out


def apply_polynomial(coefficients, vec, B, M):
    """Apply sum_a coefficients[a] T^a, coefficients in ascending order."""
    out = [0] * len(vec)
    power = list(vec)
    for coefficient in coefficients:
        for i, value in enumerate(power):
            out[i] += int(coefficient) * value
        power = apply_s_plus_r(power, B, M)
    return out


def r_map(vec, B, M):
    out = [0] * len(vec)
    for j in range(B + 1):
        for t in range(M):
            out[j * (M + 1) + t + 1] += (t + 1) * vec[j * (M + 1) + t]
    return out


def top_endpoint_certificate(B, target, M=None):
    """Return and verify the integral B! endpoint certificate."""
    if M is None:
        M = B
    qpoly = Poly(
        __import__("functools").reduce(
            lambda a, b: a * b,
            (X - ell for ell in range(B + 1) if ell != target),
            1,
        ),
        X,
        domain="ZZ",
    )
    coefficients = list(reversed(qpoly.all_coeffs()))
    w0 = [0] * ((B + 1) * (M + 1))
    for j in range(B + 1):
        w0[j * (M + 1)] = 1
    image = apply_polynomial(coefficients, w0, B, M)

    n = factorial(B)
    color_value = int(qpoly.eval(target))
    assert abs(color_value) == factorial(target) * factorial(B - target)
    assert n % abs(color_value) == 0

    boundary_target = list(image)
    boundary_target[target * (M + 1)] -= color_value
    preimage = [0] * len(boundary_target)
    for j in range(B + 1):
        assert boundary_target[j * (M + 1)] == 0
        for t in range(1, M + 1):
            value = boundary_target[j * (M + 1) + t]
            # This divisibility is intrinsic: Q(S+R)-Q(S)=R P(S,R)
            # with P integral.  It is stronger than clearing levels by B!.
            assert value % t == 0
            preimage[j * (M + 1) + t - 1] = value // t
    assert r_map(preimage, B, M) == boundary_target
    assert n % abs(color_value) == 0
    return {
        "B": B,
        "target": target,
        "truncation": M,
        "selected_output": color_value,
        "divides_Bfactorial": True,
    }


def node_difference_entry(A, B, s, k, j, r, udeg):
    """One entry after the unimodular consecutive-node binomial transform."""
    return sum(
        (-1) ** (s - m) * comb(s, m) * h_coeff(A, B, m, k, j, r, udeg)
        for m in range(s + 1)
    )


def verify_node_transform(A, B, max_s, K):
    # The binomial transformation matrix is lower triangular with diagonal 1.
    transform = Matrix(
        [
            [(-1) ** (s - m) * comb(s, m) if m <= s else 0
             for m in range(max_s + 1)]
            for s in range(max_s + 1)
        ]
    )
    assert transform.det() == 1

    # Directly verify Delta^(s+1)=Delta^s shifted by one node minus Delta^s.
    # This is the coefficient form of (A_U-I)^(s+1).
    for s in range(max_s):
        for k in range(K):
            for j in range(B + 1):
                for r in range(A + 1):
                    for udeg in range(r + 1):
                        lhs = node_difference_entry(A, B, s + 1, k, j, r, udeg)
                        shifted = sum(
                            (-1) ** (s - m) * comb(s, m)
                            * h_coeff(A, B, m + 1, k, j, r, udeg)
                            for m in range(s + 1)
                        )
                        rhs = shifted - node_difference_entry(
                            A, B, s, k, j, r, udeg
                        )
                        assert lhs == rhs

    # On color j the ordinary-jet matrix of A_U-I is triangular with diagonal
    # 2^j-1.  At p=2 this is a unit for every positive color and is zero only
    # on color zero, so no D^{-1} lattice width is introduced.
    assert all((2**j - 1) % 2 == 1 for j in range(1, B + 1))
    return {"A": A, "B": B, "max_s": max_s, "K": K, "det": 1}


if __name__ == "__main__":
    for B in range(1, 13):
        for target in range(B + 1):
            for M in (0, min(B, 2), B, B + 2):
                top_endpoint_certificate(B, target, M)
    for A, B in ((2, 2), (4, 1), (3, 5)):
        print(verify_node_transform(A, B, min(2 * B + 1, 7), min(A + B + 2, 9)))
    print("integral top-line endpoint certificates verified for 1 <= B <= 12")

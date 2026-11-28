from fractions import Fraction
from math import comb, exp, factorial
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "OM3-COHERENT-DIVIDED-DIFFERENCE-NEAR-KERNEL.md"


def solve(a, b):
    """Exact Gauss-Jordan solve a x=b over Q."""
    n = len(a)
    aug = [[Fraction(a[i][j]) for j in range(n)] + [Fraction(b[i])]
           for i in range(n)]
    for j in range(n):
        p = next(i for i in range(j, n) if aug[i][j])
        aug[j], aug[p] = aug[p], aug[j]
        q = aug[j][j]
        aug[j] = [z / q for z in aug[j]]
        for i in range(n):
            if i != j and aug[i][j]:
                q = aug[i][j]
                aug[i] = [aug[i][c] - q * aug[j][c] for c in range(n + 1)]
    return [aug[i][-1] for i in range(n)]


def divided_difference_vector(A, B):
    # E[row=(h,a), degree=d] = D^a X^d at h.  The weights lambda
    # solve E^T lambda=e_n, i.e. extract the leading Hermite coefficient.
    labels = [(h, a) for h in range(B + 1) for a in range(A + 1)]
    L = len(labels)
    E = []
    for h, a in labels:
        E.append([
            Fraction(factorial(d), factorial(d - a)) * h ** (d - a)
            if d >= a else Fraction(0)
            for d in range(L)
        ])
    ET = [[E[i][d] for i in range(L)] for d in range(L)]
    rhs = [Fraction(0)] * (L - 1) + [Fraction(1)]
    lam = solve(ET, rhs)
    x = [factorial(a) * lam[i] for i, (_, a) in enumerate(labels)]
    return labels, lam, x


def reciprocal_series(coeffs, degree):
    """Series of 1/sum coeffs[j]t^j through the requested degree."""
    out = [Fraction(0)] * (degree + 1)
    out[0] = 1 / coeffs[0]
    for q in range(1, degree + 1):
        out[q] = -sum(coeffs[j] * out[q - j]
                      for j in range(1, min(q, len(coeffs) - 1) + 1)) / coeffs[0]
    return out


def explicit_residue_x(A, B, h):
    # omega_h(h+t)=prod_(j!=h)(h-j+t)^(A+1), truncated at degree A.
    poly = [Fraction(1)]
    for j in range(B + 1):
        if j == h:
            continue
        factor = [Fraction(comb(A + 1, q) * (h - j) ** (A + 1 - q))
                  for q in range(A + 2)]
        nxt = [Fraction(0)] * min(len(poly) + len(factor) - 1, A + 1)
        for r, u in enumerate(poly):
            for q, v in enumerate(factor):
                if r + q <= A:
                    nxt[r + q] += u * v
        poly = nxt
    c = reciprocal_series(poly, A)
    return [c[A - a] for a in range(A + 1)]


def row_entry(m, k, a, h, y):
    ans = Fraction(0)
    for r in range(min(a, k) + 1):
        ans += (Fraction(h ** (k - r), factorial(k - r))
                * Fraction((m * y) ** (a - r), factorial(a - r))
                / factorial(r))
    # checker uses rational y and exp(myh) is kept as a common float factor
    return float(ans) * exp(float(m * y * h))


def derivative_row(m, k, n, t, y):
    ans = 0.0
    p = float(m * y)
    for r in range(min(n, k) + 1):
        ans += comb(n, r) * p ** (n - r) * t ** (k - r) / factorial(k - r)
    return exp(p * t) * ans


def main():
    for A, B in [(1, 1), (2, 1), (1, 2), (2, 2)]:
        labels, lam, x = divided_difference_vector(A, B)
        L = len(labels)
        n = L - 1

        # Residues give x_(a,h) as a local reciprocal-series coefficient.
        by_label = dict(zip(labels, x))
        for h in range(B + 1):
            explicit = explicit_residue_x(A, B, h)
            for a in range(A + 1):
                assert by_label[(h, a)] == explicit[a]

        # The functional kills lower monomials and sends X^n to one.
        for d in range(L):
            got = sum(
                lam[i] * (Fraction(factorial(d), factorial(d - a))
                          * h ** (d - a) if d >= a else 0)
                for i, (h, a) in enumerate(labels)
            )
            assert got == (1 if d == n else 0)

        # Gx equals the divided difference row by row.  Use y=1 so all
        # exponentials can be compared after direct floating evaluation.
        y = Fraction(1)
        M = B + 2  # also checks rows omitted by the square node packet
        for m in range(M + 1):
            for k in range(A + 4):
                gx = sum(float(x[i]) * row_entry(m, k, a, h, y)
                         for i, (h, a) in enumerate(labels))
                dd = sum(float(lam[i])
                         * derivative_row(m, k, a, h, y)
                         for i, (h, a) in enumerate(labels))
                assert abs(gx - dd) <= 1e-8 * max(1.0, abs(dd))

                # Sample the exact derivative majorant on [0,B].
                major = exp(B + M * B) * (1 + M) ** n
                for q in range(17):
                    t = B * q / 16
                    assert abs(derivative_row(m, k, n, t, y)) <= major * (1 + 1e-12)

    # On 0<epsilon<8/29 the obstruction exponent 1+epsilon is strictly
    # above every term of the proposed max-type target.
    for eps in [Fraction(1, 100), Fraction(1, 10), Fraction(1, 4), Fraction(8, 29)]:
        obstruction = 1 + eps
        target = max(Fraction(1), 2 * eps, 1 + eps / 4)
        assert obstruction > target
        assert 2 * eps < obstruction

    text = REPORT.read_text(encoding="utf-8")
    for anchor in [
        "FULL_NODE_OVERSAMPLED_NEAR_KERNEL_BOUND     = PROVED",
        "MAXTYPE_COHERENT_GRAM_TARGET                = FALSE",
        "CURRENT_RELATION_QUOTIENT_ESCAPE             = TYPE-INVALID",
        "CORRECTED_CERTIFICATE_RESULTANT_ENDPOINT      = OPEN",
        "SCHANUEL                                     = NOT CLAIMED",
    ]:
        assert anchor in text

    print("PASS: coherent divided-difference near-kernel and epsilon obstruction")


if __name__ == "__main__":
    main()

from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "CURVE-NORM-HASSE-ORBIT-RECURRENCE-BARRIER.md"


def shift(expr, m, amount=1):
    return sp.expand(expr.subs(m, m + amount))


def apply_factor(expr, m, lam, multiplicity):
    out = expr
    for _ in range(multiplicity):
        out = sp.expand(shift(out, m) - lam * out)
    return out


def main():
    # A small exact model of (2.4).  N(m) has degree d and nonzero leading
    # coefficient; S(m)^d has every frequency 0,...,dB.
    A, B, d = 2, 2, 2
    m = sp.symbols("m", integer=True)
    norm_poly = (m**d + m + 1) ** A
    spectral = sum(3**b * 2 ** (b * m) for b in range(B + 1)) ** d
    seq = sp.expand(norm_poly * spectral)

    # Substitute X=2^m to inspect the exact frequency polynomial.
    X = sp.symbols("X")
    spectral_X = sp.expand(sum(3**b * X**b for b in range(B + 1)) ** d)
    frequencies = [c for c in range(d * B + 1) if spectral_X.coeff(X, c) != 0]
    assert frequencies == list(range(d * B + 1))

    multiplicity = d * A + 1
    annihilated = seq
    for c in frequencies:
        annihilated = apply_factor(annihilated, m, 2**c, multiplicity)
    assert sp.simplify(annihilated) == 0

    # Each frequency has polynomial coefficient of exact degree dA, so one
    # fewer copy of its own factor cannot annihilate that component.
    for c in frequencies:
        component = spectral_X.coeff(X, c) * norm_poly * 2 ** (c * m)
        residual = apply_factor(component, m, 2**c, multiplicity - 1)
        assert sp.simplify(residual) != 0

    z = sp.symbols("z")
    recurrence = sp.prod((z - 2**c) ** multiplicity for c in frequencies)
    forced_log2 = multiplicity * sum(frequencies)
    assert abs(sp.Poly(recurrence, z).TC()) == 2**forced_log2
    assert forced_log2 == (d * A + 1) * d * B * (d * B + 1) // 2

    eps = sp.symbols("eps", positive=True)
    gap = sp.expand((1 + 2 * eps) - (1 + 3 * eps / 8))
    assert gap == 13 * eps / 8

    text = REPORT.read_text(encoding="utf-8")
    anchors = [
        "ROY TRANSLATIONS AND D-HASSE JETS = ONE ORBIT          PROVED",
        "ONCE-PAID RECURRENCE HEIGHT Omega_G(A B^2)              PROVED",
        "EPSILON-TRACK STRUCTURAL RECURRENCE ROUTE                SUPERCRITICAL",
        "ROY-SMALLNESS-DEPENDENT SPECTRAL COLLAPSE                OPEN",
        "SCHANUEL                                                  NOT CLAIMED",
    ]
    for anchor in anchors:
        assert anchor in text

    print("curve norm-Hasse orbit recurrence barrier: PASS")
    print(f"frequencies={frequencies}, multiplicity={multiplicity}")
    print(f"forced log2 constant coefficient={forced_log2}")
    print(f"epsilon exponent gap={gap}")


if __name__ == "__main__":
    main()

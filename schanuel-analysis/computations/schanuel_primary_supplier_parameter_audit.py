from fractions import Fraction
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / "SCHANUEL-GATE-I-PRIMARY-TRANSCENDENCE-SUPPLIER-AUDIT-2026-11-26.md"


def main() -> None:
    t0 = Fraction(6, 5)
    t1 = Fraction(3, 5)
    s0 = Fraction(32, 25)
    s1 = Fraction(33, 50)
    u = Fraction(27, 20)

    beta = Fraction(1, 1) / t0
    tau = s0 / t0
    nu = u / t0
    assert (beta, tau, nu) == (Fraction(5, 6), Fraction(16, 15), Fraction(9, 8))
    assert not beta > tau

    roy_threshold = (
        2 + beta - tau
        + (tau - 1) * (2 - tau) / (beta + 1 - tau)
    )
    assert roy_threshold == Fraction(85, 46)
    assert nu < roy_threshold

    ghidelli_t = t1 / t0
    ghidelli_threshold = 1 + ghidelli_t + beta - tau
    assert ghidelli_t == Fraction(1, 2)
    assert ghidelli_threshold == Fraction(19, 15)
    assert nu < ghidelli_threshold

    text = DOC.read_text(encoding="utf-8")
    for anchor in (
        "(t0,t1,s0,s1,u)=(6/5,3/5,32/25,33/50,27/20)",
        "beta=5/6, tau=16/15, nu_Roy-grid=9/8",
        "= 85/46",
        "1 + 1/2 + 5/6 - 16/15 = 19/15",
        "Relative growing-node adelic determinant theorem (new, unproved)",
        "No inspected unconditional primary theorem supplies either missing provider",
    ):
        assert anchor in text, anchor

    obsolete = "(t0,t1,s0,s1,u)=(1.2,0.5,1.25,0.7,1.3)"
    assert obsolete not in text
    print({
        "current_tuple": tuple(map(str, (t0, t1, s0, s1, u))),
        "roy_rescaled": tuple(map(str, (beta, tau, nu))),
        "roy_threshold": str(roy_threshold),
        "ghidelli_threshold": str(ghidelli_threshold),
        "existing_supplier": False,
        "completion_claim": False,
        "SCHANUEL_PRIMARY_SUPPLIER_PARAMETER_AUDIT": "PASS",
    })


if __name__ == "__main__":
    main()

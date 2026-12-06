"""Smoke checks for Note 1670's elementary Dirichlet ledger."""

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
NOTE = ROOT / "notes" / "1670-dirichlet-forces-the-selected-place-bound-to-be-family-specific.md"


def main() -> None:
    text = NOTE.read_text(encoding="utf-8")
    required = [
        "(H+1)^{q+1}",
        "2L_q(\\xi)H^{-q}",
        "q\\log H-O_\\xi",
        "family-specific form",
        "actual primitive numerators",
        "Such a theorem is false at the desired",
    ]
    for token in required:
        assert token in text, token

    # The displayed coarse estimate follows from the exact gap bound.
    for q in range(1, 9):
        for height in range(1, 12):
            denominator = (height + 1) ** (q + 1) - 1
            assert height / denominator <= 2 * height ** (-q)

    # Once q > 2C, a sufficiently large B makes qB dominate
    # C(B + q^2 log(q+2)); this integer surrogate checks the ledger.
    for constant in range(1, 8):
        q = 2 * constant + 1
        b_size = 10 * constant * q * q * (q + 2)
        assert q * b_size > constant * (b_size + q * q * (q + 2))

    print("Dirichlet selected-place quantifier ledger: PASS")


if __name__ == "__main__":
    main()

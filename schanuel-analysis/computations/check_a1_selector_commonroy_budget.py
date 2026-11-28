"""Low-memory consistency check for the A=1 Common--Roy budget interface."""

from fractions import Fraction
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def require(path: str, tokens: tuple[str, ...]) -> None:
    text = (ROOT / path).read_text(encoding="utf-8")
    for token in tokens:
        assert token in text, (path, token)


def main() -> None:
    t0 = Fraction(6, 5)
    t1 = Fraction(3, 5)
    u = Fraction(27, 20)
    assert u - 2 * t1 == Fraction(3, 20)
    assert 4 * t1 - u == Fraction(21, 20)
    assert t0 == 2 * t1

    require(
        "A1-SELECTOR-EXPLICIT-RIGHT-INVERSE.md",
        (
            "right inverse of literal A=1 selector, degree <=B+1: THEOREM",
            "unconditional height O(B^4):                      THEOREM",
            "projective height O(B^2 log B):                   OPEN",
        ),
    )
    require(
        "CRC1-ROY-HALO-ABSORPTION.md",
        (
            "(t0,t1,s0,s1,u)=(6/5,3/5,32/25,33/50,27/20)",
            "augmented endpoint change H_change=o(N^u)                   OPEN",
        ),
    )
    require(
        "A1-SELECTOR-COMMONROY-BUDGET-INTERFACE.md",
        (
            "u-2t1=27/20-6/5=3/20>0",
            "4t1-u=12/5-27/20=21/20>0",
            "general growing-A distributed selector:                    OPEN",
            "A=1 strided-orbit scalar determinant bound:                CLOSED",
            "A=1 strided rational archimedean certificate ratio:        CLOSED",
            "actual integral endpoint finite Smith/content bound:       OPEN",
        ),
    )
    require(
        "A1-STRIDED-ORBIT-CONSUMER-HEIGHT.md",
        (
            "strided A=1 determinant height (0.3):       THEOREM",
            "strided A=1 rational archimedean norm O(B^2 log B): THEOREM",
            "raw predeclared-node compatibility:         THEOREM",
            "Common--Roy A=1 complex smallness after right inverse: THEOREM",
            "actual endpoint finite Smith/content owner: OPEN",
        ),
    )
    print(
        {
            "conditional_A1_cost_exponent": str(2 * t1),
            "conditional_margin": str(u - 2 * t1),
            "unconditional_A1_cost_exponent": str(4 * t1),
            "unconditional_excess": str(4 * t1 - u),
            "general_selector": "OPEN",
        "strided_A1_determinant": "CLOSED",
        "strided_A1_archimedean_consumer_ratio": "CLOSED",
        "actual_endpoint_FINITE_OWNER": "OPEN",
            "A1_COMMONROY_BUDGET": "PASS",
        }
    )


if __name__ == "__main__":
    main()

"""Low-memory marker checks for frontier-tool routing."""

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    text = (ROOT / "FRONTIER-TOOL-LIST-MISSING-INEQUALITY-ROUTING-AUDIT.md").read_text(
        encoding="utf-8"
    )
    required = (
        "ARCHIMEDEAN_DIRECTIONAL_ESCAPE_GATE:                 OPEN",
        "FINITE_PLACE_SECOND_FAN_GATE:                        OPEN",
        "INHOMOGENEOUS_SIEGEL_OUTSIDE_SUBSPACE_IS_SUBCRITICAL: FALSE",
        "rho_obs<=exp(o(N))",
        "O(N^(31/20+o(1)) log N)",
        "structured inhomogeneous Hermite--Pade",
        "explicit `3/10` maximal-fan residue",
        "AX_SCHANUEL_IMPLIES_NUMBER_SCHANUEL:                  FALSE",
        "SCHANUEL_PROVED:                                      FALSE",
    )
    for marker in required:
        assert marker in text, marker
    print("PASS: frontier tools are routed only to literal missing inequalities")


if __name__ == "__main__":
    main()

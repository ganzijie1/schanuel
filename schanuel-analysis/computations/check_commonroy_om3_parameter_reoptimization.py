"""Exact low-memory audit of the Common--Roy/OM3 parameter no-go."""

from fractions import Fraction as F
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / "COMMONROY-OM3-PARAMETER-REOPTIMIZATION-NOGO.md"

# Affine forms use coordinates (constant,t0,t1,s0,s1,u).
Form = tuple[F, F, F, F, F, F]


def add(*forms: Form) -> Form:
    return tuple(sum(entries, F(0)) for entries in zip(*forms))  # type: ignore[return-value]


def scale(c: F, form: Form) -> Form:
    return tuple(c * entry for entry in form)  # type: ignore[return-value]


def roy_slacks(t0: F, t1: F, s0: F, s1: F, u: F) -> dict[str, F]:
    h = max(F(1), t0, 2 * t1)
    return {
        "h_to_s0": s0 - h,
        "h_to_2s1": 2 * s1 - h,
        "s0_to_u": u - s0,
        "s1_plus_t1_to_u": u - s1 - t1,
        "entropy": 1 + t0 + t1 - 2 * u,
    }


def check_roy(t0: F, t1: F, s0: F, s1: F, u: F) -> None:
    assert all(value > 0 for value in (t0, t1, s0, s1, u))
    assert all(value > 0 for value in roy_slacks(t0, t1, s0, s1, u).values())

    # Complete expansion of max(1,t0,2t1)<min(s0,2s1).
    assert 1 < s0 and t0 < s0 and 2 * t1 < s0
    assert 1 < 2 * s1 and t0 < 2 * s1 and t1 < s1
    assert s0 < u and s1 + t1 < u
    assert 2 * u < 1 + t0 + t1

    # Implied row capacity and raw cost inequalities.
    assert t0 + t1 < s0 + s1
    assert max(F(1), t0, 2 * t1, s0, s1 + t1) < u


def family(epsilon: F) -> tuple[F, F, F, F, F, F]:
    assert 0 < epsilon < F(8, 29)
    return (
        F(1),
        epsilon,
        1 + epsilon / 4,
        F(1, 2) + epsilon / 8,
        1 + 3 * epsilon / 8,
        1 + epsilon / 8,
    )


def main() -> None:
    # Exact affine Farkas identity:
    # (s0-1)+2(u-s0)+(1+t0+t1-2u)+(s0-t0-t1)=0.
    r: Form = (F(-1), F(0), F(0), F(1), F(0), F(0))
    halo: Form = (F(0), F(0), F(0), F(-1), F(0), F(1))
    entropy: Form = (F(1), F(1), F(1), F(0), F(0), F(-2))
    origin: Form = (F(0), F(-1), F(-1), F(1), F(0), F(0))
    assert add(r, scale(F(2), halo), entropy, origin) == (F(0),) * 6

    old = (F(6, 5), F(3, 5), F(32, 25), F(33, 50), F(27, 20))
    check_roy(*old)
    assert old[0] + old[1] - old[2] == F(13, 25)
    assert 2 * old[1] < old[4]
    assert not old[0] + old[1] < old[2]

    # Exact rational points on the near-boundary family.
    for epsilon in (F(1, 100), F(1, 20), F(1, 10), F(1, 4)):
        t0, t1, s0, s1, u, e_aux = family(epsilon)
        check_roy(t0, t1, s0, s1, u)
        assert e_aux < u
        assert 4 * t1 < u
        assert t0 + t1 - s0 == 3 * epsilon / 4 > 0
        assert s0 + s1 - t0 - t1 == F(1, 2) - 5 * epsilon / 8 > 0
        assert roy_slacks(t0, t1, s0, s1, u) == {
            "h_to_s0": epsilon / 4,
            "h_to_2s1": epsilon / 4,
            "s0_to_u": epsilon / 8,
            "s1_plus_t1_to_u": F(1, 2) - 3 * epsilon / 4,
            "entropy": epsilon / 4,
        }

        # Relaxed identity r+2h+w+d_delta=delta.
        delta = t0 + t1 - s0 + epsilon / 16
        d_delta = s0 + delta - t0 - t1
        assert d_delta > 0
        assert (s0 - 1) + 2 * (u - s0) + (1 + t0 + t1 - 2 * u) + d_delta == delta

    concrete = family(F(1, 10))
    assert concrete == (F(1), F(1, 10), F(41, 40), F(41, 80), F(83, 80), F(81, 80))
    assert concrete[0] + concrete[1] - concrete[2] == F(3, 40)
    assert concrete[2] + concrete[3] - concrete[0] - concrete[1] == F(7, 16)

    text = DOC.read_text(encoding="utf-8")
    for anchor in (
        "r+2h+w+d=0",
        "inf_(Roy-admissible tuples) (t0+t1-s0)=0",
        "PROVED_ORIGIN_HERMITE_OM3_AT_PRODUCTION    = INFEASIBLE FOR EVERY ROY TUPLE",
        "FULL_TRANSLATED_OR_QUOTIENT_FRAME          = OPEN",
        "SCHANUEL                                   = NOT CLAIMED",
    ):
        assert anchor in text, anchor

    print(
        {
            "farkas_coefficients": (1, 2, 1, 1),
            "old_origin_defect": "13/25",
            "concrete_origin_defect": "3/40",
            "roy_origin_om3_feasible": False,
            "peak_dynamic_storage": "O(1)",
            "completion_claim": False,
            "COMMONROY_OM3_PARAMETER_REOPTIMIZATION": "PASS",
        }
    )


if __name__ == "__main__":
    main()

"""Exact audit of periodic D-flow over the full Roy parameter region."""

from fractions import Fraction as F
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
VARS = ("one", "t0", "t1", "s0", "s1", "u")


def vec(*xs):
    assert len(xs) == len(VARS)
    return tuple(F(x) for x in xs)


def add(*forms):
    return tuple(sum((form[i] for form in forms), F(0)) for i in range(len(VARS)))


ZERO = vec(0, 0, 0, 0, 0, 0)

# Linear forms are ordered as (constant, t0, t1, s0, s1, u).
R = vec(-1, 0, 0, 1, 0, 0)       # s0-1
H = vec(0, 0, 0, -1, 0, 1)       # u-s0
W = vec(1, 1, 1, 0, 0, -2)       # 1+t0+t1-2u
A = vec(0, 0, -1, 0, -1, 1)      # u-s1-t1
Q = vec(0, -1, 0, 0, 1, 0)       # s1-t0
C = vec(0, -1, -1, 0, 0, 1)      # u-t0-t1


def roy_slacks(t):
    t0, t1, s0, s1, u = t
    return {
        "s0-1": s0 - 1,
        "s0-t0": s0 - t0,
        "s0-2t1": s0 - 2 * t1,
        "2s1-1": 2 * s1 - 1,
        "2s1-t0": 2 * s1 - t0,
        "s1-t1": s1 - t1,
        "u-s0": u - s0,
        "u-s1-t1": u - s1 - t1,
        "1+t0+t1-2u": 1 + t0 + t1 - 2 * u,
    }


def check_witness(t):
    assert all(x > 0 for x in t)
    slacks = roy_slacks(t)
    assert all(x > 0 for x in slacks.values()), slacks
    t0, t1, s0, s1, u = t

    # Waldschmidt, grid, height, selector and nonzero/capacity conditions.
    assert max(F(1), t0, s1 + t1) < u
    assert 2 * u < 1 + t0 + t1
    assert max(s0, s1 + t1, t0) < u
    assert max(F(1), t0, 2 * t1) < u
    assert max(t0, t1) < s0
    assert max(t0, t1) < u
    assert t0 + t1 > 2 * u - 1
    return slacks


def main():
    old = (F(6, 5), F(3, 5), F(32, 25), F(33, 50), F(27, 20))
    near_boundary = (F(1), F(1, 10), F(41, 40), F(41, 80), F(83, 80))
    old_slacks = check_witness(old)
    check_witness(near_boundary)

    # Exact Farkas certificates for the two analytic chambers.
    assert add(R, H, W, A, Q) == ZERO
    assert add(R, H, W, C) == ZERO

    # Roy alone forces the continuation exponent above the smallness exponent:
    # t0+t1-u = R+H+W.
    cell_minus_u = vec(0, 1, 1, 0, 0, -1)
    assert add(R, H, W) == cell_minus_u

    # Standard ledger implications expressed as positive Roy slacks.
    u_minus_one = vec(-1, 0, 0, 0, 0, 1)
    u_minus_t0 = vec(0, -1, 0, 0, 0, 1)
    u_minus_2t1 = vec(0, 0, -2, 0, 0, 1)
    s0_minus_t0 = vec(0, -1, 0, 1, 0, 0)
    s0_minus_2t1 = vec(0, 0, -2, 1, 0, 0)
    assert add(R, H) == u_minus_one
    assert add(H, s0_minus_t0) == u_minus_t0
    assert add(H, s0_minus_2t1) == u_minus_2t1

    # The old point lies in neither acceptance chamber.
    t0, t1, _s0, s1, u = old
    assert t0 > s1
    assert t0 + t1 > u
    assert old_slacks["1+t0+t1-2u"] == F(1, 10)

    doc = (ROOT / "T4-PERIODIC-DFLOW-FULL-PARAMETER-REOPTIMIZATION-NOGO.md").read_text(
        encoding="utf-8"
    )
    required = [
        "r+h+w+a+q=0",
        "r+h+w+c=0",
        "t0<=s1",
        "t0+t1<u",
        "N^(t0+t1+o(1)) log N",
        "epsilon_N=t0(N)+t1(N)-u(N)=r_N+h_N+w_N>0",
        "WALDSCHMIDT_GRID_HEIGHT_CONDITIONS:            INCLUDED",
        "N_DEPENDENT_BOUNDARY_ESCAPE:                   NOT ROY / NOT LITTLE-O",
        "NEW_PARAMETER_ROOM_FROM_REOPTIMIZATION:        NONE",
        "SCHANUEL_PROVED:                               FALSE",
    ]
    missing = [anchor for anchor in required if anchor not in doc]
    assert not missing, missing

    source = (ROOT / "T4-COMPLEX-TIME-DFLOW-EULER-PACKET-NOGO-AUDIT.md").read_text(
        encoding="utf-8"
    )
    assert "PERIODIC_SAMPLE_RADIUS:                          Theta(A)" in source
    assert "CONFLUENT_EXPONENTIAL_POLYNOMIAL_ORDER:           (A+1)(B+1)" in source

    print({
        "base_roy_region": "NONEMPTY",
        "periodic_direct_disk_chamber": "EMPTY",
        "periodic_continuation_chamber": "EMPTY",
        "direct_farkas": "R+H+W+A+Q=0",
        "continuation_farkas": "R+H+W+C=0",
        "full_parameter_reoptimization": "PASS",
    })


if __name__ == "__main__":
    main()

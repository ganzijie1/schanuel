# T2 ActualOrbitProjectedCarry: canonical frame comparison audit

Date: 2026-11-27

## 1. Outcome

This audit isolates the cap-generated one-parameter orbit, which was not
covered by the ambient graph-chart counterexamples.  It compares the exact
boundary four-frames for

```text
B=141,205,269,333  (B=64n+13, n=2,3,4,5).
```

Two natural orbit-specific repairs fail exactly on this window:

1. The first graph difference `H_(n+1)-H_n` is not low rank.  It has the
   maximum possible rank four for all three adjacent pairs.
2. The canonical top-frame comparison is not a scalar times a matrix in
   `GL_4(Z_2)`.  Its Smith slopes have large nonzero spread.

This does not refute a nonlinear recurrence for the selected readouts.
Indeed, truncating each actual boundary graph modulo 128 and applying its
exact final 32-layer block gives the required two GraphCarry readouts on all
four blocks.  No all-parameter propagation theorem is obtained.

## 2. Exact actual boundary

Let `S_B` be the canonical `10 x 4` frame obtained from the exact top cap and
propagated to the color immediately before the last 32 regular layers.  Write

```text
S_B = [T_B; L_B],             H_B = 16 L_B T_B^(-1).
```

All calculations use rational arithmetic.  The top Smith slopes are

```text
B=141: (-114,-44, 1,1)
B=205: (-220,-88,-1,1)
B=269: (-326,-129,-1,1)
B=333: (-437,-176,-2,1).
```

Thus the canonical top chart already contains two strongly separated
2-adic directions.  Treating its normalization as a bounded unit operation
loses precisely the phenomenon that an actual-orbit proof must control.

## 3. B to B+64 frame comparison

For adjacent canonical frames define

```text
N_B = T_(B+64) T_B^(-1).
```

This is the exact top-coordinate change between the two canonical input
frames.  Its rational Smith slopes are

```text
141 -> 205: (-216,-83, 39,108), spread 324
205 -> 269: (-320,-124,83,214), spread 534
269 -> 333: (-431,-171,123,320), spread 751.
```

A scalar shifts all four slopes equally and cannot change these spreads.
Consequently none of these comparisons is a scalar times a 2-adic unit
matrix.  This is an exact counterexample to the simplest uniform
top-block-unit normalization, not a proof that every more elaborate
renormalization has unbounded cost.

## 4. No low-rank first difference

Exact rational rank calculation gives

```text
rank(H_205-H_141)=4,
rank(H_269-H_205)=4,
rank(H_333-H_269)=4.
```

One pair already refutes a universal rank-at-most-three first-difference
law.  All adjacent residues also differ modulo 128, so the actual graph
state is not period one at that precision.

These facts rule out an affine repair based on one low-rank graph increment.
They do not rule out a higher-order rational recurrence, a moving flag, or a
nonlinear selected quotient.

## 5. Selected cancellation survives finitely

For every displayed `B`, reduce the exact `H_B` modulo 128, apply the exact
last 32 regular layers, normalize, and read the coefficient of 16 modulo 32
on `x_s=(2,14,1,0)^T` and `x_t=(0,0,0,1)^T`.  The result is

```text
(0,0,0,0,0,0 ; 0,0,0,0,1,0).
```

Hence the large top-frame Smith spread does not by itself destroy the two
selected bits.  Any successful theorem must prove this extra cancellation
on the actual orbit; it cannot infer it from unit top normalization or a
rank-deficient first difference.

## 6. Revised frontier

The remaining statement is deliberately narrow:

```text
ActualOrbitProjectedCarry:
  construct a nonlinear or moving-flag B -> B+64 state on the actual cap
  orbit, prove its precision loss uniformly, and derive the two selected
  GraphCarry residues modulo 32.
```

The ambient no-go and this orbit audit together exclude fixed two-projection
closure, graph-mod-128 ambient closure, scalar-unit top normalization, and a
rank-at-most-three first graph difference.  They do not exclude a genuinely
orbit-specific projected cocycle.

## 7. Exact status

```text
ACTUAL_ORBIT_FIRST_DIFFERENCE_RANK_LE_3: REFUTED
ACTUAL_ORBIT_SCALAR_UNIT_TOP_NORMALIZATION: REFUTED
ACTUAL_ORBIT_H_MOD128_PERIOD_ONE: REFUTED
ACTUAL_ORBIT_SELECTED_READOUT_GOOD_ON_FOUR_BLOCKS: PROVED
ACTUAL_ORBIT_PROJECTEDCARRY128: NOT_PROVED
ACTUAL_ORBIT_PROJECTEDCARRY128: NOT_REFUTED
GRAPHCARRY64: NOT_PROVED
TWOLIFT64: NOT_PROVED
SCHANUEL_PROVED: FALSE
```

Run

```text
python computations/check_t2_actual_orbit_projected_carry.py
```

The checker reconstructs all four exact boundary frames, verifies the top
and comparison Smith slopes, proves the three full-rank differences, checks
non-periodicity modulo 128, and verifies the selected readout after each
exact final block.

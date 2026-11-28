# T2 actual-orbit moving Smith-flag and Schur audit

Date: 2026-11-27

## 1. Outcome

This audit tests a moving-flag repair of `ActualOrbitProjectedCarry` on the
exact cap-generated blocks

```text
B=141,205,269,333,397,       B=64n+13, n=2,...,6.
```

It obtains one finite positive signal and one exact narrow no-go.  On the
four blocks with `n=3,4,5,6`, the projectively normalized Plucker vector of
the Schur inverse-direction plane is constant modulo 16.  Its four lifts
modulo 32 are different.  Two actual inputs with the same modulo-16 flag
have different next modulo-32 flags, so the naked transition

```text
inverse-plane flag mod 16  ->  next inverse-plane flag mod 32
```

is not deterministic.  This refutes that natural low-precision state.  It
does not refute a modulo-32 state, a lift bit, an `n`-dependent cocycle, or a
higher nonlinear state.

The selected boundary vectors `H_B[x_s,x_t]` are constant modulo 32 on the
same four blocks, and the final selected readout is good on all displayed
blocks.  These are finite exact observations, not an all-parameter theorem.

## 2. Initial Smith compounds

Let `T_B` be the top `4 x 4` block of the canonical boundary frame.  For
each `k=1,2,3,4`, form all `k x k` minors, divide by the smallest power of
two occurring in that compound, and retain their unit initial forms.

For `B=205,269,333,397`, the supports have sizes

```text
(4,5,4,1).
```

The degree-one support is the bottom-left `2 x 2` rectangle.  The
degree-two support uses row set `{2,3}` and five column pairs, while the
degree-three support uses row sets `{0,2,3},{1,2,3}` and column sets
`{0,1,2},{0,1,3}`.  Thus the combinatorial Smith-flag type stabilizes on
this window, although the unit initial forms rotate modulo 8.

This support stability is not asserted for every `n`.  At `B=141` the
degree-three support has size five rather than four.

## 3. Schur inverse-direction plane

Let `P_B` be the exact final 32-layer product and write its top action on
the boundary graph as

```text
A_B(H_B)=16(P_B)_(top,left)+(P_B)_(top,right) H_B.
```

For

```text
X=[x_s,x_t],
x_s=(2,14,1,0)^T, x_t=(0,0,0,1)^T,
```

the next graph evaluation needs the two-plane

```text
W_B=A_B(H_B)^(-1) X.
```

Normalize its six Plucker coordinates by their common 2-adic valuation and
then by the first odd coordinate.  On `B=205,269,333,397`, all four vectors
are

```text
p(W_B)=(8,10,10,10,14,1) mod 16.                  (3.1)
```

Their exact modulo-32 lifts are, in order,

```text
(8,10,10,26,30,1),
(8,26,10,10,30,1),
(8,10,10,10,30,1),
(8,26,10,26,30,1).                                (3.2)
```

In particular, the inputs at `B=205` and `B=269` have the same state (3.1),
whereas their next states in (3.2), at `B=269` and `B=333`, differ.  Hence
there is no function of the naked state (3.1) which produces the next
modulo-32 flag on the actual orbit.

Moreover,

```text
rank [X,A_B(H_B)^(-1)X]=4
```

on every one of these four blocks.  Even after finding the stable
modulo-16 two-plane, one inverse-direction closure still restores the full
four-dimensional top space.  The stable flag is therefore not by itself a
dimension reduction.

## 4. Selected boundary state and final readout

Exact rational reduction gives, for `B=205,269,333,397`,

```text
H_B X mod 32
 = (0,0,0,0,0,0,0,0,0,16,0,0),                  (4.1)
```

using row-major order on the `6 x 2` matrix.  The corresponding modulo-128
states are not constant.  Applying the exact final block to the modulo-128
boundary graph nevertheless gives the good coefficient-of-16 readout

```text
(0,0,0,0,0,0 ; 0,0,0,0,1,0)
```

on all five displayed blocks, including `B=141`.

Equation (4.1) is the strongest positive clue in this audit: the desired
two selected directions may lie on a much smaller actual-orbit congruence
class even though they are not an ambiently closed state.  To use it in a
proof one must derive (4.1) for all `n` and prove that the final block
preserves the required residue.  Finite fitting is not such a derivation.

## 5. Revised frontier

The remaining admissible target is

```text
MovingFlagCarry32:
  prove an all-n recurrence for the modulo-32 lift bits of W_B, or prove
  directly that the actual congruence (4.1) is invariant under B -> B+64;
  then derive the final GraphCarry readout modulo 32 with a uniform
  normalization bound.
```

The state must include at least the missing modulo-32 lift data or an
equivalent parameter counter.  The stabilized modulo-16 Plucker flag alone
cannot supply it.

## 6. Exact status

```text
ACTUAL_SMITH_FLAG_SUPPORT_STABLE_ON_WINDOW: PROVED_FOR_LISTED_BLOCKS_ONLY
ACTUAL_INVERSE_PLANE_MOD16_FIXED_ON_WINDOW: PROVED_FOR_LISTED_BLOCKS_ONLY
MOD16_FLAG_TO_NEXT_MOD32_DETERMINISTIC: REFUTED
ACTUAL_INVERSE_DIRECTION_CLOSURE_RANK4_ON_WINDOW: PROVED_FOR_LISTED_BLOCKS_ONLY
ACTUAL_SELECTED_HX_MOD32_FIXED_ON_WINDOW: PROVED_FOR_LISTED_BLOCKS_ONLY
ACTUAL_FINAL_SELECTED_READOUT_GOOD_ON_WINDOW: PROVED_FOR_LISTED_BLOCKS_ONLY
ACTUAL_ORBIT_MOVING_FLAG_MOD32_RECURRENCE: NOT_PROVED
GRAPHCARRY64: NOT_PROVED
TWOLIFT64: NOT_PROVED
SCHANUEL_PROVED: FALSE
```

Run

```text
python computations/check_t2_actual_orbit_moving_flag.py
```

The checker reconstructs all five exact boundary frames, computes the
initial compounds, the full graph Plucker packets, both selected boundary
vectors, the Schur inverse planes, and the exact final readouts.  It checks
the finite claims and the transition counterexample above.  It deliberately
does not emit an all-parameter claim.

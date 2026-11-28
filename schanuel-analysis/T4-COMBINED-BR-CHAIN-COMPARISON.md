# Combined B/R typed comparison and controlled-isogeny boundary

Date: 2026-11-26

## Verdict

The B and R literal repairs now admit one typed adjacent-window comparison
contract with common denominator `6`.  The earlier R naturality defect is
removed, for the reduced chain-level window transition, by adjoining the
minimal one top target halo cell in every window.
Both cleared comparisons form exact integral square-zero mapping cones.

They still do **not** permit integral common-bulk cancellation.  Clearing the
denominator changes the target comparison from `J0` to `6 J0`; all its pivots
are `6`, none is a unit, and evaluation is transported as

```text
epsilon_actual (6 J0)=6 epsilon_literal.
```

Thus the result is a controlled-isogeny mapping cone, not a based
`Cone(id)`.  No surviving integral `T0,T1` bases, and hence no legitimate
post-common-bulk `P,C,R`, are emitted.  In particular the split prototype's
`C=0` is not substituted.

## R top halo

For window `q`, adjoin one actual target cell

```text
beta_q=(q+2,0,0),       d(beta_q,-)=0,
epsilon(beta_q)=3^(q+2).
```

The literal R target map is the identity on common actual rows, sends the
top literal tail row to `beta_q`, and kills the other tail rows.  In the
window transition the nonconstant old tail coordinates are structural zero
equations with zero evaluation, and are sent to zero rather than included
naively by label.  The checker verifies that this reduced target transition
is itself a chain map.  Under `q -> q+1`, `beta_q` becomes the ordinary
actual row with the same label, so the comparison square commutes strictly.
The source comparison was already shift-equivariant.  One cell is minimal
because the only structural-zero row which cannot be killed while preserving
evaluation is the top constant row.

This does not claim naturality for naive inclusion of every zero tail
coordinate.  That stronger based statement would retain extra zero target
coordinates but would not change the differential or evaluation.

## Unified integral comparison

For either face let

```text
d_L:L1->L0,       d_A:A1->A0,
d_A J1=J0 d_L.
```

Using the shift-equivariant local integer interpolation table, the exact
minimal denominators are

```text
B: denom(J1)=3,       R: denom(J1)=3.
```

The earlier B RREF section had denominator `6`, but its extra factor two was
an artifact of setting all free parameters to zero.  It was not a
column-lattice obstruction.  The requested common factor six still gives
integral comparison maps
`(6J1,6J0)`.  Equivalently the three-term controlled mapping cone has

```text
D2=[-6J1 ; d_L],       D1=[d_A, 6J0],
D1 D2=0.
```

The checker constructs these matrices for `q=1,2`, verifies square-zero,
strict window naturality, evaluation transport, and exact row/column
one-norms.

## Minimal exponents

Every actual role boundary is divisible by `3`, while the required literal
image contains a primitive column.  Hence both faces require a multiple of
three.

For both faces, the local interpolation table is integral, so exponent `3`
is both necessary and sufficient.  Therefore

```text
e_R=3,       e_B=3,       e_combined=3.
```

Thus clearing by six is a valid uniform construction, as requested, but is
not minimal.  This correction is important: there is no mod-2 obstruction in
the B coefficient lattice.  The obstruction is exactly the mod-3 primitive
evaluation/content mismatch.

## Why cancellation stops

Over `Q`, both `J0` maps are surjective after the R halo is added.  Over
`Z`, however, the cleared maps are `6J0`.  Their Smith pivots on the target
image are all six, so there is no unimodular pivot with which to execute a
based common-bulk cancellation.  Dividing those pivots would silently replace
the primitive target and evaluation lattices by their localization at six.

Consequently the requested next objects have the following exact status:

```text
controlled-isogeny mapping cone                         EMITTED;
integral common-bulk cancellation                       OBSTRUCTED;
surviving integral T0/T1 based labels                   NOT EMITTED;
post-common-bulk P,C,R                                  NOT EMITTED;
L_P C K_R                                               NOT TYPED;
split C=0 substitution                                  NOT USED.
```

The obstruction is finite and rank-independent, but it must be paid in the
same endpoint consumer before a metrized `P,C,R` calculation is meaningful.

## Checker

Run

```text
python computations/t4_combined_br_chain_comparison.py
```

It emits `T4_COMBINED_BR_CHAIN_COMPARISON=PASS` only after checking both
faces, the R halo, the common-denominator mapping cones, minimal exponents,
norms, and the absence of integral unit pivots.

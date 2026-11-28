# RH full-corpus semantic census, batch 13: comparison-operator height

Date: 2026-11-26

## Scope

This batch reads the two top-level `New/OneLift` modules:

```text
LiftVolumeHeight.lean   781
TestedForms.lean        622
```

The batch contains 1,403 physical UTF-8/LF lines.  Cumulative coverage is
`77/803` modules and `45,650/477,124` lines.  Therefore
`full_census=false`; Gate I and Schanuel remain open.

## 1. The correct metric object is a positive comparison operator

`LiftVolumeHeight.lean` packages the required fields in
`IsComparisonOperator`.  For each twist the operator must provide:

```text
a nonzero Hecke-value ratio;
one twist-independent positive operator on the source good forms;
an exact inner-product comparison identity;
orthogonality to the false lifts;
integrality away from the twist conductor;
an archimedean norm bound for the untwisted operator.
```

The constructed operator is

```text
comparisonOp(theta) = chosenGroupOrder * hookNumberMinus^2
                      * glue(theta) * glue(theta)^*.
```

Thus positivity is built into the same object that carries the gluing map.
The exact adjoint identity turns its matrix coefficient on lifted forms into
a nonzero scalar times the Gram form of the twist-independent `periodLift`.

## 2. Tight integral frames control integrality and norm once

`exists_frame_weightRep_eq_intCast` and
`exists_tight_frame_formTuples` construct a tight frame in the actual Weyl
metric.  Every moved frame vector becomes integral, every conjugate norm is
bounded, and `comparisonOp_eq_sum` writes the comparison operator as a finite
sum of rank-one operators from the glued frame vectors.

This simultaneously proves conductor-away integrality and an untwisted
archimedean norm bound.  The argument charges the frame cardinality and hook
number in one operator estimate; it does not multiply a condition number for
every coordinate or assert that each individual mode is an isometry.

## 3. False-lift orthogonality is essential

`TestedForms.lean` gives explicit point forms and computes their descent.  It
defines false lifts using the image of a central idempotent, the kernel of a
Hecke polynomial and the selected complement.

The Hecke polynomial is normal for every conjugate pairing, while the central
idempotent is self-adjoint.  Consequently a form orthogonal to all false
lifts splits into the selected space plus an orthogonal kernel/range part.
Only under these hypotheses does `normSqAt_starProjection_le` prove that
projection to the selected space does not increase any conjugate squared
norm.  There is no theorem here that arbitrary orthogonal projection or
arbitrary owner change is harmless.

## 4. Determinant compression yields the height bound

The identity `normDet_sq_mul_det_compression` relates the determinant of the
compressed comparison operator to the determinant of `u^* T u`.  Finite-place
integrality, an explicit denominator bound for the projection, conjugate norm
bounds and the Hecke-value ratio are then combined in
`heightLe_liftDeterminant_ratio`.

This is a product-formula height argument on one declared compressed
operator.  It consumes regular-family hypotheses and the denominator budget;
it is not implied by injectivity or Smith primitivity alone.

## 5. Transfer to Common--Roy

The finite changed-owner square suggests a `RoyComparisonOperator` rather
than a fixed-owner mode frame:

```text
declare the selected quotient of the Z^24 common owner;
construct one integral tight frame in its natural positive metric;
define U = c * glue * glue^* on that same owner;
identify one twist-independent positive source operator;
define and remove the actual false-relation subspace;
prove conductor-away integrality and one archimedean operator bound;
bound the projection denominator including both 2-primary ledgers;
apply determinant compression on the same selected endpoint.
```

The existing square supplies `glue`-shaped algebraic maps but not this
positive metric operator, tight frame, false-relation orthogonality or
projection denominator.  Hence the result narrows the Common--Roy metric
target without closing it.

## 6. Supplier boundary

```text
RH POSITIVE SAME-OBJECT COMPARISON OPERATOR                CLOSED
RH TIGHT INTEGRAL RANK-ONE FRAME                           CLOSED
RH FALSE-LIFT PROJECTION NORM NONINCREASE                  CLOSED
RH COMPRESSED DETERMINANT HEIGHT BOUND                     CLOSED
COMMONROY RoyComparisonOperator                           OPEN
COMMONROY UNIFORM OWNER/METRIC/DENOMINATOR                 OPEN
G1 / CRC-1 / GATE I / SCHANUEL                             OPEN
```

## Reproduction

```text
python computations/rh_full_corpus_comparison_operator_height_census_batch13.py
```

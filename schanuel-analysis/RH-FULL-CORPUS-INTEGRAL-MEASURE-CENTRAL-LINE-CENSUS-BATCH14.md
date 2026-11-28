# RH full-corpus semantic census, batch 14: integral measures and central lines

Date: 2026-11-26

## Scope

This batch reads three modules in `src/New/OneLift/HeckeValues`:

```text
AlgebraicPartIntegrality.lean   391
AlgebraicPartSize.lean          525
CentralAction.lean              348
```

The batch contains 1,264 physical UTF-8/LF lines.  Cumulative coverage is
`80/803` modules and `46,914/477,124` lines.  Thus `full_census=false`; this
batch proves neither Gate I nor Schanuel.

## 1. One integral group-ring element interpolates all twists

`AlgebraicPartIntegrality.lean` defines `TameChar.IsIntegralMeasure`.  For a
fixed modulus, a function of the tame character is represented by one finite
sum

```text
F(theta) = sum_a c_a * theta(u_a),
```

whose coefficients are integral at every prime away from the conductor.
The definition is stable under squared norm.  The character lift is expanded
as a finite kernel sum, one denominator bound makes the whole lift integral,
and `isIntegralMeasure_integralAlgebraicPart` proves that the normalized
algebraic part is represented by such a single group-ring element.

This is genuinely label-sensitive finite arithmetic: different characters
evaluate the same integral finite object differently.  It is stronger than
a family of unrelated integral values, but it only applies after a concrete
character action and modulus have been supplied.

## 2. Archimedean size is attached to the same algebraic part

`AlgebraicPartSize.lean` bounds every conjugate of the point kernel and the
trivial character lift.  For flat critical pairs,
`norm_map_integralAlgebraicPart_le` controls all conjugates of the same
integral algebraic part constructed above.  Rallis/Hecke identities express
its norm in terms of explicit local factors, and
`heightLe_norm_trivialLift_sq` combines finite integrality with these
archimedean bounds into a height estimate.

The result consumes critical-pair and flat/main-pair hypotheses.  It is not a
general height theorem for an arbitrary character-labelled finite set.

## 3. Central symmetry pays a rank-one denominator once

`CentralAction.lean` constructs the finite adelic `U(1)` central action on
the lifted forms.  The normalized central operator is unitary for the
declared pairing, commutes with off-level Hecke polynomials and fixes the
trivial lift.  Averaging central translates preserves integrality and lands
in the false-lift complement.

Given `Selmer.DenominatorLe` for the line of the lift,
`norm_inner_starProjection_le` bounds the product of two projected test-form
coordinates.  The denominator cost is paid on the rank-one line, with a
declared class-number factor, rather than raised to the dimension of the
ambient form space.

## 4. Transfer to the finite Common--Roy period map

The 32,768-dimensional `PeriodFinite` permutation space now supplies a
finite carrier on which a label-sensitive action could be built.  The
corresponding contract `RoyIntegralMeasureLine` is:

```text
define a finite character action on the product endpoints;
represent every allowed twist by evaluation of one integral group-ring element;
identify a nonzero invariant line in the positive comparison operator;
prove central invariance and false-relation orthogonality of that line;
pay the two Smith ledgers in one rank-one projection denominator;
bound all conjugates of the same normalized scalar;
attach the archimedean logarithm labels through a compatible evaluation map.
```

The first line is not yet constructed, and the final label map is the old
OM-4 obstruction in sharper form.  In particular the existing finite
permutation map contains no canonical encoding of `log 2`, `log 3` or a
general exponential tuple.  The batch therefore supplies a new finite
framework, not a transcendence theorem.

## 5. Supplier boundary

```text
RH ONE GROUP-RING ELEMENT FOR ALL FIXED-MODULUS TWISTS    CLOSED
RH SAME ALGEBRAIC PART INTEGRAL AND ARCHIMEDEAN-BOUNDED   CLOSED
RH NORMALIZED CENTRAL ACTION FIXES LIFT LINE              CLOSED
RH RANK-ONE PROJECTION DENOMINATOR BOUND                  CLOSED
COMMONROY RoyIntegralMeasureLine                          OPEN
COMMONROY LABEL-SENSITIVE FINITE ACTION / LOG EVALUATION  OPEN
G1 / CRC-1 / GATE I / SCHANUEL                             OPEN
```

## Reproduction

```text
python computations/rh_full_corpus_integral_measure_central_line_census_batch14.py
```

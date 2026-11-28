# Rubinstein RH v2 methodology and Schanuel transfer audit

Date: 2026-11-28

## 0. Source identity and status

The source is the 265-page working draft

```text
The Alpoge--Claude proof of the Riemann hypothesis explained for the
Riemann zeta function, version 2, 22 November 2026.
```

It was prepared by Claude Fable 5.2, Codex Astra 6.2 and Gemini Carbon at
the behest of Michael O. Rubinstein.  This is not the 940-page Masullo
manuscript.  The PDF calls itself a working guide to the Lean development.
It explicitly states that the main inequality `(M)` is not proved in the
paper, that none of `(H0)`--`(H12)` is proved outright there, and that some
published counterparts in its 195-item census have not been checked.

```text
RUBINSTEIN_V2_PAGE_COUNT:                            265
RUBINSTEIN_V2_IS_INDEPENDENT_COMPLETE_PROOF:         FALSE
MAIN_INEQUALITY_M_PROVED_IN_PAPER:                   FALSE
H0_TO_H12_ALL_PROVED_OUTRIGHT_IN_PAPER:              FALSE
VALID_USE_AS_LEAN_DEPENDENCY_AND_METHODOLOGY_GUIDE:  TRUE
SCHANUEL_PROVED:                                     FALSE
```

## 1. The proof architecture

The analytic reduction converts a zero off the critical line into a lower
bound for a smoothed prime-power sum.  It then seeks an upper bound from a
Chebyshev integer built by iterated theta lifts.  The central arithmetic
comparison has four coupled resources:

1. local divisibility of high derivatives at inert primes;
2. archimedean size of the iterated lifts;
3. rank supplied by a family of maps rather than one map;
4. denominator errors controlled by Galois cohomology.

The twelve one-scale hypotheses `(H0)`--`(H11)` assemble `(M)`.  The final
window-supply hypothesis `(H12)` supplies compatible data for every scale
in intervals `[Z,Z^(3/2)]` with arbitrarily large `Z` and constants uniform
in the scale.  This last quantifier is a structural theorem, not a routine
compactness step.

```text
ONE_SCALE_ASSEMBLY_GATE:                             H0_TO_H11
UNIFORM_WINDOW_SUPPLY_GATE:                          H12
SINGLE_GOOD_SCALE_SUFFICES:                          FALSE
```

## 2. Height-two logarithm as a divisibility coordinate

In the complete lemniscate model, the inverse of the height-two logarithm
is rescaled into a Hurwitz series.  For `q=p^2`, its `n`th derivative gains
essentially

```text
floor(n p/(p^2-1))
```

in `p`-adic valuation, with one explicitly classified exceptional residue
case.  The factorial is part of the theorem and cannot be discarded.  The
conceptual mechanism is:

```text
integral function in height-two coordinate
  + inverse logarithm is Hurwitz after scale r
  + v_p(r)=p/(p^2-1)
  => derivative divisibility with controlled rounding.
```

This is a useful new-tool pattern for Schanuel: search for a formal-group or
divided-power coordinate in which the selected exponential-polynomial
observation is integral, then transport derivatives through an inverse
logarithm while retaining the factorial lattice.  It is not yet a theorem
for the current Roy object.  The multiplicative formal group has height one,
and importing the height-two gain requires a genuine same-object geometric
realization, not a coordinate analogy.

```text
HEIGHT_TWO_HURWITZ_DIVISIBILITY_PATTERN:              PROVED_IN_LEMNISCATE_MODEL
CURRENT_ROY_OBJECT_HAS_HEIGHT_TWO_FORMAL_GROUP:       NOT_PROVED
FACTORIAL_LATTICE_MAY_BE_DROPPED:                     FALSE
```

## 3. Family mean-slope tool

A single low-rank map controls only a maximal slope.  The draft instead
uses many maps and bounds the overlap of their images by a second moment
coming from trace-formula statements.  A mean-slope inequality then converts
divisibility, height and a family rank bound into the required average
arithmetic inequality.  Crucially, integrality, norm and rank must belong to
the same maps with the same lattices and pairings.

For the Schanuel program this suggests the following invention target:

```text
ThetaSmallFamilySlope(T):
  input  = labelled theta-small maps phi_w into one relative orbit quotient;
  local  = phi_w integral on the same based lattices;
  metric = a common archimedean height bound for phi_w;
  rank   = a second-moment bound on overlaps of im(phi_w);
  output = mean slope plus surjectivity onto <9Z,ZW>.
```

This could replace the impossible demand that one selected theta packet be
simultaneously primitive in every direction.  At present neither the common
map identification nor the required second-moment estimate has been proved.

```text
FAMILY_MAPS_CAN_REPLACE_ONE_MAP_MAX_SLOPE:            TRUE_AS_A_PARADIGM
TRACE_SECOND_MOMENT_CONTROLS_IMAGE_OVERLAP:           QUOTED_INPUT_IN_RH_DRAFT
THETA_SMALL_FAMILY_SLOPE_FOR_RELATIVE_ORBIT:          OPEN
SAME_MAP_INTEGRAL_METRIC_RANK_IDENTIFICATION:         OPEN
```

## 4. Denominator cohomology and one-time ownership

The draft treats denominator loss at each theta lift through local twist
errors, then bounds their total using lengths of Galois cohomology groups.
This is methodologically compatible with the current determinant-owner
discipline: denominators are not ignored, but placed in a separate global
arithmetic object and charged once.  The paper itself quotes the decisive
Galois-cohomology bound and a comparison inequality; it does not provide a
complete independent proof of them.

For Schanuel, the corresponding target would be a Selmer-style defect group
for the Schur--Rees tail or the relative orbit attachment.  Such a group is
useful only if a based comparison identifies its local lengths with the
actual denominators and if its global length is subcritical.  Naming a
cohomology group without this comparison does not reduce the budget.

```text
DENOMINATOR_AS_GLOBAL_COHOMOLOGY_LENGTH:              VALID_TOOL_PATTERN
RH_DRAFT_PROVES_DECISIVE_COHOMOLOGY_BOUND_OUTRIGHT:  FALSE
SCHUR_REES_SELmer_DEFECT_COMPARISON:                  OPEN
```

## 5. Transfer verdict

The draft strengthens the Schanuel research program in three precise ways.

1. It promotes height-two formal logarithms and Hurwitz integrality as a
   candidate source of genuine finite-place derivative gain.
2. It replaces single-map primitivity by a family mean-slope plus overlap
   theorem, a plausible route to the two required classes `9Z` and `ZW`.
3. It identifies uniform supply on long scale windows as its own theorem,
   matching the unresolved infinite marked-edge tower rather than hiding it
   in asymptotic notation.

It does not currently close any of those gates.  In particular, the draft
cannot be cited as a self-contained proof of RH, and its quoted Lean inputs
must be traced to exact formal declarations before reuse.

```text
NEW_SCHANUEL_TOOL_TARGET_HEIGHT_TWO_COORDINATE:       SPECIFIED
NEW_SCHANUEL_TOOL_TARGET_FAMILY_MEAN_SLOPE:           SPECIFIED
NEW_SCHANUEL_TOOL_TARGET_WINDOW_SUPPLY:               SPECIFIED
DIRECT_SCHANUEL_GATE_CLOSED_BY_RUBINSTEIN_V2:         FALSE
SCHANUEL_PROVED:                                      FALSE
```

# Schanuel nonlinear terminal design gate

## 0. Why a new gate is necessary

The local supplier is no longer the immediate obstruction.  The path

    tangent(0) -> 1/3 on P1-{0,1,infinity}

provides the two logarithm labels, a primitive Heisenberg bracket and an
actual integral good-prime Frobenius Smith return.  The obstruction is now
quantitative: every tested depth-preserving linear terminal on the same
owner has normalized least singular value at most one.

Any next construction must therefore leave the proved same-owner linear
stacking class.  This document records the minimum admissibility conditions
before a proposed nonlinear quantity may be counted as progress toward a
Schanuel inequality.

## 1. Forbidden substitutions

The following do not constitute a new terminal mechanism.

1. Repeating the same logarithm rows or the same path at more embeddings.
2. Adding central or higher-depth words and then applying ordinary linear
   contraction to the original labels.
3. Counting determinant or volume growth while the least singular value
   remains one.
4. Whitening a Gram matrix without charging the inverse coordinate change.
5. Treating motivic cobracket nonvanishing as algebraic independence of its
   complex periods.
6. Treating rational crystallinity or associated-graded slopes as an
   integral return.

Items 1--4 are ruled out by exact support-normalized inequalities.  Item 5
would assume a period-injectivity statement at least as difficult as the
target.  Item 6 is repaired at good primes but remains a general logical
warning.

## 2. Required shape of a nonlinear certificate

A candidate certificate `Q` must satisfy all of the following.

### Same-object provenance

`Q` must be a polynomial, determinant, cup product, regulator, curvature or
other functorial expression in periods of one specified geometric owner.
Every auxiliary copy, embedding and dual must be included in that owner.

### Integral model

There must be a saturated integral lattice on which `Q` is defined, with
all divided powers, BCH factors, differents and branch cocycles explicit.

### Nonlinear lower bound

The lower bound must control the two original logarithm directions, not only
the central/determinant volume.  Linearizing `Q` at the actual period point
must yield a Hessian, polarization or Jacobian whose relevant minimum is
strictly positive after quotienting symmetries.

### Independent normalization

If `c(Q)` is the exact support/height/return cost and `g(Q)` the certified
gain, the proof must establish

    g(Q) - c(Q) > 0.

The cost may not be defined by the same operator norm that tautologically
bounds the gain.  Otherwise the same-owner block inequality forces a
nonpositive result.

### Arithmetic return

At least one finite-place gain must survive saturation and the complete
F/V or comparison return.  A valuation present only before returning to the
label lattice is not admissible.

### Archimedean attachment

The certificate must couple to the Roy/theta smallness engine on the same
filtered lattice.  A positive regulator with no quantitative attachment to
the small auxiliary object does not close the proof.

## 3. Candidate families still logically open

The current no-go does not cover the following families.

1. A regulator or height pairing whose polarization couples the two Kummer
   labels and whose local decomposition has a strict product-formula surplus.
2. A genuinely non-contractive cup/Massey product between different graded
   pieces of the same mixed-Tate object.
3. An arithmetic intersection form on an integral model whose positive
   archimedean term is not exactly repaid at finite places.
4. A new owner object with independent normalized support, followed by a
   proved same-problem comparison rather than a relabelling orbit.
5. A nonlinear theta multiplicity functional whose stagewise divisor grows
   linearly while its integral transition height remains linear with a
   strictly smaller coefficient.

These are search directions, not asserted constructions.

## 4. Immediate two-log test

For the `log(3),log(6)` path, any proposed `Q` must be tested first on the
explicit period tuple

    x=log(3),
    y=log(6),
    I36=log(3)^2+Li_2(1/3),
    I63=xy-I36.

It must distinguish variations in both `x` and `y`.  A function only of
`I36-I63`, `xy`, or one Frobenius-difference row has rank at most one on the
label plane and fails immediately.  Its integral local version must be
compatible with the good-prime Smith profile `(1,p,p,p^2)`.

## 5. Entry criterion for the Schanuel proof phase

The toolchain should enter the claimed proof phase only after one candidate
passes all six requirements above and produces a checked strict inequality
on the two-log test.  Before that point, the work remains tool development.

## 6. Machine-readable status

    LOCAL_HEISENBERG_SUPPLIER_GOOD_PRIMES: CLOSED
    SAME_OWNER_LINEAR_TERMINAL_BETA_GT_ONE: IMPOSSIBLE
    NEXT_TERMINAL_CLASS: NONLINEAR_OR_NEW_OWNER
    MOTIVIC_COBRACKET_IMPLIES_PERIOD_INDEPENDENCE: FALSE_WITHOUT_NEW_THEOREM
    NONLINEAR_CERTIFICATE_STRICT_GAIN: NOT_CONSTRUCTED
    SCHANUEL_PROOF_PHASE_READY: FALSE
    SCHANUEL_PROVED: FALSE

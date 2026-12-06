# Pointed differential closure: a finite bridge to Ax--Schanuel

## Setup

Let `B = Qbar[x_1,...,x_n,y_1,...,y_n]` be the ambient coordinate ring and
let `I(W) subset B` be the defining ideal of the algebraic closure `W` of
`p=(a,exp(a))`.  Let `R` be the radial derivation

    R = sum_i x_i (partial_{x_i} + y_i partial_{y_i}).

For a finite set of generators `f_1,...,f_s` of the defining ideal of `W`
inside the ambient coordinate ring, define the ascending differential-ideal
chain

    J_q = ( R^k f_j : 0 <= k <= q, 1 <= j <= s ).

The chain stabilizes: for some finite `q_0`,

    J_(q_0+1) = J_(q_0),

by Noetherianity of the ambient polynomial ring.  Consequently
`J_(q_0)` is `R`-stable, because `R(J_q) subset J_(q+1)`.

## Pointed closure lemma

Assume that

    (R^k f_j)(p) = 0

for every generator `f_j` and every `0 <= k <= q_0`.  Set

    Z = V(J_(q_0)).

Then:

1. `p in Z`, since every generator of `J_(q_0)` vanishes at `p`;
2. `Z subset W`, since `J_(q_0)` contains the original ideal `I(W)`;
3. `Z` is `R`-stable, since `J_(q_0+1)=J_(q_0)`;
4. `dim Z <= dim W = n-1`.

Thus the Ax--Schanuel radial gap theorem for an `R`-stable algebraic variety
through the selected point gives the contradiction

    n+1 <= dim Z <= n-1.

The argument is purely algebraic once the finite vanishing conditions are
available.  It also explains precisely what “pointed transport” must mean:
it is not transport of the tangency locus, but vanishing of a finite jet of
the differential ideal at `p`.

## Why this is a useful reformulation

The required conditions are finite, despite the differential closure being
defined using all iterates of `R`.  The unknown bound `q_0` depends only on
the finitely generated ideal and the chosen derivation, not on analytic
choices.  Therefore an AJR statement can target the finite list

    { R^k f_j : 0 <= k <= q_0 }

directly.  The branch-labelled Tate-jet machinery in Note 616 is exactly the
kind of arithmetic input that could certify these evaluations.

This also repairs the earlier geometric shortcut: support on the tangency
locus alone is insufficient, whereas finite vanishing of the differential
ideal at `p` produces an actual pointed stable variety.

## Remaining arithmetic task

The missing theorem is now sharply stated:

> For a minimal Schanuel counterexample, the finite AJR package forces
> `(R^k f_j)(p)=0` through a Noetherian stabilization index `q_0`.

If this is proved, the Ax--Schanuel route closes without needing a universal
claim that the raw radial tangency locus contains `p`.

## Status

`PROVED`: the differential-ideal construction, finite stabilization, and
pointed Ax-gap implication.

`OPEN`: the arithmetic finite-jet vanishing at the stabilization index.

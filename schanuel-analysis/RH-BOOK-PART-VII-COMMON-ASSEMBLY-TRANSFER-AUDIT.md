# RH book Chapters 26--32 audit: common assembly before HypsAlt

Date: 2026-11-27

## Scope and interpretation

This dependency-oriented audit reads Chapters 26--32 of the local readable
book: the six VWin chapters and Green's classification chapter.  These are
the two inputs immediately preceding Part VIII's HypsAlt construction.  It
uses the existing Part VI and Part VIII audits and checks only the directly
named Green source interfaces.  It does not sequentially scan Lean.

The purpose is to identify how local error, common-window selection, stable
finite labels, same-bundle assembly and threshold closure connect.  This is
not an independent verification of RH, VWin or Green, and it does not prove
Schanuel's conjecture.

## 1. The bridge in one sentence

VWin turns infinitely many possible local torsion losses into one weighted
budget on one selected interval; Green turns the finite type spectrum into
one canonical label system whose bad part has uniformly small weight; the
closed-family theorem B7.54 combines those two outputs with the Part VIII
selection so that division, loss, rows and columns belong to one chain
realization.

Neither input chooses the final bundle by itself.  They are supplier
contracts consumed by the Part VIII common-witness machinery.

## 2. Minimal dependency graph across Chapters 26--32

```text
VWin side (Ch.26--31)                       Green side (Ch.32)

Sha localization kernels                   regular cuspidal characters
        |                                   + Frobenius orbit labels
        v                                            |
2 / minus / plus length split                        v
        |                                   unique polynomial labels
        v                                   + central series idempotents
finite-rank twisted cokernels                         |
-> finitely many ell-adic centres                     v
        |                                   nonnegative U/J weights
        v                                   + lower/upper comparison
one interval for union of exceptions                  |
        |                                             v
        v                                   small bad-label mass
total weighted bound on [Y,Y^2]             at both type primes
        |                                             |
        +----------------------+----------------------+
                               v
                  compatible arithmetic row system
                  with label-preserving injection
                               |
                               v
                    closed defect bound B7.53
                               |
          closed local-length estimate B8.40 --------+
                               |
                               v
                    connected families B7.54
                               |
                               v
        common chain realization, division exponent 2,
                    loss exponent 0
                               |
                               v
             Part VIII B8.04/B8.05 selection
                               |
                               v
                    one HypsAlt bundle
```

The important owner transitions are explicit.  A cohomological length does
not become a row defect directly; B8.40a first converts the window bound into
the division/local-error input.  A Green label weight does not become an
actual retained dimension directly; B7.52 assumes a compatible arithmetic
row system whose kernel dimensions count the same labels and whose retained
indices inject exactly onto the labels good at both primes.

## 3. Local error has two independent components

### 3.1 Arithmetic local loss

Chapters 26--31 control

    sum_ell log(ell) sum_k length Sha_{ell,k}(E)

on one interval.  The three owners remain distinct: dyadic, negative
Bernoulli/duality, and positive automorphic/deformation.  The cyclotomic
tower produces at most R exceptional twist centres; a single interval is
chosen for the union of all centres needed by the fixed set of suppliers.
Part VIII's B8.40a consumes this as a bound for division and weighted local
lengths, not as pointwise vanishing.

### 3.2 Spectral selection loss

Green's theorem gives canonical polynomial labels for finite GL modules.
For squarefree labels the series is a single Harish--Chandra product, its
Whittaker weight is explicit, and the U and J idempotent weights satisfy

    (1 - p^-1) w_U(f) <= w_J(f) <= (1 + p^-1)^n w_U(f).

Collision, missing-factor and long-factor estimates define good labels.
B7.51 bounds the total weight of bad labels at each type prime.  B7.52 then
uses the same label-indexed arithmetic row system and relative counting to
show that the fraction of discarded rows is exponentially small.

These two errors cannot be merged prematurely.  The first is a local
cohomological/denominator budget indexed by ell and k.  The second is a
finite spectral mass defect indexed by polynomial label pairs.  Their common
meaning arises only after both are tied to the selected Part VIII bundle.

## 4. Common selection is intersection before choice

There are three nested selection operations.

1. VWin selection forms the union of all finite exceptional-centre sets and
   chooses one interval working for the whole union.
2. Green selection declares a retained spectral index good only when its
   labels pass at both distinguished type primes; the retained-to-all map
   must preserve labels and have image exactly this intersection.
3. Part VIII selection intersects every closed row, local, period, covolume
   and counting threshold before choosing the family and bundle.

The order matters.  Choosing different VWin intervals per prime, different
label realizations per row, or different bundles per estimate would prove
only separate existential statements.  B7.53 and B7.54 are the bridge to the
strong simultaneous quantifier: keep the size thresholds, take one common
point cutoff, select one family meeting all of them, then construct one chain.

## 5. Green supplies label stability needed by the same bundle

The useful contribution of Green is more than a count of irreducibles.

- Regular characters agree exactly on Frobenius orbits.
- Prime polynomial labels inject into and exhaust cuspidals.
- Each irreducible has a unique polynomial label.
- Arithmetic relabelling changes conventions by a degreewise permutation
  while preserving degree, squarefreeness and the actual series projector.
- Series idempotents have nonnegative weights.
- Good/bad events are therefore properties of stable labels, not of a basis
  chosen independently at each place.

This is what lets Part VIII item 8 demand that finite types, Hecke actions,
row/layer blocks and rational theta maps all use one label dictionary.  It
also explains why CommonRoy's ten active characters need persistent typed
labels through PeriodFinite, lowering, glue and any adelic realization.  A
mere equality of dimensions is insufficient.

## 6. Same-bundle assembly contract

At the Ch.32 to Part VIII boundary, a compatible arithmetic row system must
match the point's rank, field degree, root-discriminant parameter,
archimedean signatures and Harish--Chandra parameters.  Its finite level is
the product of the same two type primes; its full dimension is the point's
`D_all`; its formal degrees, quotient volume and kernel identity coefficient
multiply to the point's `D_star`; and its local idempotents use the declared
additive characters.

B7.52 additionally requires:

- a label-preserving injection from retained to all row indices;
- image exactly the indices good at both type primes;
- for every label subset, convolution-image dimension equal to the number
  of indices with those labels;
- cylinder kernel identities using the same weights;
- relative counts for those same cylinders.

This is an early version of the Part VIII same-object principle.  It prevents
using Green weights from one model to estimate dimensions in another.

## 7. Threshold closure as a mathematical operation

B7.53 does not merely restate B7.52 asymptotically.  It packages the defect
bound as `Closed` on the Part VIII family class: family-size thresholds are
retained, a common point threshold is taken, and the selected types provide
the Green weights on those same rows.

B7.54 then assumes both:

- the weighted local-length estimate is closed on the selected family
  class; and
- the Green polynomial classification and its compatible family data.

It combines all closed estimates, chooses one family meeting their threshold
record, and obtains a common chain with division/loss exponents `(2,0)`.
This is the direct predecessor of B8.04/B8.05 and of the `closed` field in
`CommonRoyHypsAltLite`.

The transferable lesson is precise: an eventually true supplier must expose
its dependency list and cutoff.  Assembly takes the maximum/intersection in
dependency order before selecting an object.  It may not hide a cutoff that
depends on a later-selected twist, character or relation.

## 8. Interface to CommonRoyHypsAltLite

The Part VIII audit proposed `CommonRoyHypsAltLite`.  Chapters 26--32 suggest
two prerequisite records.

### `CommonRoyResidualWindow`

This is the `SchanuelResidualWindow` contract from the Part VI audit,
specialized to a CommonRoy relation packet.  It must own the finite-rank
local obstruction module, all exceptional centres, the union-before-window
selector, and the total denominator budget used by the exact quotient
lattice.

### `CommonRoyFiniteLabelSeries`

This new record should contain:

1. persistent labels for all endpoint characters and retained spectral
   lines;
2. a proof that label equality agrees with actual character/eigenline
   equality modulo an explicitly declared symmetry;
3. idempotents or exact projectors with nonnegative weights;
4. a label-preserving map from the finite endpoint model to every analytic
   or adelic realization;
5. a good-label predicate and an explicit bad-mass/rank bound;
6. image exactly the good indices, not merely an injection into them;
7. counts and kernel traces computed on that same selected index set.

`CommonRoyHypsAltLite` should depend on both records and then add the exact
same-object evaluation, lattice, metric, height and threshold fields.  The
dependency should be typed as

    ResidualWindow + FiniteLabelSeries
      + exact finite/adelic realization + actual quotient height
      -> CommonRoyHypsAltLite.

The current ten active Walsh characters provide persistent finite labels and
exact orthogonality, but no label-preserving automorphic/adelic realization,
no good/bad spectral mass theorem, and no common residual-window owner for
the actual quotient denominator.  Therefore this constructor is not yet
available.

## 9. Transfer boundary

### Portable interfaces

- union finite exceptional sets before choosing a common interval;
- split independent error owners and add them only at the consumer;
- canonical persistent labels and relabelling equivalences;
- positive projectors and explicit bad-part bounds;
- retained indices equal, rather than merely map into, the good-label set;
- all counts, traces and dimensions use the same label-indexed object;
- `Closed` suppliers expose thresholds and dependencies;
- select the family/bundle only after intersecting all closed suppliers.

### Automorphic/arithmetic-specific suppliers

- Sha, Poitou--Tate, Bernoulli and Iwasawa-tower inputs of VWin;
- automorphic/deformation rigidity used in the positive VWin budget;
- Green's classification for actual `GL_n(F_p)` cuspidal characters;
- Harish--Chandra induction and Gelfand--Graev/Whittaker multiplicity;
- compatible arithmetic row systems with discrete series, formal degrees,
  adelic fundamental-domain volumes and convolution kernels;
- the B8.40 local-error conversion and the unitary theta-chain realization.

CommonRoy can replace Green by its explicit finite abelian character table,
but it still must prove the downstream label-preserving realization and
bad-part/count interfaces.  It cannot import the automorphic conclusions
from a different group.

## 10. Gate assessment

    VWIN-TO-LOCAL-ERROR OWNER TRANSITION                    UNDERSTOOD
    GREEN LABEL / PROJECTOR / BAD-MASS PIPELINE             UNDERSTOOD
    CLOSED DEFECT + LOCAL-LENGTH FAMILY ASSEMBLY            UNDERSTOOD
    PART VII -> HYPSALT MINIMAL DEPENDENCY BRIDGE           CLOSED
    COMMONROY RESIDUAL-WINDOW RECORD                        OPEN
    COMMONROY FINITE-LABEL-SERIES ANALYTIC REALIZATION      OPEN
    COMMONROY SAME-INDEX BAD-PART AND COUNT THEOREM         OPEN
    COMMONROYHYPSALTLITE CONSTRUCTOR                        OPEN
    GATE I / SCHANUEL                                       OPEN

## Source anchors

- `sources/rh-lean-roadmap/docs/src/book/main.tex`, Chapters 26--32,
  especially B6.08--B6.14, B6.20--B6.27, B6.39, B7.21--B7.54.
- `sources/rh-lean-roadmap/docs/src/reading-guide-en.tex`, input and HypsAlt
  maps.
- `anthropic-rh-grh/lean-source/src/Development/AbelianVarietyTheory/
  Definitions/NonGaloisDescent/LabelDatum.lean`.
- `anthropic-rh-grh/lean-source/src/Development/AbelianVarietyTheory/
  Proofs/InertiaEigenvalues/GreenCuspidalCharsByRegularCharsProof.lean`.
- The sibling `SumRangeEqRoots.lean` bridge from regular characters to
  `GlobalTheory.GLq.Green`.
- `RH-BOOK-PART-VI-VWIN-SCHANUEL-AUDIT.md` and
  `RH-BOOK-PART-VIII-HYPSALT-COMMON-WITNESS-AUDIT.md`.


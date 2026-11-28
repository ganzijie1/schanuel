# RH Book Parts IV-V: Same-Object Division and Slope Audit

Date: 2026-11-26

Primary source: rh-lean-roadmap book, commit dd9c165, Chapters 18-25.

## 1. Exact architecture

The relevant chain is:

1. Chapter 18 glues finitely many character-dependent local row lattices by
   intersecting their localizations.  The resulting global row lattice
   recovers the selected character type at every finite place.
2. Chapter 18 transfers the period valuation bound from analytic test vectors
   to coordinate rows by an integral decomposition and a bridge identity.
3. Chapter 19 forms one fractional ideal from all local valuation budgets and
   shifts the actual column lattice by that ideal.  Localizations determine
   this shifted lattice uniquely.
4. The local valuation bound cancels exactly the permitted local denominator
   of the shifted column.  Consequently the shifted column pairs integrally
   with the one globally glued row lattice.
5. Chapter 20 identifies the exact mean-slope change of the shifted column as
   the sum of local logarithmic prime budgets.  This is an equality, not an
   asymptotic analogy.
6. Chapter 23 applies a Bost-Chen slope inequality simultaneously to a family
   of period maps.  Near-frame estimates and a layer-cake count prevent the
   family from losing too much target rank.
7. Chapters 24-25 identify the lower finite-place gain and upper complex-place
   bound, normalize eight error terms, and choose chain length of square-root
   size to obtain the prime-sum bound.

The key same-object statement is therefore:

finite valuation gain and archimedean period height are two bounds on the
same divided column lattice paired with the same glued row dual.

## 2. Book-level theorem anchors

- Theorem 18.4: gluing finitely many local lattice changes.
- Proposition 18.8: period bounds on the coordinate row lattice.
- Proposition 19.2: unique realization of all local shifts by one fractional
  ideal.
- Lemma 19.4 and Proposition 19.7: cancellation after division and integral
  pairing into the common dual.
- Theorem 20.16: integral inclusion, height control, upper slope bound, and
  exact slope-change equality in one coordinate package.
- Theorem 20.19: return from coordinates to the original period data.
- Theorem 23.7: strong family slope inequality.
- Theorem 23.8: application to the divided period family using two frame
  estimates.
- Theorem 25.12: square-root size-window bound after normalized error control.

## 3. What this changes for CommonRoy

The correct transfer target is not merely a positive Gram completion or a
finite character projector.  A candidate CommonRoy object must supply all of:

1. one finite family of row types indexed by the actual characters;
2. full local row lattices and one global intersection recovering them;
3. an actual column lattice and a single finitely supported divisor budget;
4. a fractional-ideal shift uniquely realizing all local divisions;
5. valuation cancellation for every row against that same shifted column;
6. one common dual row lattice containing every resulting pairing;
7. an exact formula for the slope change of that actual shifted column;
8. a family of complex maps with source and target frame estimates;
9. a return map identifying the coordinate pairing with the original
   exponential-label endpoint.

The finite q=2 model currently supplies character rows, a same-object positive
metric, and exact finite kernels.  It does not supply items 2-9 as a single
adelic/archimedean object.  In particular, completing 1024 character modes to
obtain spectral denominator 32 is not a substitute for fractional-ideal
division and common-dual integrality.

## 4. Transfer to Schanuel

This architecture suggests a precise contradiction engine for Schanuel:

- a putative low-transcendence relation should create a long family of local
  valuation gains on one label-sensitive column lattice;
- the gains should be combined into one divisor and paid once;
- all relation-detecting rows should pair integrally with the divided column
  through one global dual lattice;
- the exact finite slope gain should exceed a complex height upper bound for
  the same family of maps.

What remains missing is constructive, not terminological: no current module
attaches such a column lattice functorially to arbitrary algebraic numbers
and logarithms, proves the required local gain, or returns the period pairing
to the actual CommonRoy exponential endpoint.  VWin-like control of extra
torsion is also absent.

## 5. Verdict

RH_COMMON_DUAL_DIVISION: EXTRACTED

RH_SAME_OBJECT_SLOPE_SANDWICH: EXTRACTED

COMMONROY_REALIZATION: OPEN

SCHANUEL_GATE_I: OPEN

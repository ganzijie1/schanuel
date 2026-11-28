# RH full-corpus semantic census, batch 8: Exchange suppliers

Date: 2026-11-26

## 1. Scope and count

This batch reads all twelve modules under
`src/New/Determinant/Exchange/` in the compact RH corpus:

| Module | Lines |
|---|---:|
| `ConeImage.lean` | 475 |
| `EquivariantDifference.lean` | 351 |
| `ExplicitMatching.lean` | 939 |
| `LargeTriple.lean` | 1,185 |
| `MatchingPartners.lean` | 641 |
| `NegativeIndices.lean` | 514 |
| `OneSquare.lean` | 1,042 |
| `RealVectors.lean` | 788 |
| `RemovingPlanes.lean` | 685 |
| `StableSpacesStandardData.lean` | 848 |
| `TheoremForPartners.lean` | 1,109 |
| `VanishingDescends.lean` | 185 |
| **Batch total** | **8,762** |

The authoritative manifest remains `803` modules and `477,124` physical
lines.  Declaration-level coverage is now `62/803` modules and
`34,327/477,124` lines.  This is a direct semantic census, not a transitive
closure proof: `full_census=false`.  It does not prove RH, Gate I, or
Schanuel, and it does not modify the total ledger.

The question for this batch is narrower: which Exchange theorems really
supply the upstream fields of batch 7's `BasedRoySquareTriangle`, and which
only consume matching, nonvanishing, stable-range, or edge hypotheses?

## 2. Supplier map

| Module | What it genuinely supplies | What it still consumes |
|---|---|---|
| `MatchingPartners` | canonical block matched data; coset sections; matched data imply same-section pairs | tame character, local constancy, primitive support or `HasLeftInv` |
| `EquivariantDifference` | the difference of large and small sides is an equivariant lift | a same-section pair, Schwartz vectors, even-rank and boundedness data |
| `StableSpacesStandardData` | propagation from one standard datum and self-dual coefficient vanishing to all matched data | an equivariant lift, frame membership, shear invariance and `VanishesAtSelfDual` |
| `NegativeIndices` | coefficient vanishing when the real form is not represented | weight/sign inequalities, integrability and compact-stabilizer hypotheses |
| `LargeTriple` | standard-data row/column identity from a period identity; equal-rank factor bookkeeping | adapted splittings, period identity, slice support/sign alternative, Schwartzness |
| `RealVectors` | smooth Witt bump and concrete real vectors realizing the period identity | adapted splittings, even residual rank, a supplied equal-rank Schwartz vector |
| `ConeImage` | a vector upstairs whose cone image realizes a prescribed lower theta integral | adapted one-plane splittings, even rank and positive analytic parameter |
| `RemovingPlanes` | descent of an already proved row/column exchange identity through hyperbolic planes | the identity upstairs, adapted splittings, parity, rank and sign matching |
| `VanishingDescends` | descent of total theta vanishing through one or many planes | total vanishing upstairs, analytic continuation, weight and stable-range inequalities |
| `TheoremForPartners` | nonzero exchange constant `c`; exchange identity for every matched residue datum in the stated range | `AreMatched`, tameness, sign/rank/weight range, Schwartz input |
| `OneSquare` | the local `SquareLaw` for four typed edge families | `IsEdgeFamily`, all four character compatibilities, tameness, matching and range inequalities |
| `ExplicitMatching` | explicit determinant-polynomial applications of the exchange theorem | the exchange theorem and its definite-space/rank hypotheses |

Thus this directory is not one undifferentiated supplier.  It contains a
pipeline with several genuine construction stages and several consumers.

## 3. Matching partners are structured, not arbitrary

`MatchingPartners.areMatched_block` supplies an actual matched pair for the
canonical block determinant functions.  The local-section machinery proves
unique primitive coset representatives and factors invariant linear maps
through the right datum.  `AreMatched.mem_sameSectionPairs` then turns an
already matched pair into the same-section input used by
`EquivariantDifference`.

This does not say that any two arrays of the same rank are matched.
`AreMatched` records integral primitive support, the row/column block
decomposition and determinant-character covariance.  In particular, a
rational or Smith-changing coordinate corner does not inherit matching just
from full Gram rank.

`TheoremForPartners.exists_areMatched_modDatum_eq` is a transport theorem:
it lifts a matched pair over a residue ring to locally constant matched data
over the product of local fields.  Its hypothesis is still the residue-ring
`AreMatched` statement.  It preserves matching; it does not invent it.

## 4. How one exchange identity is actually constructed

The construction is layered:

```text
matched pair
 -> same-section pair
 -> equivariant difference
 -> vanishing on a standard datum/self-dual coefficients
 -> vanishing on every matched datum
 -> row/column exchange identity.
```

`LargeTriple.exists_thetaLarge_eq_smul_of_isPeriodIdentity` makes this
explicit.  It constructs the equivariant difference, proves its standard
coefficient vanishes, and invokes
`IsEquivariantLift.apply_eq_zero_of_areMatched`.  The latter is a propagation
theorem and consumes `VanishesAtSelfDual`, standard-frame membership and an
already matched locally constant datum.

`RealVectors.exists_rowColExchangeIdentity_sum` supplies the real vectors and
period identity using a smooth local Witt theorem and a compactly supported
bump.  `RemovingPlanes` and `ConeImage` then move this identity down a tower
of hyperbolic planes.  `VanishingDescends` performs an analogous descent for
total vanishing.  These plane-removal theorems do not create an identity from
rank data alone; they consume the identity or vanishing statement upstairs.

## 5. The exact local square supplier

`TheoremForPartners.exchange_identity` supplies an exchange constant `c`
with

```text
|c|^2 = C * lValueProd(...),
C > 0,
C * lValueProd(...) != 0.
```

Consequently this `c` is nonzero.  The theorem still consumes the sign
balance, rank difference, stable negative-index range, weight bound,
tameness, Schwartzness and `AreMatched`.

`OneSquare.one_square_identity_of_isEdgeFamily` packages four such exchanges
into the `SquareLaw` required by batch 7.  This is a genuine supplier of the
local square relation, but only after the following typed inputs have been
provided:

```text
four IsEdgeFamily witnesses;
one rank equivalence n + n' = n1 + n2;
sign and stable-range inequalities;
tame residue characters;
four compatible splitting-character products;
matched row/column data at every modulus.
```

There is one decisive nonvanishing boundary.  The square scalar is
`kappa / c`.  `c != 0` is proved, but the theorem only returns
`kappa : Complex`; it does not prove `kappa != 0`.  Therefore Exchange
supplies a possibly-zero `SquareLaw`, not the nonzero square weight consumed
by `TriangleNorms` and batch 7's injectivity propagation.

No theorem in these twelve modules proves injectivity of `pairLift`,
`modLift`, or the first composite edge.  The occurrences of injectivity in
the directory concern finite-dimensional polynomials, coordinate
equivalences, or coset encodings.  First-edge injectivity remains a separate
Rallis/positivity input in the chain layer.

## 6. Stable spaces, large triples and plane removal are conditional

Three tempting overstatements are excluded by the source:

1. Stable-space propagation does not supply matching.  It accepts
   `AreMatched` and spreads one standard vanishing result to all matched
   data.
2. Large-triple assembly does not supply a period identity for arbitrary
   vectors.  `RealVectors` constructs one under adapted-splitting and even
   rank hypotheses.
3. Plane removal is not an arbitrary owner-change principle.  It follows
   explicit isometric hyperbolic splittings, preserves the typed row/column
   identity, and pays positive or unit-modulus constants.  It has no theorem
   identifying an unrelated finite-index lattice owner.

`ExplicitMatching` is downstream.  Its determinant polynomials make the
exchange theorem usable in a definite application, but they do not remove
the theorem's matching, rank, sign or nonvanishing obligations.

## 7. Transfer to the five-coordinate changed owner

The current Common--Roy finite corner has five target coordinates, common
nilpotent lowering, homogeneous window levels and full combined Gram rank.
It changes four old owner directions, with Smith factors `(1,1,2,2)`.

The transferable Exchange contract is a
`ChangedOwnerRoyExchangeSquare`:

```text
ChangedOwnerRoyExchangeSquare:
  old integral owner R_old and explicitly saturated new owner R_new;
  inclusion/kernel/image diagram carrying Smith cost (1,1,2,2);
  four typed edge families on R_new, not merely two full-rank mode maps;
  exact rank equivalence and sign/level balance for all four nodes;
  residue-level matched partners with primitive support and character covariance;
  transport of lowering and windows through the same based maps;
  a SquareLaw on R_new with common scalar kappa/c;
  proofs c != 0 and kappa != 0 kept as distinct fields;
  a same-metric adjoint/Rallis identity and first-edge injectivity;
  the Smith loss charged once before same-owner chain determinants are taken.
```

What transfers now:

```text
five-coordinate typed lowering/window closure;
positive combined finite Gram rank;
primitive combined integral first edge with Smith factors (1^12);
explicit owner-change rank four and Smith factors (1,1,2,2).
```

What does not yet transfer:

```text
an AreMatched partner for the five-coordinate maps;
four IsEdgeFamily witnesses and splitting-character compatibility;
an exact local SquareLaw on the changed saturated owner;
kappa != 0;
a same-metric adjoint/Rallis law;
uniform saturated-owner and near-isometry/HS bounds.
```

The Exchange corpus therefore gives a precise construction target, but it
does not authorize relabelling the old owner after the Smith-changing corner.
Matching must be rebuilt on the saturated changed owner, and the two
nonvanishing problems must be closed separately.

## 8. Supplier boundary

```text
RH MATCHED RESIDUE DATA -> LOCAL FIELD TRANSPORT         CLOSED
RH ROW/COLUMN EXCHANGE CONSTANT c != 0                   CLOSED IN RANGE
RH POSSIBLY-ZERO LOCAL SQUARELAW                         CLOSED IN RANGE
RH COMMON SQUARE SCALAR kappa != 0                       NOT SUPPLIED
RH FIRST-EDGE INJECTIVITY BY EXCHANGE MODULES             NOT SUPPLIED
COMMONROY FIVE-COORDINATE TYPED RANK CORNER              CLOSED FINITELY
COMMONROY COMBINED PRIMITIVE FIRST EDGE                  CLOSED FINITELY
COMMONROY CHANGED-OWNER MATCHED PARTNERS                  OPEN
COMMONROY NONZERO BASED SQUARE AND ADJOINT                OPEN
COMMONROY UNIFORM SATURATED-OWNER/HS LEDGER               OPEN
G1 / CRC-1 / GATE I / SCHANUEL                            OPEN
```

## Reproduction

```text
python computations/rh_full_corpus_exchange_supplier_census_batch8.py
```

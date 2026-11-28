# RH full-corpus semantic census, batch 7: square-to-chain norm propagation

Date: 2026-11-26

## Scope

This batch reads all six modules in `src/New/Determinant/Chain`, totaling
3,432 UTF-8/LF physical lines:

```text
ChainNorms.lean      807
Moduli.lean          430
NormOfChain.lean     528
SquareLaw.lean       511
TriangleLifts.lean   658
TriangleNorms.lean   498
```

These counts agree with `RH-SHORT-MODULE-MANIFEST.json`.  Declaration-level
coverage is now `50/803` modules and `25,565/477,124` lines.  Therefore
`full_census=false`.  This batch extracts a proof architecture; it does not
prove RH, Gate I, or Schanuel.

## 1. Six-module semantic map

| Module | What it supplies | What it only consumes |
|---|---|---|
| `SquareLaw` | finite-ring point law, `nextDatum`, Fourier-transformed square identity, uniqueness/translation of matched data | an already proved `SquareLaw`, primitive additive and multiplicative characters, valuation-pair matrix completion |
| `TriangleLifts` | the concrete triangle spaces, row lifts, opposite-space identifications, first-edge injectivity and Rallis inner-product series, left/reversed edge objects | stable-range Rallis, sharp point data, edge-family and conjugate-kernel results imported from elsewhere |
| `Moduli` | multiplicative `HasAbsUpToNormPower` calculus, quotient-ratio packaging, ramified-ratio height aggregation | critical-pair L-value identities and a pre-existing `HasSmallRatios` family; it does not choose the twists |
| `ChainNorms` | concrete descents, the two square commutation laws, an actual `IsTriangle`, square moduli, final level-chain injectivity | exchange/one-square theorems, nonzero first edge, matched finite data and Hecke-value ratio formulas |
| `TriangleNorms` | abstract induction from squares to chains, injectivity propagation, adjoint propagation and the full-chain Gram product | `IsTriangle`, `HasSquareModuli`, nonzero weights, first-edge injectivity and first-edge Gram operators |
| `NormOfChain` | positivity and exact chain determinant factorization; cancellation of Rallis and one-lift determinant factors | the whole triangle package, equal multiplicities, finite dimensionality, positive one-lift determinants and small-ratio height inputs |

The distinction is essential.  Most long theorems in the final two modules
are powerful consumers of typed hypotheses, not suppliers of the missing
local square, owner, nonzero weight, or arithmetic height bound.

## 2. Local square exchange

`SquareLaw.lean` starts with a typed local relation between functions on two
matrix spaces.  The functions transform by the same determinant character,
and the identity is required for every matched pair.  From that premise,
`SquareLaw.card_mul_apply_fromRows_eq` specializes to the two distinguished
block matrices and exposes the exact general-linear-group cardinalities.

The Fourier branch does not manufacture a square law.  Under primitive
additive and multiplicative characters,
`SquareLaw.exists_sum_matrixFourier_eq_sum_nextDatum` applies the existing
law to Fourier-transformed data.  Its new scalar has an exact modulus:

```text
|gamma|^2 * |R|^(|T|(|T|+2|N|)) = 1.
```

`AreMatched.unique` is the local owner statement: once the right datum and
matching support are fixed, the left datum is unique.  This prevents a
square proof from silently changing the finite datum while commuting two
paths.

Transferable pattern:

```text
fixed local owner/support
 -> exact square identity on matched data
 -> Fourier/transpose square with an explicit scalar
 -> scalar modulus recorded before propagation.
```

## 3. From squares to a triangle

`TriangleLifts.lean` defines the node spaces, row lifts, base owner and
opposite-space isometries.  Its first edge is substantive: sharp local data,
the stable-range inequality and Rallis' formula prove injectivity and an
inner-product series.  This is not formal diagram chasing.

`ChainNorms.lean` then constructs the descents recursively by `nextDatum`.
The first commutation theorem moves a descent past a lift and records a
quotient-ratio modulus.  The second, adjoint commutation theorem moves an
adjoint across the square with modulus one up to a norm power.
`exists_isTriangle` assembles these facts into one concrete `IsTriangle` and,
for the twisted chain, one `HasSquareModuli`.

Thus the direction of dependence is

```text
matching/exchange + first-edge Rallis
 -> one certified square
 -> recursively compatible descents
 -> IsTriangle + HasSquareModuli.
```

The triangle theorem does not create matching partners, a nonzero first
edge, or a quotient-ratio estimate.

## 4. Triangle-chain propagation

`TriangleNorms.lean` is the reusable abstract core.  `ChainCommutes.succ`
multiplies adjacent square constants as a descent is moved through one more
arrow.  `ChainAdjoint.succ` similarly propagates the adjoint law.  The
nonzero-weight assumption is explicit throughout; division by weights is
not a conclusion of the induction.

`IsTriangle.eq_zero_of_weightedChain_eq_zero` propagates first-edge
injectivity down the rows.  It relies on two fields already present in
`IsTriangle`:

```text
d*a maps the base copy into the next base copy;
d*a has trivial kernel on that copy.
```

The strongest abstract output,
`IsTriangle.exists_inner_weightedChain_eq`, expresses the full-chain Gram
form through the ordered product of the first-edge Gram operators.  Its
scalar is the product of square moduli and explicit weight ratios.  It
requires `HasSquareModuli`, nonzero weights and an already supplied
first-edge Gram identity `hS`.

This is exactly “square-local commutation to triangular-chain propagation”,
but it is conditional propagation, not a source of the local data.

## 5. Adjoint and norm product

`NormOfChain.lean` restricts the chain to one fixed finite-dimensional source
owner `targetForms`.  Positivity of each `liftDeterminant` comes from
injectivity of `goodLift`; positivity of `chainDeterminant` comes from
injectivity of the full chain.

The chain Gram identity has the form

```text
Theta(theta)^* Theta(theta)
  = c(theta) * twistFactor(theta)^m
      * product_j rallisOnGood(theta^j,j).
```

Taking determinants is legitimate because all factors act on the same
finite-dimensional owner.  The one-lift identities express each
`liftDeterminant` through the corresponding Rallis operator.  Division by
the trivial-twist formula then cancels the common Rallis determinants and
normalization constants, yielding the exact chain product

```text
Z(theta)/Z(1)
 = normQ(theta)^(e*d/2)
   * product_(i<j) quotientRatio(i,j,theta)^d
   * product_j Z_j(theta^j)/Z_j(1).
```

This is same-owner elimination.  It is not valid merely because several
maps have isomorphic source dimensions: the operators, determinants,
normalizations and quotient ratios are attached to the same chain owner.

## 6. Moduli and height are downstream ledgers

`Moduli.lean` proves that `HasAbsUpToNormPower` is closed under products and
inverses and identifies each `quotientRatio i j` as a ramified ratio.  The
height theorem sums at most `t` lower-point ratios for each factor.

It assumes `HasSmallRatios theta`.  It does not construct `theta`, prove the
underlying L-values nonzero, or supply the favorable arithmetic direction.
Likewise, `NormOfChain` imports equal multiplicities before using a single
endomorphism algebra and determinant.  Neither module supplies multiplicity
matching.

## 7. Common--Roy transfer

The transferable contract is a `BasedRoySquareTriangle`:

```text
one saturated integral source/owner at every displayed node;
based row maps a and returned maps d preserving relation and windows;
an exact local SquareCommutes identity with nonzero rational weights;
an exact SquareAdjoint identity in the same Gram metric;
first-edge d*a injective on the retained owner;
square scalars with a denominator/height ledger;
one common finite-dimensional owner for the final Gram product;
an exact determinant ratio in which common operators cancel once.
```

If these fields are supplied, the RH induction suggests the route

```text
local based square
 -> triangular lowering/return propagation
 -> chain injectivity and adjoint Gram product
 -> same-owner determinant cancellation
 -> finite-place/Archimedean ledger.
```

The current `q=2` Common--Roy audit cannot instantiate the contract.  Its
six-owner indexed stabilized maps share a primitive three-dimensional
kernel, so the first-edge injectivity field fails.  Any corner retaining all
ten owners annihilates that kernel; the owner-relaxed metric corner violates
lowering and windows.  The RH propagation theorem cannot repair either
failure because it consumes injectivity, nonzero weights and typed squares.

A subsequent owner-aware construction now adds five window-homogeneous rows
and closes them under one common nilpotent lowering.  Its combined Gram is
positive definite, but it changes four owner directions with Smith factors
`(1,1,2,2)`.  It does not yet supply a local `SquareCommutes` identity, a
same-metric `SquareAdjoint` identity, or a compatible near-isometry/HS bound.
Thus the next legitimate target is the first based square on this explicitly
changed saturated owner.  Only after that should triangle propagation and
determinant cancellation be invoked.

## 8. Supplier boundary

```text
ABSTRACT SQUARE-TO-CHAIN PROPAGATION                    CLOSED IN RH CORPUS
CONCRETE RH TRIANGLE FROM EXCHANGE + RALLIS             CLOSED IN RH CORPUS
EXACT SAME-OWNER CHAIN DETERMINANT PRODUCT              CLOSED IN RH CORPUS
COMMONROY OWNER-PRESERVING LOCAL SQUARE                 OPEN
COMMONROY NONZERO FIRST EDGE / INJECTIVE CHAIN          OPEN
COMMONROY SAME-OWNER GRAM AND HEIGHT LEDGER             OPEN
G1 / CRC-1 / GATE I / SCHANUEL                          OPEN
```

## Reproduction

```text
python computations/rh_full_corpus_chain_propagation_census_batch7.py
```

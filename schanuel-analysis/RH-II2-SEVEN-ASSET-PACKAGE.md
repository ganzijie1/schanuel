# RH II2 average Bost slope and frame defect: seven-asset package

Date: 2026-11-26

## 1. Scope and ownership boundary

This package audits II2's vertical consumer route.  The shared saturation-first,
Smith/exterior and determinant-line calculus is owned by the horizontal determinant
package and is referenced here as an interface, not counted again.

The immediate source chain and 69-file HN/shift-invariance source closure are
substantive.  Shared-foundation compiled closure and the proof that II1's shifted
lattice and II4's frame act on the identical II2 quotient metric remain open.

## 2. Asset 1: active causal graph

```text
twisted local divisor data
 -> `untwisted_choice`
 -> `second_step_refined_weak`
      -> `lemmaRb`
 -> `divisor_bounds_chain_weak`
 -> `divisor_bounds_sum`
 -> `slope_bounds = boundsMu`
      |-> `dual_lattice_measure`
      |    -> `dual_polygon_identity`
      `-> `log_covolume_slope_mu`
           -> `place_lattice_structure`
           -> `size_maximal_slope`

extreme slopes
 -> HN threshold subobjects
 -> frame-energy corank bound
 -> `layer_cake_formula`
 -> average output slope
```

`lemmaRb` is the only new base-covolume input in the weak second step.  It pairs a
complex place with its conjugate, applies determinant Cauchy--Schwarz to the quotient
metric, uses the product formula on one reference Gram determinant, and then accounts
for local basis-change indices.  Estimating the two place halves independently loses
the cancellation and duplicates the finite index charge.

## 3. Asset 2: trace-dual and quotient-metric object graph

```text
saturated O_K-submodule N <= A
 -> realized Euclidean lattice
 -> orthogonal/saturated quotient
 -> primitive determinant line and Gram covolume
 -> arithmetic degree and HN polygon
 -> trace dual `dualLat A intersect annO N`
```

Trace duality is affine, not centered at zero:

```text
c_K = log 2 - log |disc K| / finrank_Q K.
```

The different ideal, discriminant and the two real coordinates of each complex
place supply this shift.  `dual_polygon_identity` transports the full filtration by
shift invariance.  Replacing trace dual with the Euclidean dual drops arithmetic
data.

The quotient metric is defined by orthogonal projection.  A lifted quotient basis
and a saturated-submodule basis form a unitriangular block change, yielding exact
rank/degree additivity and covolume multiplicativity.  Integral unimodularity alone
does not preserve this metric; `Rerealize` requires local norm-preserving maps.

Two same-object obligations remain:

- II1 must identify its `shiftLat Nu sg`, pairing and target `dualLat RR` with the
  saturated lattice/determinant line consumed here;
- II4 must identify its frame vectors, Hilbert--Schmidt energy and quotient norm
  with this exact quotient metric before its defect can enter the HN corank bound.

## 4. Asset 3: four charges and averaged budget

| Charge | Unique II2 charging point | Forbidden duplicate |
|---|---|---|
| finite relative index | local basis change/saturated inclusion in `lemmaRb` and divisor sum | denominator charge after Gram comparison |
| infinite Gram loss | paired `v,star(v)` quotient determinant | separate worst-case estimates at both places |
| field normalization | `c_K * rank` in trace-dual polygon | recentering duality at zero or adding discriminant later |
| frame defect | threshold/corank energy layer | inserting HS loss into base slope identity |

The HN maximum is attained through a finite certificate: bounded saturated
subobjects are finite, so the objective `degree - theta*rank` has a maximizer.  The
mean estimate is distributional, not a sum of worst cases:

```text
extreme slope control
 -> count bad directions above each threshold
 -> corank <= frame-energy allowance
 -> integrate threshold counts by layer cake.
```

One energy budget therefore controls all bad directions.  Charging one worst loss
at every HN step destroys the average-slope gain.

## 5. Asset 4: II2 consumer interfaces

```text
PairedQuotientCovolume
  saturatedSubobject; quotientMetric; conjugatePlaces
  referenceGram; finiteIndex; productFormulaCancellation

AffineTraceDualPolygon
  traceDual; different; discriminant; complexPlaceFactor
  affineShift; reflectedHNPolygon

FiniteHNExtremizer
  boundedSaturatedFamily; finiteCertificate; attainedMaximum

ThresholdCorankLayerCake
  thresholdSubobject; corankBound; oneFrameEnergy; meanSlope

II2SameObjectBridge
  ii1ShiftedLattice; ii2DeterminantLine; ii4FrameMetric
  equalityOrIsometry; chargeOwnership
```

The first four interfaces are source-grounded.  `II2SameObjectBridge` is the open
integration interface.  The cross-layer determinant package owns their generic
implementation pattern; II2 owns their instantiation in `slope_bounds`.

## 6. Asset 5: failure certificates

Reject a transfer if it:

1. uses a full-rank but nonprimitive image and hides its finite index;
2. forms an unsaturated quotient and later charges torsion again;
3. identifies trace dual with Euclidean dual;
4. drops the different/discriminant/complex-place affine shift;
5. estimates `v` and `star(v)` separately instead of the paired `lemmaRb` object;
6. uses different bases for finite index and infinite Gram without a determinant-
   line bridge;
7. inserts frame defect into the exact base slope identity;
8. charges the same HS energy once per HN step;
9. treats every fixed-row estimate as a common family threshold;
10. uses integral unimodularity as metric isometry;
11. imports II1 containment or II4 frame bounds by name without an exact same-object
    equality/isometry;
12. credits the horizontal determinant package a second time as an II2 proof;
13. reports the 69-file source closure as compiled proof-term/axiom closure.

## 7. Asset 6: applicability boundary

Reusable are saturation-first quotient metrics, affine-normalized duality, finite HN
extremizers and threshold/corank/layer-cake averaging.  RH-specific providers are
theta/period lattices, the totally-complex conjugate-place pairing, the reference
Gram product formula and relative-trace frame energy.

The current II2 theorem does not by itself prove that the II1 finite-place object
and II4 archimedean frame are one determinant line.  A transfer must provide that
bridge before combining their gains or claiming each cost is paid once.

## 8. Asset 7: low-memory audit

`computations/rh_ii2_seven_asset_audit.py` checks a fixed set of direct source
anchors for `slope_bounds`, untwisting, `lemmaRb`, finite divisor aggregation,
trace-dual polygon, finite HN extremizer and layer cake.  It also verifies that the
registry and whole-gap retain the II1/II4 same-object and compiled boundaries.

It does not re-audit the horizontal determinant package, scan all 69 files or invoke
Lean.  Passing certifies the II2 vertical source instantiation only.

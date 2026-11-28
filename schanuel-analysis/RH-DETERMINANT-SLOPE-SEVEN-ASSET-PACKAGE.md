# RH cross-layer package: saturated determinant line and average slope

Date: 2026-11-26

## 1. Status and claim boundary

This package extracts the mechanism shared by II2, III2 and the real-place
covolume chain.  It does not claim that the full theta/cover tower is closed.
The source-level determinant calculus and the single-family covolume
assembler are substantive; the chain-indexed common determinant line, exact
tower-length substitution and compiled/axiom closure remain open.

Primary evidence is recorded in `RH-II2-SLOPE-DETERMINANT-METHODOLOGY.md`,
`RH-III2-METHODOLOGY-STATUS.md`, `RH-III2-DEEP-SUPPLIER-AUDIT.md` and
`RH-THETA-COVOLUME-METHODOLOGY-AUDIT.md`.

## 2. Asset 1: cross-layer causal chain

```text
saturated O_K-submodule and compatible place metrics
  -> orthogonal quotient realization and primitive exterior line
  -> finite relative index + archimedean Gram determinant
  -> product-formula cancellation of the common basis change
  -> arithmetic degree and affine-normalized HN polygon
  -> threshold subobjects -> corank distribution -> layer-cake mean slope
  -> geometric row/cover/component proportionality
  -> one joint descent energy budget + small bad-rank share
  -> normalized covolume candidate for the whole cover tower.
```

The final arrow is not closed merely by proving `CovolumeBoundOfX` for fixed
family data.  It additionally requires a chain-indexed identity and one outer
choice of all constants and thresholds.

## 3. Asset 2: object and normalization ledger

The transported object must remain one rational subspace with one saturated
integral lattice and one based determinant line.  Its presentations are:

```text
N <= A
  <-> realized Euclidean lattice
  <-> saturated orthogonal quotient
  <-> primitive exterior line
  <-> finite index / Gram covolume ratio
  <-> arithmetic degree and HN slopes.
```

Trace duality is affine-normalized by

```text
c_K = log 2 - log |disc K| / finrank_Q K,
```

not centered at zero.  The different, complex-place factor two and
discriminant normalization are therefore part of the object ledger.
`Rerealize` transports the object only through local norm-preserving maps;
integral unimodularity alone does not preserve the archimedean metric.

Across III2, cover degree, flat degree, component share, rank and Haar or
Petersson volume must all be normalized against this same object.  A separate
determinant line at each cover is not an admissible replacement.

## 4. Asset 3: once-paid budget graph

| Charge | Unique charging point | Forbidden duplicate |
|---|---|---|
| finite relative index | saturated inclusion/local basis change | a second denominator charge after Gram comparison |
| infinite Gram loss | paired place quotient determinant | independent worst-case costs at `v` and `star(v)` |
| field normalization | affine term `c_K * rank` | silently recentering trace duality at zero |
| frame defect | threshold/corank energy layer | inserting it into the base slope identity |
| cover descent | summed squared norm of jointly injective maps | multiplying inverse norms at every level |
| bad directions | normalized bad-rank share | charging the worst direction to every rank |

The pointwise III2 assembler records

```text
lcv / D <= mainT + (C1 + C2 + 1) * unitE
```

and a bad-rank proportion at most `3*exp(-x^(ez/7))`.  These are genuine
single-family budgets.  They become tower-uniform only after the actual
roughly `sqrt(X)` chain length is substituted and shown not to multiply any
local denominator, Gram loss, component count or threshold.

## 5. Asset 4: reusable interface

`SaturatedDeterminantSlopeTower` has the following contract:

- input: one rational subspace, one saturated lattice, compatible finite and
  infinite metrics, a finite good-cover filtration, jointly injective descent
  maps, and explicit parameter dependencies;
- invariants: one determinant line, one rank/degree normalization and one
  affine duality shift across every layer;
- progress: every nonterminal layer has strict grade/cover progress and every
  terminal layer has an independent estimate;
- budget: finite index, Gram, field shift, frame defect, descent energy and
  bad-rank share each have one named provider and one charging point;
- output: a normalized mean-slope/covolume bound with a single outer constant
  and threshold.

This interface is reusable in transcendence theory only after the candidate
certificate complex supplies the same saturated quotient and metric at every
window.  Abstract vector-space isomorphism is insufficient.

## 6. Asset 5: failure certificates

- A nonprimitive full-rank image is a finite-index defect certificate.
- An unsaturated quotient is a torsion double-charge certificate.
- Separate finite-place Smith and infinite-place Hadamard bases are a
  determinant-line mismatch certificate.
- A trace-dual formula without the different/discriminant shift is a
  normalization failure.
- Row-dependent or component-dependent constants are a quantifier-order
  failure, even if every fixed row has a valid estimate.
- A drifting metric or determinant line across covers defeats joint
  injectivity; absence of a common kernel does not repair it.
- A tower proof that multiplies a local loss by the number of layers fails the
  once-paid budget contract.

These failures do not automatically imply symmetry or contradiction.  They
identify the exact unpaid arithmetic cost.

## 7. Asset 6: applicability boundary

General: saturation-first quotient calculus, primitive exterior/Gram ratio,
affine-normalized duality, finite HN extremizers, threshold/corank/layer-cake
averaging and joint-energy amortization.

RH-specific: theta/period lattices, CM conjugate place pairing, the reference
Gram product formula, geometric compactification/nef/Hilbert--Samuel inputs
and relative-trace frame energy.  These suppliers cannot be imported into a
Schanuel argument by analogy; they require replacement theorems on the same
certificate object.

The current transfer boundary is therefore: T2/T4 may reuse the ledger only
after their endpoints are identified in one integral quotient with one
archimedean metric and a common filtration.  Primitive Pluecker content alone
does not cross this boundary.

## 8. Asset 7: formal and computational tools

- declaration--consumer--supplier tracing for `slope_bounds` and
  `CovolumeBoundOfX`;
- saturation/index and primitive-exterior double certificates;
- exact block-Gram and quotient-covolume regression identities;
- a parameter-dependency ledger for row, cover, component, field and tower
  length;
- rank-charge lint requiring one provider and one charging point per loss;
- `computations/rh_determinant_slope_seven_asset_audit.py` for low-memory
  package and cross-document consistency checks.

Formal source-chain evidence is substantial.  The active compiled dependency
slice and the shared product-formula/lattice-index/Euclidean-covolume axiom
closure remain open, so this package cannot support an end-to-end RH or
Schanuel completion claim.

# RH III2 deep supplier audit: uniformity, normalization, and tower composition

## Scope and verdict

This note continues `RH-III2-METHODOLOGY-STATUS.md` at the geometric supplier
boundary.  It audits the active compactification, proportionality, top-Chern,
nef/share, short-section and Hilbert--Samuel interfaces used by the
`ThirdPlaceSeries` covolume route.  It does not claim a complete transitive
dependency audit or a new Lean build.

The strongest conservative verdict is:

```text
one-family, one-threshold uniformity over every row, good cover and component
  is explicit in CoversCondition and is mathematically audited at the main
  supplier bodies;

exact normalization and loss-free composition through the architectural
  roughly sqrt(X) theta-lift chain
  are not yet exposed by one theorem-level ledger.
```

Thus the pointwise/one-family orchestration is `M`, while the deepest imported
geometric leaves and the full-tower rate remain `L`.  No item below upgrades
III2 to tower-uniform closure.

## 1. Quantifier skeleton

The source definition is stronger than a theorem proved after fixing a row:

```text
LiftsCondition Q :=
  Closed FamHyp (fun Fm _ =>
    exists C >= 0, EventuallyAtAllPoints Fm (fun x ... p =>
      forall row i, Q Fm x ... p i PP C))

CoversCondition Q :=
  LiftsCondition (fun ... row i PP C =>
    interior(i) -> forall cover Y, GoodCov Y -> Q ... i Y PP C).
```

`EventuallyAtAllPoints` chooses one threshold `x0` before `x`, the family
point, and the row.  Consequently a `CoverDegree`, `ShareCondition`,
`HeightCondition` or `CoverHeightSum` proof chooses its constant and threshold
before all rows and good covers.  Components `Z` occur under the resulting
supplier predicate and are therefore also universally quantified after that
choice.  The constants may depend on the outer family datum accepted by
`Closed`; they do not depend on `x`, `p`, `i`, `Y`, `u1`, or `Z`.

This proves **single-family row/cover/component uniformity**.  It does not by
itself prove a loss-free theorem about composing a chain whose admissible
length is later identified with roughly `sqrt(X)`.

## 2. Provider ledger

The evidence labels follow the project convention: `M` means that the active
proof body and its mathematical role have been read; `L` means that the
interface is located in the real chain but lower mathematical descendants are
not fully reconciled.

| Provider | Proof role | Uniform quantifier order / parameter dependence | Normalization carried to its consumer | Failure boundary | Evidence |
|---|---|---|---|---|---|
| toroidal compactification (`p1`, `ToroidalForFanKS`) | supplies the smooth/SNC/log-Kodaira--Spencer model and local toroidal charts used by proportionality | constructed for each nonzero-signature datum and level; no asymptotic constant is introduced at the final `p1` interface | model, boundary, charts and KS map are level-specific inputs to the same `Y.U` geometry | the final `p1` proposition forgets stronger intermediate properness and ampleness fields; those cannot be silently reused | main construction `M`; deepest integral compactification, normalized blowup and chart leaves `L` |
| `proportionality_principle_compactification` | identifies cusp-form growth with top self-intersection and proves positive reference volume | after the four published packages: `forall D T j Y e o`, with no new constant or threshold; all components occur internally | `Proport Y.U` is exactly `growthOn = ENNReal.ofReal(topDeg)` for every component and strictly antitone weight; positivity is for `vZero` on the same `Y.U` | exactness is local to the chosen compactification/metric; it does not identify a different Petersson, Haar or flat-degree convention | active body and local-chart reduction `M`; lower proportional-positive-volume and invariant-volume descendants `L` |
| `compactification_top_chern_eq_volume` | makes the component reference volume independent of the component, enabling one degree scale | after the published packages: `forall D T j Y e o`; no constant; `EqVolume Y.U` is universal in `Z,Z'` | equality is literally `vZero Y.U Z = vZero Y.U Z'`; the proof uses one component equivalence and one complex-uniformisation covolume formula | equality of `vZero` is not yet a theorem equating every later `dg`, flat degree, Haar covolume and arithmetic degree convention | active compactification/covolume body `M`; complex uniformisation and invariant-volume descendants `L` |
| `covering_degree_eq_alt` / `CoverDegree` | converts weight-run multiplicity, proportionality, Chern-volume equality and birational weights into a common component-image degree scale | one `C,x0` from `CoversCondition`, then all `x,p,i,Y,u1`; the exact geometric leaves themselves have no row-dependent constant | produces `DegAt`: one `delta>0` works for every component with `delta <= dg <= delta/(1-rhoB)`; construction uses `delPrime`, the Vandermonde factor and the same `Y.U,u1` | a componentwise degree identity is insufficient if `rhoB`, `u1`, or the cover comparison is renormalized between levels | orchestration and body `M`; deepest compactification/birational-weight leaves `L` |
| nef lower/upper share (`share_alt_alt`) | sandwiches component rank by the degree scale needed in the mean-height argument | one family constant and threshold before all rows/covers/quotient weights/components; no component-specific choice | `ShareAt` uses exactly `binT * dg` and `rkC(uM)`, with lower factor `1-zed`; the upper proof imports the same proportionality/top-Chern degree used by `CoverDegree` | “nef on each component” does not prove uniform share if the jet metric, rank lattice, or `dg` convention changes; positivity alone gives no rate | active lower/upper proofs `M`; generated Hodge bundle, nef/big, jet-rank and deformation descendants `L` |
| `twisted_bundle_degree_lower_bound` | controls the arithmetic degree lost under the flat twisting line | chooses the explicit `C=120` before `D,T,j,Y,Lb,c1,weight,w,Z`; hence independent of row, cover and component once its displayed size hypotheses hold | compares `degC(la)` and `degC(la+parWt w)` with loss `rkC * C*(f*r*Lb)^2`; it stays inside the same component and degree convention | it is conditional on bounds for level, field size, root scale, cover depth and the flat constant; these hypotheses must be supplied with one outer threshold | active body `M`; flat-twist section, unramified-point and bad-prime descendants `L` |
| `short_generator_norm_comparison` and `covering_short_of_deep_size_flatDeg` | constructs a short spanning family of integral cusp sections for the height comparison | chooses `C=2000+Cb+C2` before every `D,T,j,Y,Lb,weight,Z`; the ThirdPlace wrapper then gives one family threshold and the displayed `C*693` before all rows/covers/components | norm is the same `normOn`/`latOn` Petersson lattice used by the height row; bounds are polynomial in `f*r*Lb` and the weight size | `Cb,C2` are globally chosen only relative to the published package; their deepest Tamagawa/short-span dependencies are not yet reconciled, and the theorem does not compare a changed metric at another level | active construction `M`; short-span composition, Tamagawa and integral cusp-slope leaves `L` |
| `HeightCondition` | turns short sections, geometry, integral frames and Bergman bounds into a component-averaged height budget | constant `C4+C6+C7+C0*C7` and one threshold precede all rows/covers/weights/components | `HeightAt` averages `sl Z` by `Nat.card(Comp)`, while all three error terms are paid after multiplication by `lenT` against one `unitE` budget | component averaging is not automatically cover-degree averaging; compatibility with `dg`, `binT` and changes in component count must be retained in the mean-height theorem | main height composition `M`; geometric comparison, Bergman and deepest short-section leaves `L` |
| component Hilbert--Samuel (`hilbertSamuel_of_component_estimates_alt`) | supplies the lower arithmetic degree term for each component | obtains global `Cp` first, then chooses `10000+2*Cp` before the common threshold and before every `x,p,i,Y,u1,Z` | `HSAt` uses the identical `binT*dg`, `lenT*ht`, `degC(uM)` and pays `A log(max A 1)+R` from the same `unitE` budget | the numerical wrapper does not validate the base arithmetic Hilbert--Samuel theorem, twisted-bundle metric, or component degree normalization underneath it | numerical assembly and quantifier order `M`; base Hilbert--Samuel/height-statement descendants `L` |
| `UniformLowerBoundOfSums.core` and `liftLowBound_of_cover_estimates` | combines degree, share, height and HS component inequalities into the low-slope row | one outer maximum threshold; terminal and every interior row are split exhaustively; output constants are `CU=2*(3*C1+C2+4)` and `max CD (2*(CF+CU)+9)` | uses one component family, one `binT`, one `lenT`, one `unitE`, and the exact component mean-height theorem | it proves a uniform row predicate, not an explicit product/sum formula over an externally specified `sqrt(X)`-long tower | main assembly `M`; transitive geometric leaves and full-tower rate `L` |

## 3. Normalization audit

The active single-level chain is internally coherent at its named interfaces:

```text
Proport + EqVolume
  -> DegAt(delta, dg, rhoB)
  -> ShareAt(binT * dg, rkC, zed)
  -> HeightAt(lenT * component errors, unitE)
  -> HSAt(binT * dg, lenT * ht, degC, unitE)
  -> component mean-height lower bound
  -> LowAt
  -> CovolumeBoundOfX.
```

Three normalization obligations remain below this diagram.

1. `vZero/topDeg/growthOn`, `dg`, flat degree, `degC`, Petersson norms and the
   final lattice covolume are connected by named theorems, but no single
   statement currently records that every transition uses one fixed Haar,
   Petersson, integral-lattice and cover-degree convention.
2. `HeightAt` uses an unweighted average over the finite component type,
   whereas degree/share use `dg` and `binT`.  The current mean-height consumer
   reconciles these at one cover; this reconciliation must be shown stable
   when the cover changes.
3. `EqVolume` equalizes `vZero` across components of one `Y.U`.  It does not
   by definition compare `vZero` across different deep covers or rows.

These are exact bookkeeping obligations, not reasons to reject the pointwise
theorem.

## 4. The actual tower-rate bottleneck

The architecture ledger attributes the final exponent `1/2` to a chain of
about `sqrt(X)` theta lifts.  The audited III2 source establishes a useful but
different statement: after fixing the outer family, a single constant and
threshold work simultaneously for every admissible row and every good cover.
This prevents a hidden *choice* of a new constant for each row.

What has not yet been exhibited is a theorem with the following complete
quantifier and rate ledger:

```text
outer family data
  -> C and x0
  -> for every X and every admissible chain of length m(X) <= O(sqrt(X))
  -> all level normalizations commute
  -> total error is the displayed final error,
     not m(X) times a local error and not a product of m(X) thresholds.
```

In particular, `forall i : Fin m` is not the same as a proof that an
`m`-step composition is lossless.  A uniform inequality at each row may still
accumulate when summed, multiplied, or transported between changing
determinant lines.  Conversely, one must not insert an artificial
`sqrt(X)` multiplier when the actual consumer uses a single common saturated
determinant line and a joint energy bound.  The missing work is to read the
final consumer and prove which of these two situations occurs.

The exact III2 bottleneck is therefore:

```text
deep-leaf normalization reconciliation
  + a chain-indexed determinant-line identity
  + explicit substitution of m(X)
  + proof that joint descent amortizes rather than repeats the local loss.
```

### 4.1 The final `CovolumeBoundOfX` assembler does not itself multiply by the row count

A further source audit narrows where an accumulation loss could occur.
`CovolXOfSteps.covolX_of_lift_bounds_and_coreLe` first extracts the constants
`C1,C2` from `CoreBound'` and `LiftLowBound`, chooses one threshold using
`exists_loss_le`, and returns the single outer constant

```text
C0 = C1 + C2 + 1
```

before the row variable `i`.  Its conclusion is then proved by the pointwise
call

```text
lcv_le ... (g i) (r i) (c i) (b i) (l i) (s i) (k i) (w i).
```

There is no sum or product over `i` in this assembler.  Likewise,
`EventualL3OfCovolume.eventual_L3_of_covolume_alt` transports the resulting
`CovolumeBoundOfX` through a common maximum threshold; it does not insert a
row-cardinality factor.  Thus an `m(X)` loss cannot be charged to the final
cover-to-covolume wrapper.

This does **not** yet prove loss-free tower composition.  It relocates the
remaining obligation to the semantics of `(p.S false).L3 (p.N C CH)`, the
construction of the selected point/row chain, and the identification of the
same based determinant line across those selections.  If `L3` already
encodes the whole chain jointly, the pointwise assembler is the desired one-
budget interface; if it is only a one-row predicate later summed elsewhere,
the loss appears downstream.  That consumer-level distinction remains open.

## 5. Failure boundaries

- Exact compactification proportionality at every fixed level does not imply
  cross-level normalization compatibility.
- One `C,x0` valid for all rows does not imply that summing the row bounds is
  independent of the number of rows.
- Conversely, the audited `CovolumeBoundOfX` assembler performs no such sum;
  inserting an `m(X)` factor at this layer would be an artificial loss.  Any
  genuine accumulation must be exhibited in an actual `L3` consumer.
- Equality of reference volume across components does not identify component
  counts or measures across covers.
- A short-section constant chosen before the component is uniform, but still
  depends on unresolved global suppliers `Cb,C2`.
- The explicit constants `120`, `10000+2*Cp`, `C*693`, and
  `2*(3*C1+C2+4)` do not close III2 unless their outer dependencies and metric
  conventions agree.
- Taking a maximum of finitely many thresholds is harmless only within the
  already exposed finite family.  It does not replace a theorem controlling
  a varying tower length.

## 6. Reusable methodology and acceptance test

The useful extracted paradigm is a **quantifier-first proportionality
ledger**.  Before transporting a geometric estimate into a slope argument,
record:

1. which parameters precede the constant and threshold;
2. the exact normalized quantities on both sides;
3. whether the statement is uniform in objects or compositional in a chain;
4. which losses are paid once by a common determinant line and which are paid
   per transition;
5. the lower proof leaves still at `L` evidence.

III2 can be marked tower-uniformly complete only after one final theorem or
audited theorem chain supplies all of:

```text
one outer C and x0;
row/cover/component-independent normalizations;
an explicit admissible tower-length bound;
a chain composition identity;
the final error after substituting that length;
M-level reconciliation of every active geometric supplier.
```

The present audit closes the first item at the one-family supplier level and
part of the second at each individual cover.  It does not close the last four
items as a full-tower statement.

## Sources

- `RH-III2-METHODOLOGY-STATUS.md`.
- `RH-LEAN-TOP-CHAIN.md`, theta/covolume and arithmetic-package sections.
- `RH-LEAN-FINAL-PACKAGE-FIELDS.md`, pointwise covolume and ThirdPlace supplier
  sections.
- `Development/AbelianVarietyTheory/Definitions/Divisors/Multiplier.lean`.
- `Development/AbelianVarietyTheory/Definitions/Divisors/CovolXOfCovol.lean`.
- `.../ThetaPairLifts/ThirdPlaceSeries/LiftLambdaBound.lean`.
- `.../HodgeBundleWeights/ProportionalityPrincipleCompactification.lean`.
- `.../HodgeBundleWeights/CompactificationTopChernEqVolume.lean`.
- `.../HodgeBundleWeights/ShareStatementOfKnownTheorems.lean`.
- `.../HodgeBundleWeights/TwistedBundleDegreeLowerBound.lean`.
- `.../HodgeBundleWeights/ShortGeneratorNormComparison.lean`.
- `.../HodgeBundleWeights/HilbertSamuelLowerBoundOfComponents.lean`.
- Corresponding `ThirdPlaceSeries` wrappers for cover degree, share, short
  sections, height and Hilbert--Samuel.

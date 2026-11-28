# RH II2: average slope and determinant-line methodology audit

Date: 2026-11-25

## 1. Scope and evidence level

This document audits the whole method carried by the II2 branch, not only the
statement of `slope_bounds`.  The immediate source chain and the 69-file
Harder--Narasimhan/shift-invariance source closure have been read and found
substantive.  Exact all-declaration proof-term reconciliation below the shared
product-formula, lattice-index and Euclidean-covolume foundations is still
open.  Thus the branch is methodologically deep but not globally complete.

## 2. Proof graph

The active top chain is

```text
twisted local divisor data
  -> untwisted_choice
       (piecewise replacement, index and error identities)
  -> second_step_refined_weak
  -> divisor_bounds_chain_weak
       (finite support + local lattice estimate)
  -> divisor_bounds_sum
       (finite rearrangement and nonnegative weighting)
  -> slope_bounds = boundsMu
       |-> dual_lattice_measure
       |    -> dual_polygon_identity
       |         -> trace dual + annihilator + saturation
       |         -> covolume and different/discriminant normalization
       |         -> muMax/muMin reflection
       |-> log_covolume_slope_mu
            -> place_lattice_structure
            -> size_maximal_slope
                 -> finite saturated extremizer + quotient size
```

The only new base-covolume input in the weak second step is `lemmaRb`:

```text
quotient metric at v and star(v)
  -> determinant Cauchy--Schwarz
  -> product formula for the reference Gram determinant
  -> local basis-change/index formula
  -> conjugation permutation of the finite place sum.
```

This order matters.  The product formula is applied to one reference Gram
object before the local index terms are summed.  Estimating the two halves
independently and multiplying later would duplicate the basis-change cost.

## 3. Object and normalization graph

The branch transports one saturated arithmetic object through five forms:

```text
O_K-submodule N <= A
  -> realized integral Euclidean lattice zl(realize b X) N
  -> saturated quotient / orthogonal quotient realization
  -> primitive exterior line and Gram covolume
  -> arithmetic degree and HN slopes
  -> trace-dual annihilator dualLat(A) intersect annO(N).
```

The exact normalization defects are not discarded.  `dual_polygon_identity`
proves that trace duality reflects slopes around

```text
c_K = log 2 - log |disc K| / finrank_Q K,
```

not around zero.  The factor comes from the different ideal, the two real
coordinates of every complex place, and discriminant normalization.  It is
an affine rank term, so shift invariance transports the full HN filtration.

The quotient is constructed by orthogonal projection.  A lifted quotient
basis and a basis of the saturated sublattice differ from the full basis by a
unitriangular transformation, giving an exact block Gram determinant.  This
simultaneously supplies quotient discreteness, rank additivity, degree
additivity and covolume multiplicativity.  Hence saturation is part of the
object definition, not a later cleanup operation.

`Rerealize` supplies the basis/realization invariance principle: a family of
local norm-preserving maps induces an integral-lattice isometry and preserves
covolume, rank, degree, slopes, saturation, quotient slopes, height and size.
An arbitrary integral unimodular map is not enough; its infinite-place metric
must also be controlled.

## 4. Budget graph

The branch has four distinct charges:

| Charge | Provider | Unique charging point |
|---|---|---|
| finite relative index | local basis-change and saturated inclusion | inside `lemmaRb` / divisor place sum |
| infinite Gram loss | determinant Cauchy--Schwarz on quotient metrics | paired `v,star(v)` term |
| field normalization | different/discriminant and complex-place factor two | affine constant `c_K` in dual polygon |
| frame defect | Hilbert--Schmidt/corank estimate | later threshold-distribution layer, not inside base slope identity |

The HN machinery does not pay for every submodule.  It first proves bounded
saturated subobjects form a finite set, attains the maximal slope there, and
then builds the canonical filtration by a finite supremum of the objective

```text
degree - theta * rank.
```

For sharp mean bounds the flow is

```text
extreme slope control
  -> threshold HN subobjects
  -> corank estimate from frame energy
  -> layer-cake integral
  -> mean output slope.
```

Thus one energy budget controls a distribution of bad directions.  There is
no sum of independent worst-case losses over every filtration step.

## 5. Reusable interfaces and paradigms

1. **Saturation-first determinant interface.**  Input an integral lattice, a
   saturated sublattice and compatible place metrics; output an exact quotient
   determinant line, rank/degree additivity and relative-index monotonicity.
2. **Affine-normalized duality.**  Prove the annihilator correspondence and
   covolume identity first; isolate every normalization defect as `c*rank`;
   transport all extrema and polygon prefixes by shift invariance.
3. **Finite certificate for a continuous extremum.**  Minkowski supplies a
   bounded short vector, discreteness gives finitely many saturated choices,
   and quotient induction attains the slope maximum.
4. **Distribution before pointwise control.**  Convert slope thresholds to
   coranks, bound coranks by Hilbert--Schmidt energy, and recover the mean by
   layer cake.
5. **Realization independence.**  Prove an isometric transport contract once,
   then obtain determinant, quotient and filtration invariance functorially.

These interfaces are meaningful outside RH.  They require no theta lift in
their statements; theta and relative trace enter as providers of integral
maps and frame energy.

## 6. Failure certificates

- Raw full-rank matrices are insufficient: a nonprimitive image can hide a
  finite index that later reappears in the product formula.
- Comparing unsaturated submodules breaks exact quotient rank and can charge
  torsion twice.
- Treating trace dual as the ordinary Euclidean dual loses the different and
  discriminant shift.
- Local covolume bounds at `v` and `star(v)` estimated separately do not
  reproduce `lemmaRb`; the paired product-formula cancellation is essential.
- Bounding every HN step by the same worst constant destroys the mean-slope
  gain.  Threshold counts plus layer cake are the active mechanism.
- Integral unimodularity alone does not preserve archimedean covolume or
  operator norm; an isometry or an explicit condition-number budget is needed.

## 7. Applicability boundary

The following part is general:

```text
saturation + quotient realization + determinant line
  + affine-normalized duality + finite HN extremizer
  + threshold/corank/layer-cake averaging.
```

The RH-specific energy sources are the theta/period integral lattices,
totally-complex place pairing, reference Gram product formula, and relative
trace frame estimates.  A transfer to transcendence theory must replace
those sources with an exponential-polynomial certificate lattice and a
genuine finite/infinite product-formula object.  It may reuse the determinant
and slope calculus, but not assume the RH period construction.

For the current Schanuel route, the exact Schur identity in
`T2-T4-SCHUR-COMPLEMENT-BRIDGE.md` is the rank-one shadow of this framework:
the primitive content ratio and minimum-norm leverage are the finite and
infinite parts of one quotient line.  To invoke the II2 methodology, the T2
and T4 endpoints must still be identified in the same integral lattice and
the same archimedean metric; an abstract isomorphism is insufficient.

## 8. Formal and computational tools

- declaration--consumer--supplier tracing for `slope_bounds` and its two
  output rewrites;
- saturation/index and primitive-exterior double certificates;
- exact Gram block and quotient-covolume identities;
- hypothesis-use ledger separating the active slope route from unused
  stronger library branches;
- compiled proof-term reconciliation, still open below shared foundations;
- small exact lattice examples, such as the lattice generated by `e0` and
  `2*e1`, as normalization regression tests.

## 9. Exit criteria

II2 can leave the incomplete queue only after:

1. the active proof-term descendants of the shared product-formula,
   determinant Cauchy--Schwarz, lattice-index, saturation and Euclidean
   covolume foundations are reconciled with this semantic graph;
2. every field/discriminant/place normalization is tied to its actual
   downstream consumer;
3. the II1 divisibility object and II4 frame object are shown to enter the
   same saturated determinant line used by `slope_bounds`;
4. the end-to-end budget confirms that index, Gram and frame losses are each
   charged exactly once.

Until then, the immediate source chain is closed but the seven-item
methodology package and global integration axis remain partial.

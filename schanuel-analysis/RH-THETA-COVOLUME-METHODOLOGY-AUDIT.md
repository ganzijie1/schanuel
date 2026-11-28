# RH theta/covolume iteration methodology audit

## Scope and verdict

This audit isolates the deepest shared methodology in the theta/covolume
branches recorded in `RH-LEAN-TOP-CHAIN.md` and
`RH-LEAN-FINAL-PACKAGE-FIELDS.md`.  It does not enter a Schanuel proof.

The main correction is that the slogan

```text
one theta step adds a fixed local defect while global height adds a constant
```

is not, at the audited level, one theorem with one iterated endofunctor.  The
source closes a more structured mechanism:

```text
finite row/cover chain
  + strict progress and a terminal low-defect case
  + saturated quotient slopes and compatible metrics
  + one normalized error budget shared by all rows
  + exponentially small bad-rank proportion
  -> a uniform covolume-per-rank estimate.
```

There is also a different theta iteration in `EndA`/`EndB`: codimension-two
signature descent, constant-term removal and a strict contraction in
`TwoStep`.  It proves comparison/vanishing, not the arithmetic covolume gain.
These two mechanisms should not be merged into one black box.

## 1. Proof role

The theta side supplies structured comparison maps and local arithmetic
divisibility.  Its comparison endgame removes the two constant-term
components, descends by codimension two, and uses stable-range vanishing,
nonzero doubling factors and uniqueness of the comparison scalar.  In the
anisotropic branch, a hypothetical surviving orthogonal component produces a
cuspidal lower-rank lift and contradicts a separately proved nonvanishing
statement.

The covolume side converts these local and geometric inputs into one global
Arakelov inequality.  `CovolumeBoundOfX` is assembled from eight eventual
conditions:

```text
Gram, recursion, truncation, bad set,
lambda, size, core, low bound.
```

The terminal row uses `LowDefectCondition`.  Every interior row chooses a deep
cover and uses deep goodness, ring comparison, jointly injective descent maps,
cover rank, a minimal generator, flatness and a uniform component lower bound.
Thus the proof role of iteration is not to repeat a raw norm inequality.  It is
to move each nonterminal row to a controlled cover where the same normalized
slope inequality applies, then terminate in a definite base case.

## 2. Reusable mechanism

### 2.1 Exact sufficient package for progress

At the audited granularity, the following conditions are sufficient for the
iteration used in the covolume assembly.

1. **Finite well-founded row chain.**  Every row is terminal or admits a deep
   cover.  The terminal case has a definite low-defect estimate.
2. **Strict interior progress.**  Consecutive weight gaps, strict
   antitonicity and a minimal-level generator prevent a stationary cover.
   `CoverRank` supplies the required rank growth under
   `zed <= min(1/2, b/(PP*kap))`.
3. **Geometric preservation.**  Deep goodness preserves regularity, a
   positive negative-weight rank, finite components and a nonempty good
   component.  Flat degree and total cover degree are identified rather than
   merely bounded abstractly.
4. **Compatible descent.**  A short integral cusp vector and its character
   give a jointly injective family of multiplication maps.  Both lattice
   preservation directions and the summed squared-norm bound are proved.
5. **A terminal-to-interior lower bound.**  Degree, component share, height
   and Hilbert--Samuel estimates enter one finite-component mean-height
   inequality.  Its error is the fixed expression
   `CU = 2*(3*C1+C2+4)`.

These hypotheses are stronger and more accurate than saying only that a
defect increases at each step.

### 2.2 Exact sufficient package for linear or one-time cost

The global cost is not controlled merely because each individual operator is
bounded.  The audit identifies the following sufficient conditions.

1. **Normalize per rank before iterating.**  The quantity propagated is a
   covolume/slope divided by the relevant rank.  Recursion identifies row
   degree with base degree and compares the majorant and Petersson norms on a
   spanning good lattice.
2. **Use the same saturated rational lattice and quotient metric.**  Gram
   determinants and finite lattice indices must describe the same rational
   subspace.  A common integral refinement makes their basis-change factors
   cancel by the product formula.  Without saturation, syzygy directions are
   charged repeatedly.
3. **Pay truncation once.**  The group-algebra cut is an orthogonal idempotent;
   one group-cardinality multiple preserves the integral lattice.  Its cost is
   the single logarithmic cardinality bound, not a new denominator at every
   descendant row.
4. **Share one ambient budget.**  The descent maps satisfy
   `|G|^3 * exp(C*z^9)^2 <= exp(2*b)` using `z^12 <= b`.  The core metric
   distortion is `exp(C*unitE)`, and the flatness correction has the fixed
   constant `11*CA+83`.  All are absorbed into `unitE`, `b` and `kap*PP`, not
   multiplied by the chain length.
5. **Control the bad part by rank proportion.**  The bad lattice has relative
   rank at most `3*exp(-x^(ez/7))`.  Hence

   ```text
   12*exp(-x^(ez/7))*(x^A+x^B+C1+C2+1) <= 1
   ```

   after one common threshold.  This is the precise reason polynomial
   Gram/height losses do not accumulate into the main term.
6. **Take maxima of eventual thresholds.**  Family-level assembly intersects
   the finitely many eventual conditions and takes one maximum threshold.
   Rechoosing thresholds row by row would not establish a uniform result.

Under these conditions, the interior-row estimate has the fixed error
`2*(CF+CU)+9`, and the full lower constant is
`max CD (2*(CF+CU)+9)`.  The final good/bad slope comparison gives

```text
lcv/D <= mainT + (C1+C2+1)*unitE.
```

This is the audited meaning of “linear or once-paid global cost.”  It is an
amortized determinant-line statement, not a pointwise bound on every theta
operator.

### 2.3 The separate theta contraction mechanism

The `EndA`/`EndB` comparison uses another reusable pattern:

```text
remove a constant-term component
  -> descend by a codimension-two tower
  -> compare two successive iterations
  -> obtain a scalar of norm < 1
  -> force the unwanted component to vanish.
```

Its sufficient inputs are the two tower identities, matched Schwartz data,
stable-range vanishing, nonzero factors and uniqueness of the splitting or
comparison scalar.  This is a contraction/uniqueness engine.  It should be
exported separately from the covolume slope engine.

## 3. Failure boundary

The proof fails for several mathematically distinct reasons, and they do not
all imply symmetry.

- If the rational subspace, saturation or metric changes between rows, the
  finite index and Gram basis-change factors no longer cancel.  This is an
  accounting failure, not evidence of extra symmetry.
- If the descent maps are not jointly injective, a common kernel survives.
  It becomes an invariant subobject only after action compatibility is proved;
  it becomes a forbidden symmetry only after irreducibility or a determinant
  nonvanishing theorem excludes it.
- If strict antitonicity, the minimal generator or cover-rank growth fails,
  the row may stagnate.  The audited covolume chain alone does not turn this
  stagnation into an extra endomorphism.
- If the bad-rank proportion is not exponentially small, polynomial height
  losses need not be absorbable.  Again this is a quantitative failure, not a
  rigidity conclusion.
- If a theta comparison component survives, the comparison branch has more
  structure: orthogonality and constant-term identities can create a
  lower-rank cuspidal lift, which is then contradicted by doubling
  nonvanishing.  In base-change branches elsewhere in the RH proof, failure
  can instead produce a quadratic or norm self-twist, excluded by restricted
  irreducibility.  These are genuine “failure becomes symmetry” theorems, but
  they require the respective dichotomy and rigidity inputs and must not be
  attributed to covolume iteration by itself.

Therefore the valid meta-principle is conditional:

```text
failure + equivariance + a classification/uniqueness dichotomy
  -> invariant subobject or extra self-symmetry;

failure without those extra inputs
  -> only an unresolved kernel, stagnation or unpaid metric cost.
```

## 4. Migration asset for the current Schanuel toolchain

This section records only methodology assets; it is not a Schanuel proof.

1. **Filtered defect amplifier contract.**  A candidate operation must expose
   a well-founded filtration, strict progress on every nonterminal grade and a
   terminal estimate.  A numerical observation that a defect usually grows
   is insufficient.
2. **Common determinant-line contract.**  Adjacent windows must use the same
   saturated quotient, compatible integral pivots and compatible Gram metric.
   Only then can a finite Smith cost and an archimedean Gram cost be paid once.
3. **Joint-injectivity certificate.**  A family of low-complexity maps may
   replace one expensive global inverse, provided the common kernel is zero
   and the sum of squared norms, rather than each inverse norm, fits one
   ambient budget.
4. **Bad-rank dilution.**  It is enough for difficult directions to occupy an
   exponentially small rank proportion while their individual height is only
   polynomial.  Small operator norm on the full space is not required.
5. **Conditional rigidity branch.**  If a spill, common kernel or stalled
   grade is to be interpreted as extra symmetry, the toolchain must also
   provide equivariance and a classification/irreducibility theorem.  The
   symmetry conclusion cannot be inferred from rank failure alone.
6. **Two-engine separation.**  Keep contraction/uniqueness arguments separate
   from slope/covolume amortization.  They may meet at a final inequality, but
   their hypotheses and failure modes are different.

For the present T1--T4 organization, the most concrete transfer is an
acceptance test: a proposed iterative selector is mature only when it gives
(i) strict filtered progress or a classified invariant obstruction, (ii) a
single saturated determinant line across all steps, (iii) a summed Gram cost
in one ambient budget, and (iv) a terminal estimate.  This strengthens the
existing three-axis audit without claiming that RH supplies the missing
exponential-algebraic defect source.

## 5. Suggested patch to the main methodology document

Replace the unconditional reading of Sections 9.2 and 13.1 by the following
qualified statement:

> The audited RH source does not package theta iteration as one endofunctor
> satisfying `defect(Fx) >= defect(x)+c` and
> `height(Fx) <= height(x)+C`.  It realizes the same amortized effect through
> a finite well-founded row/cover chain: strict weight/cover progress, a
> terminal low-defect estimate, jointly injective descent maps, one saturated
> determinant line, and an exponentially small bad-rank proportion.  A
> separate codimension-two theta comparison uses strict contraction and
> uniqueness.  Failure yields extra symmetry only when equivariance and an
> independent classification/irreducibility dichotomy are present.

Add this row to the strict RH-to-Schanuel mapping table:

| RH mechanism | Abstract asset | Required current interface | Failure boundary |
|---|---|---|---|
| finite theta/cover descent + covolume-per-rank slope | amortized filtered defect amplification with once-paid determinant-line cost | common saturated quotient, strict grade progress, summed Gram budget, terminal estimate | stagnation or common kernel is not symmetry until equivariance and rigidity classify it |

Finally, mark the old audit item “theta/covolume iteration deepest shared
leaves” as methodologically closed at the orchestration and direct-supplier
level, but not as corpus-wide compiled closure: the imported deepest
geometric/Hodge, Hilbert--Samuel, compactification/nef and common foundation
declarations remain subject to the global reconciliation ledger.

## Sources used

- `RH-LEAN-TOP-CHAIN.md`, especially “Theta/covolume to every character,”
  “Theta comparison,” “Final theta/covolume assembly audit,” and the
  `EndA`/`EndB` closure.
- `RH-LEAN-FINAL-PACKAGE-FIELDS.md`, especially the fitted-function leaves,
  pointwise covolume inequality, cover suppliers and uniform lower bound.
- `RH-PROOF-METHODOLOGY-PARADIGMS-TOOLS.md`, Sections 9, 10, 13 and 14.
- `RH-HEIGHT-TO-EAJLB-AUDIT.md` for the boundary between reusable
  determinant-line infrastructure and the absent anchored transcendence
  input.

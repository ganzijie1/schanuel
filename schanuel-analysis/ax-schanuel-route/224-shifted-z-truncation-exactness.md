# Shifted radial truncation and the fibre-comparison determinant

## 1. A graded truncation lemma

Let

```text
... -> direct_sum_j S(-a_(p,j)) -> ... -> direct_sum_i S(-a_(0,i))
                                                                  (1.1)
```

be an exact graded complex, with homogeneous degree-zero differentials
after the displayed shifts.

### THEOREM 1.1 -- SHIFTED TRUNCATION EXACTNESS

For every integer `T`, the subcomplex obtained by retaining total graded
degrees `n<T` is exact.

### Proof

An exact graded complex is the direct sum of its exact homogeneous-degree
complexes.  The truncation is the direct sum of those complexes with
`n<T`; direct sums of vector-space exact sequences are exact. QED.

If a homogeneous entry of degree `r` is represented after label-operator
substitution by `z^r` times its principal polynomial, the source and target
shifts must therefore be retained.  Replacing every module by the same
quotient `K[z]/(z^T)` and trying to cancel `z^r` is the wrong operation.

## 2. Proper-checkerboard resolutions

For odd `L`, note 217 has generator shifts `L-1` and syzygy shifts `L+1`.
For even `L`, note 216 has the mixed shifts `L-1,L,L+1`.  Formula (1.3) of
note 219 sends an entry of degree `r` to `z^r` times its `GL_2`-transformed
principal entry, so every differential remains degree zero with these
native shifts.

### THEOREM 2.1 -- NO EXTRA FINITE-CUTOFF HOMOLOGY

For the proper-checkerboard second-block comparison, truncation at any
total radial order creates no homology beyond the local Koszul fibres
already present in the model, and those fibres map isomorphically.

### Proof

Before point evaluation, the `GL_2` pullbacks of the Hilbert--Burch
resolutions are exact.  Theorems 1.1 and 3.1 of note 225 prove that the
comparison is an isomorphism on every residue-field Koszul fibre.  Hence
the untruncated graded comparison cone is exact.

Under amplitude-label substitution, radial order is polynomial raising
degree plus the free-module shift.  The finite radial cutoff is therefore
exactly the shifted graded truncation of Theorem 1.1. QED.

The fibre calculation is essential.  Equality of the two local
Tor dimensions `(1,2,1)` does not imply that the comparison map between them
is an isomorphism.  Theorem 3.1 of note 225 supplies the previously missing
normal-map determinant rather than inferring cancellation from dimensions.

Thus Theorem 1.1 removes the secondary truncation concern, while note 225
proves the independent fibre compatibility.

## 3. Actual filtered comparison

Use the finite raising-degree, chart-valuation, and Jordan-degree filtration
of note 87.  Normal-ordering commutators strictly lower it.  By Theorem 2.1,
the associated-graded comparison cone is exact.  The residual frequency
degrees satisfy `L+1+delta_L<B` by notes 219--220, and `q_L^-<2B`, so grid
evaluation is faithful and the two chart summands do not overlap.

### THEOREM 3.1 -- PROPER-RECTANGLE SECOND-BLOCK COMPARISON

The target of note 215 holds for every `L>=3`.  Together with the exact
small cases, this proves missing-edge saturation and single-edge
observability.

### Proof

Theorem 2.1 gives exactness on the first filtered page at the finite cutoff.
The degree and no-overlap bounds exclude the other possible first-page
kernels.  Convergence of the finite filtration gives exactness of the
actual mapping cone.  Apply the duality reduction of note 215 and the
equivalence of note 169. QED.

The point is that degreewise exactness of the correctly shifted complex
handles the top cutoff, but only after the local Tor comparison has been
proved.  Injectivity of multiplication by `z` modulo `z^T` is neither true
nor needed.

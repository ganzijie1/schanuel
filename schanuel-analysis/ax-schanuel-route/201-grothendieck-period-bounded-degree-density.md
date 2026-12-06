# Grothendieck periods: bounded-degree density versus numerical specialization

## 1. Bibliographic correction

`arXiv:2611.01273` is Yuxin Lin, *Artinian reduction applied to the Largest
Intersection Problem*.  It concerns zero-dimensional intersections of projective
hypersurfaces, Hilbert functions, and projective Reed--Muller codes.  It contains
no result on the Grothendieck period conjecture.

The recent paper matching the proposed description is:

- Gregorio Baldi, Gal Binyamini, and David Urbanik, *Algebraic Hodge generic
  points are dense*, `arXiv:2606.08882v3` (22 November 2026).

The relevant functional predecessor is:

- Ben Bakker and Jacob Tsimerman, *Functional Transcendence of Periods and the
  Geometric Andre--Grothendieck Period Conjecture*, `arXiv:2208.05182v2`.

## 2. What the 2026 paper actually proves

### THEOREM (algebraic Hodge-generic density)

For a quasi-projective family `f:X -> S` over a number field and the geometric
variation `V=R^j f_* Q`, the algebraic points of `S` whose Mumford--Tate group is
the generic Mumford--Tate group are analytically dense in `S(C)`.  The paper also
proves a bounded-degree version and density-one statements on suitable rational
curves.

### THEOREM (period relations of fixed degree)

Fix `delta >= 1`.  For the varying Betti--de Rham period matrix `P(s)`, algebraic
parameters `s` for which `P(s)` has no exceptional algebraic relation of degree
at most `delta` are analytically dense.  Under the large-monodromy/absolute-Hodge
condition

```text
M' = G' = G'_abs,
```

this says that the Grothendieck period conjecture holds *up to degree delta* on
an analytically dense set of fibres.  It does not produce one fibre on which this
holds simultaneously for every `delta`.

For the family

```text
C_t : y^2 = f(x)(x-t),
```

with `f` square-free of degree `2g`, the set of positive integers `t` for which
the degree-`delta` period statement holds has natural density one.

### BOUNDARY

This is not a proof of the numerical Grothendieck period conjecture.  The paper
explicitly notes that a constant family gives no information about the periods
of its fixed fibre.  The quantifiers are

```text
for every fixed delta, there is a dense set S_delta,
```

not

```text
there is one s lying in every S_delta.
```

The latter intersection is exactly where an unbounded-degree numerical period
conjecture would reappear.

## 3. The proof mechanism

Let `L` be the G-operator attached to the Gauss--Manin connection, of rank `n`,
and let `P(s)` be a fundamental period matrix.  The core Theorem 4.2 proves that,
for each fixed `delta`, parameters near infinity without non-trivial relations of
degree at most `delta` occur in every sufficiently long structured block.

The proof has five steps.

1. **Regular-singular arithmetic input.**  Andre's theorem makes a differential
   operator of geometric origin a G-operator.  Its local solutions have rational
   exponents and bounded powers of logarithms.  Tensoring with the logarithm
   operator packages all log coefficients into another G-operator.

2. **Shifted self-product.**  Choose `N=n^2+2` maps

   ```text
   a_j(s) = s/(1+jDs),       j=0,...,n^2+1.
   ```

   The integer `D` is selected so that the associated rational curve in
   `(P^1)^N` has full product monodromy.  At `s=1/t`, these are precisely the
   shifted points `1/(t+jD)`.

3. **Codimension amplification.**  Suppose all `N` specialized period matrices
   have an exceptional relation of degree at most `delta`.  Pull the relations
   to the product of solution torsors.  They cut in codimension `N`.  Eliminating
   the fixed comparison matrix `Q`, which has `n^2` coordinates, loses at most
   `n^2` dimensions, leaving codimension at least two.

4. **Return to genuine G-functions.**  The authors form a log-free vector `H`
   of G-functions.  The map from the enlarged solution torsor to the Zariski
   closure of `H` loses at most one dimension.  Thus the codimension-two locus
   still yields a non-trivial polynomial relation on `H(1/t)`.  Elimination
   theory keeps its degree bounded by a constant `rho(delta)` independent of
   `t`.

5. **Height contradiction.**  The Bombieri--Andre theorem says that a non-trivial
   relation of fixed degree at a sufficiently small rational argument must have
   bounded height.  But `s=1/t` is exponentially small in its logarithmic height
   `h(s)=log t`.  For all sufficiently large `t`, the constructed relation is
   impossible.  Hence at least one of the `n^2+2` shifted points is good.  Using
   `n^2+nu+1` shifts gives at least `nu` good points and yields density one.

The decisive numerical ledger is therefore

```text
N relations - n^2 comparison parameters - 1 projection loss >= 1.
```

## 4. Relation to Bakker--Tsimerman

Bakker--Tsimerman prove an Ax--Schanuel theorem for the flat leaf in the period
torsor of an admissible variation of mixed Hodge structures.  If an algebraic
subvariety meets the leaf in larger-than-expected dimension, its projection lies
in a proper weak Mumford--Tate subvariety.  They use this to prove the geometric
(function-field) Andre--Grothendieck period conjecture.

That theorem is functional: its transcendence comes from functions on the base.
It does not specialize automatically to a prescribed algebraic point.  The 2026
paper adds an arithmetic specialization mechanism, but only for bounded-degree
relations and only in moving G-operator families.

For multiplicatively independent `alpha_1,...,alpha_n`, the numerical Andre--
Grothendieck conjecture applied to the relative cohomology of

```text
(G_m, {1,alpha_1,...,alpha_n})
```

would imply

```text
trdeg_Q Q(alpha_i, log alpha_i : 1<=i<=n) >= n,
```

which is Schanuel's conjecture in multiplicative form.  Bakker--Tsimerman prove
the function-field analogue, not this numerical statement.

## 5. Direct consequence for products of logarithms

The appendix of the 2026 paper applies Bombieri--Andre directly to

```text
G_j(z)=log(1+jz),       1<=j<=k.
```

For every fixed `delta,k`, all sufficiently large integers `t` have the property
that

```text
log((t+1)/t), ..., log((t+k)/t)
```

satisfy no non-zero rational polynomial relation of degree at most `delta`.
Taking `k=2` and `delta=2` proves, effectively in principle, that for all
sufficiently large `t`,

```text
log((t+1)/t) * log((t+2)/t)
```

is irrational (indeed it satisfies no rational quadratic relation of any form).

### BARRIER for `log 2 log 3`

The desired pair is the same specialization at `t=1`.  The proof needs `1/t`
to lie very deep inside a convergence disk and to be tiny relative to its height.
At `t=1` neither source of gain exists; `z=1` is even outside the convergence
disk at the origin for `log(1+2z)`, whose nearest singularity is `z=-1/2`.
Re-centering does not
create the missing height.  Thus the theorem supplies nearby infinite families,
not `log 2 log 3` itself.

Classical Grothendieck period conjecture for the motive associated to
`(G_m,{1,2,3})` would imply the algebraic independence of `2*pi*i`, `log 2`, and
`log 3`, hence much more than irrationality of their product.  That case remains
open.

## 6. Consequences for the present Schanuel route

### USEFUL TRANSFER

The paper validates the architecture already used here:

- self-products or multiple centres amplify separate bad relations;
- a dimension surplus must survive elimination of a fixed comparison object;
- a bounded-degree global relation is the bridge from geometry to arithmetic;
- an arithmetic small-value theorem closes the final specialization step.

In particular, its `n^2+2` construction is a clean model for the multicentre
surplus ledgers in notes 43, 177--182, and its codimension calculation is the
period-theoretic analogue of the exceptional-intersection target in note 71.

### NON-TRANSFER

The arithmetic theorem is special to G-functions/G-operators.  The exponential
function is an E-function with an irregular singularity at infinity; arbitrary
Schanuel tuples are not periods of a fixed number-field variety.  Even the paper
stresses that `e` is conjecturally not a period.  Consequently this machinery
does not directly address `pi+e`, and it reaches arbitrary exponential tuples
only after assuming the numerical Andre--Grothendieck conjecture, which already
contains Schanuel.

### NEXT TARGET

The transferable lemma worth isolating is an abstract **bounded-degree
multicentre specialization principle**:

```text
full product monodromy
+ N independent exceptional relations
+ bounded-degree elimination with N-r-1>0
+ a small-value theorem for the resulting function class
=> bounded-degree good specializations of density one.
```

For the current exponential route, the missing replacement for Bombieri--Andre
is still a quantitative small-value theorem that applies to the pointed
exponential auxiliary after the terminal missing-edge saturation.  The period
paper confirms the geometry of this bridge; it does not supply that arithmetic
input for E-functions.

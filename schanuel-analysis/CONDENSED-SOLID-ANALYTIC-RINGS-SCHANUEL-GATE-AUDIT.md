# Condensed/solid/analytic-ring audit for the current Schanuel gate

Date: 2026-11-28

Objects in scope:

* the exact integral jet kernel `F_N=ker(J_N: E_N -> Q_N)`;
* the inverse tower of mod-`2^n` lifts and its Bockstein obstructions;
* the Archimedean Roy observation norm;
* a prescribed affine mod-2 coset in `F_N`;
* possible prismatic, perfectoid, or Fargues--Fontaine enhancements.

The question is not whether these objects can be rewritten in a modern category.
It is whether the rewrite supplies a new quantitative bound for the last
successive minimum/all quotient slopes and hence a short marked representative.

## 1. Primary sources and their actual scope

* P. Scholze (all results joint with D. Clausen),
  [*Lectures on Condensed Mathematics*](https://people.mpim-bonn.mpg.de/scholze/Condensed.pdf),
  updated stable notes, 2026.  Proposition 1.7 gives the fully faithful condensed
  realization on compactly generated spaces; Lecture V develops solid abelian
  groups and their derived category.
* D. Clausen and P. Scholze,
  [*Lectures on Analytic Geometry*](https://people.mpim-bonn.mpg.de/scholze/Analytic.pdf),
  updated notes, 2026.  These develop analytic rings and complete module
  categories, and embed Banach/Huber settings into them.
* B. Bhatt and P. Scholze,
  [*Prisms and Prismatic Cohomology*](https://annals.math.princeton.edu/2022/196-3/p05),
  Ann. of Math. 196 (2022), 1135--1275.  The input is a p-adic formal scheme or
  ring equipped with prismatic/delta structure; the output compares integral
  p-adic cohomology theories.
* W. Banaszczyk,
  [*New bounds in some transference theorems in the geometry of numbers*](https://doi.org/10.1007/BF01445125),
  Math. Ann. 296 (1993), 625--635.  This is the relevant benchmark: marked
  Archimedean coverage needs a lower bound for a shortest dual vector, or an
  upper bound for the last primal minimum.
* L. Fargues and P. Scholze,
  [*Geometrization of the local Langlands correspondence*](https://arxiv.org/abs/2102.13459),
  especially the Fargues--Fontaine curve and its vector-bundle slope formalism.

## 2. A legitimate condensed/solid model

Put the finite free jet map into the perfect complex

```text
C_N = [ E_N --J_N--> Q_N ]
```

in degrees `0,1`.  Its integral kernel is `H^0(C_N)=F_N`; its cokernel is
`H^1(C_N)`.  Regard the finite free groups as discrete condensed abelian groups,
or solidify.  For these finite objects this is a faithful enhancement, not a
change of algebraic content.

The derived 2-adic completion is

```text
L Lambda_2(C_N)
  = R lim_n (C_N tensor^L Z/2^n)
  = [ E_N tensor Z_2 --J_N--> Q_N tensor Z_2 ].       (2.1)
```

The last equality holds because `E_N,Q_N` are finite free, their mod-`2^n`
towers have surjective transition maps, and ordinary completion is exact on
finitely generated modules over `Z` in this setting.

This is a useful clean container for:

* the `2`-primary part of `coker(J_N)`;
* connecting/Bockstein maps from the cone of multiplication by `2^n`;
* compatible systems of local solutions;
* comparison of the integral, real, and 2-adic realizations of the same map.

It does not manufacture a new lift or a new norm estimate.

## 3. What `lim^1=0` does and does not say

For each fixed `n`, all relevant groups are finite.  Hence any inverse system of
their images is Mittag--Leffler, and its `lim^1` vanishes.  At the complex level,
the finite-free towers in (2.1) are already degreewise surjective.

But this does **not** say that every class at level one extends to a compatible
tower.  The map

```text
lim_n S_n -> S_1,
S_n = {x mod 2^n : J_N x = 0 mod 2^n},               (3.1)
```

need not be onto.  Example: for `J=[2]`, `S_1={0,1}`, while the image in `S_1`
of every `S_n`, `n>=2`, is `{0}`.  The marked class `1` dies at the first
Bockstein even though the inverse system is Mittag--Leffler and `lim^1=0`.

Thus condensed derived limits correctly record the distinction, but they do not
remove the same-map Bockstein obstruction.  In the present finite setting Smith
normal form already computes the complete obstruction more explicitly.

Verdict:

```text
CONDENSED_DERIVED_LIMIT_ORGANIZES_BOCKSTEIN_TOWER: TRUE
LIM1_VANISHING_IMPLIES_MARKED_LIFT_EXISTS:         FALSE
NEW_LOCAL_EXISTENCE_THEOREM_OBTAINED:              FALSE
```

## 4. Archimedean Roy norm and closed image

After tensoring with `R`, the observation map and kernel are finite-dimensional
normed spaces.  They can be regarded as condensed `R`-vector spaces, Banach
objects, or modules over a suitable analytic ring.  This makes completed tensor
products and exactness topologically well behaved.

However:

1. every linear image between finite-dimensional real normed spaces is already
   closed;
2. a categorical closed-image theorem gives no lower bound for the least
   singular value;
3. exactness is unchanged when a matrix entry is replaced by an arbitrarily
   large integer `H`, while the norm of an inverse/right inverse can grow like
   `H^T`;
4. the Roy norm is a specific convex-body norm.  Its last successive minimum is
   arithmetic information about `F_N` inside that body, not a formal consequence
   of completeness.

Therefore condensed functional analysis may become useful for genuinely
infinite-dimensional limit objects, but at each finite `N` the desired closedness
is automatic and quantitatively empty.

Verdict:

```text
ARCHIMEDEAN_REALIZATION_EXISTS_IN_ANALYTIC_MODULES: TRUE
CLOSED_IMAGE_IS_NEW_AT_FINITE_N:                    FALSE
CLOSED_IMAGE_GIVES_ALL_QUOTIENT_SLOPE:              FALSE
CLOSED_IMAGE_GIVES_HEIGHT_BOUND:                    FALSE
```

## 5. The marked affine coset

Let `g` be a mod-2 class.  The marked set is a torsor

```text
X_g = F_N cap (g+2E_N),
```

when nonempty.  In condensed/solid language it remains a torsor under `2F_N`,
not a submodule.  Exactness of modules only decides its class in the appropriate
`Ext^1`/cokernel or its local nonemptiness.  Choosing a point of small Roy norm is
an inhomogeneous closest-vector problem.

A categorical equivalence cannot supply the missing metric selection.  The
chain example

```text
H x_i - x_(i+1)=0,  1<=i<=T,  H odd,
```

with the first `T+1` coordinates prescribed odd, is an exact sequence of finite
free solid modules and has closed real image.  Nevertheless every marked vector
has sup norm at least `H^T`, while extra free columns give homogeneous kernel
vectors of norm one.  The condensed and solid realizations preserve this
counterexample exactly.

Hence any positive theorem must add a quantitative hypothesis, for example

```text
lambda_d(K_N,F_N) <= 1/(C d),
```

or a matching polar lower bound.  Neither follows from solid exactness.

## 6. Can analytic rings produce an all-quotient slope formalism?

One can formally attach filtrations or define determinant lines and derived
exterior powers of `C_N`.  One can also package the real norm and the 2-adic
lattice as two realizations of a single object.  This is potentially good
bookkeeping for an Arakelov-style theory.

But an all-quotient lower-slope theorem would require, for every quotient of the
literal kernel, a numerical degree inequality.  Analytic-ring axioms specify
which modules are complete and how tensor products behave; they do not give such
degrees or inequalities.  Any degree assigned from the Roy norm and integral
lattice simply reintroduces the original geometry-of-numbers problem.

Potentially useful new framework, if developed:

```text
an Arakelov-solid object
  = (perfect integral complex,
     2-adic derived completion with Bockstein filtration,
     real analytic realization with Roy unit ball,
     numerical degree on every subquotient).
```

The first three entries can be packaged now.  The fourth is precisely the hard
new theorem, not an output of Clausen--Scholze theory.

## 7. Prismatic and perfectoid audit

Prismatic cohomology requires a geometric/algebraic source carrying delta/Frobenius
structure, normally a p-adic formal scheme and a prism.  A bare integer matrix of
jet evaluations has no canonical prism, Frobenius, Nygaard filtration, or
comparison isomorphism.  Declaring its 2-adic completion to be a module over
`Z_2` is not a prismatic realization.

If a future construction realizes `J_N` as a map in the cohomology of a genuine
2-adic formal geometric object, prismatic methods could prove:

* integral comparison and torsion control;
* degeneration or strictness of natural filtrations;
* Frobenius divisibility constraints on the local Bockstein tower.

Even then these are non-Archimedean statements.  A separate comparison to the
Roy norm with explicit constants would still be needed for `log height < N`.

Perfectoid almost purity likewise controls ramification/cohomology after a
perfectoid cover.  It does not turn an almost integral local lift into a small
ordinary integer representative; killing an element by an almost ideal is not a
quantitative Archimedean bound.

## 8. Fargues--Fontaine slope audit

Fargues--Fontaine Harder--Narasimhan slopes are powerful when the input is an
isocrystal, a p-adic Galois representation, or a modification of vector bundles
on the curve.  The current `F_N` has no canonical Frobenius-semilinear isocrystal
structure and no functor to such a vector bundle.

Even if one were invented, Fargues--Fontaine slopes measure p-adic Frobenius
growth.  They are not the Arakelov/Roy slopes controlling Euclidean coefficient
height.  A theorem identifying the two slope polygons with explicit error would
be a major new comparison theorem.  Without it, using the word "slope" on both
sides is only an analogy.

```text
PRISMATIC_TOOL_APPLIES_TO_BARE_JET_MATRIX:          FALSE
PERFECTOID_ALMOST_PURITY_GIVES_MARKED_INTEGER_POINT: FALSE
FARGUES_FONTAINE_SLOPE_EQUALS_ROY_SLOPE:             FALSE
```

## 9. Precise net assessment

| Desired output | Condensed/solid contribution | Status |
|---|---|---|
| Exact sequence for `F_N` | faithful categorical packaging | structural restatement |
| Derived 2-completion | clean model (2.1) | useful bookkeeping |
| Bockstein inverse tower | connecting maps and compatible limit | useful bookkeeping |
| `lim^1` vanishing | automatic finite/ML fact | no marked lift |
| Closed real image | available, but already finite-dimensional | no gain |
| All-quotient Roy slope | no supplied numerical degree inequality | open |
| Short marked affine representative | torsor remains a CVP | open |
| `log height < N` | no effective constant or exponent produced | not obtained |

The strongest defensible next lemma remains external to condensed mathematics:
prove a uniform all-quotient slope estimate for the actual metrized kernel, or a
polar lower bound for its dual.  Condensed/solid language may organize its local
and Archimedean realizations and prevent completion mistakes, but it does not
currently prove that estimate.

```text
CONDENSED_SOLID_SUPPLIES_NEW_EFFECTIVE_HEIGHT_GAIN: FALSE
CONDENSED_SOLID_CAN_ORGANIZE_LOCAL_GLOBAL_DATA:      TRUE
CURRENT_MARKED_COSET_GATE_CLOSED:                    FALSE
SCHANUEL_PROVED:                                     FALSE
```

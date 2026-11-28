# Langlands and arithmetic-geometry audit for the marked affine minimum

Date: 2026-11-28

## 0. Scope and verdict

Fix the integral Hermite--Pade jet map and its saturated kernel

```text
J_T:E=Z^D -> Z^T,        F=ker J_T,       rank F=d.   (0.1)
```

For a marked class `g in F/2F` and a symmetric Archimedean Roy body `K`,
the present gate is the affine minimum

```text
mu_mark(K,F,g)=min{||x||_K:x in F, x=g mod 2F}.      (0.2)
```

The desired statement is `mu_mark<=1/C` for the declared polynomial shrink
`C` (or the analogous mod-16 constant).  No surveyed Langlands,
`p`-adic-Hodge, Iwasawa, trace-formula, or unlikely-intersection theorem
directly proves this statement for the current matrix.

The useful division of labor is precise:

* adelic Siegel lemmas and Arakelov slopes can potentially bound the **last
  homogeneous minimum** of the actual metrized kernel;
* a Rubinstein-style same-map local valuation chain can decide the
  **Bockstein lift** prime by prime;
* neither piece alone gives the marked affine short vector;
* `p`-adic Hodge, Iwasawa, and Langlands machinery become applicable only
  after a geometric, tower, or automorphic realization of this same `J_T`
  has been constructed;
* Ax--Schanuel/unlikely-intersection theorems control functional or geometric
  exceptional loci, not an effective integral affine minimum at a fixed
  point.

The strongest immediately provable synthesis is:

```text
same-map local Bockstein vanishing
 + lambda_d(K,F)<=1/(C d)
 => mu_mark(K,F,g)<=1/C.                              (0.3)
```

This is a correct next lemma, but its last-minimum hypothesis is not currently
supplied by an external theorem on the actual Roy metric.

```text
ADELIC_SIEGEL_DIRECTLY_PROVES_MARKED_AFFINE_MINIMUM:  FALSE
ADELIC_SIEGEL_CAN_SUPPLY_HOMOGENEOUS_MINIMA:          TRUE
ARAKELOV_ALL_QUOTIENT_SLOPES_POTENTIALLY_RELEVANT:    TRUE
SAME_MAP_BOCKSTEIN_LOCAL_GLOBAL_TEST:                 PROVED
LOCAL_VALUATIONS_ALONE_CONTROL_ARCHIMEDEAN_KAPPA:     FALSE
PADIC_HODGE_APPLIES_TO_BARE_JET_MATRIX:               FALSE
IWASAWA_APPLIES_WITHOUT_COMPATIBLE_TOWER_COMPLEX:     FALSE
AUTOMORPHIC_TRACE_FORMULA_COUNTS_MARKED_KERNEL_COSETS: FALSE
AX_SCHANUEL_GIVES_EFFECTIVE_MARKED_HEIGHT:            FALSE
MARKED_LAST_MINIMUM_SYNTHESIS_LEMMA:                  PROVED
CURRENT_MU_MARK_BOUND:                                OPEN
SCHANUEL_PROVED:                                      FALSE
```

## 1. Directly applicable arithmetic geometry

### 1.1 Adelic Siegel lemmas

Bombieri--Vaaler prove height bounds for nonzero solutions of homogeneous
linear equations using adelic geometry of numbers.  Gaudron develops
generalized adelic Siegel lemmas, including small vectors avoiding a finite
union of prescribed vector subspaces.  These results are genuinely relevant
to

```text
find 0!=x in ker J_T with controlled adelic height.   (1.1)
```

Primary sources:

* [Bombieri--Vaaler, *On Siegel's lemma*, Invent. Math. 73 (1983)](https://eudml.org/doc/143052).
* [Gaudron, *Geometrie des nombres adelique et lemmes de Siegel generalises*](https://lmbp.uca.fr/~gaudron/art8.pdf).

They do not directly solve (0.2).  The set `g+2F` is an affine lattice
coset, not a vector subspace and not the complement of finitely many vector
subspaces.  Homogenizing the affine equations introduces the height of an
augmented system; it does not force the homogenizing coordinate to equal
one, nor does it supply the required covering radius.

This limitation is exact.  A body can contain a rational basis of `F` while
missing one parity class by a factor `d/2`.  Thus even a full homogeneous
Siegel basis must be supplemented by a last-minimum/covering statement at
the required scale.

### 1.2 Arakelov slopes

Slope inequalities package all-place norms of one rational map and can
bound heights of subspaces, quotients, and determinant lines.  They are the
right language for preventing the Archimedean Roy norm and finite Smith
indices from being charged on different objects.  They can help only after
one equips the literal exact sequence

```text
0 -> F -> E -> im J_T -> 0                           (1.2)
```

with the actual Roy norm at infinity and the actual integral norms at every
finite place.

An average slope or determinant degree is insufficient: `mu_mark` is
sensitive to the worst thin quotient direction.  A useful slope supplier
must control the minimal slope, equivalently every nonzero quotient (up to
the comparison constants between slopes and successive minima).  Gaudron's
adelic geometry supplies the appropriate homogeneous comparison framework;
it does not compute those quotient slopes for the present observation
matrix.

Therefore the callable target is not merely "apply Arakelov theory", but

```text
ActualKernelAllQuotientSlope:
  one adelic normed lattice F_N from the literal J_T and Roy rows;
  a lower bound for every quotient slope strong enough to imply
  lambda_d(K_N,F_N)<=1/(C_N d_N).                     (1.3)
```

No current report proves (1.3).

## 2. Rubinstein-style local valuation chain

The local method is useful only when every valuation belongs to the same
integer map.  Suppose `g_0 in E` obeys `J_Tg_0=0 mod q` and put

```text
beta_q(g_0)=[J_Tg_0/q] in C_T=coker J_T.             (2.1)
```

Because `J_T` has full row rank in the active range, `C_T` is finite.  Its
canonical primary decomposition gives the exact lemma

```text
beta_q(g_0)=0 in C_T
 iff beta_q(g_0)=0 in (C_T)_(p) for every p|#C_T.     (2.2)
```

Equivalently, it is enough to check primes dividing the top determinantal
divisor of `J_T`.  This is the legitimate Rubinstein-style chain: local
valuation/Smith computations on one map assemble into a global lift because
finite abelian groups are the direct sum of their primary parts.

Equation (2.2) decides whether the marked cylinder meets the exact kernel.
It says nothing about whether the lift is Roy-small.  Multiplying the
Archimedean observation rows by an arbitrary positive scalar leaves every
finite cokernel and every local Bockstein class unchanged while changing
`mu_mark` by the reciprocal scalar.  Hence no finite-place valuation chain
alone can bound (0.2).

This separates the two valid ownership fields:

```text
finite same-map chain: beta_q=0 and exact denominators;
Archimedean slope/minimum: size of the resulting affine kernel coset.    (2.3)
```

An adelic proof must join them on (1.2), not cite them independently.

## 3. `p`-adic Hodge theory

Bhatt--Morrow--Scholze construct integral comparison cohomology for proper
smooth formal schemes and compare etale, crystalline, and de Rham
cohomologies:

* [Bhatt--Morrow--Scholze, *Integral p-adic Hodge theory*](https://arxiv.org/abs/1602.03148).

Fargues--Fontaine slope theory similarly classifies vector bundles attached
to isocrystals or suitable `p`-adic representations.  These theories can
transport torsion and slopes when a geometric/Galois cohomology object is
already present.

The present `J_T` is a confluent exponential-jet matrix on a coefficient
lattice.  No proper smooth scheme, Galois representation, Breuil--Kisin
module, prismatic complex, or comparison map realizing (1.2) has been
constructed.  Therefore integral `p`-adic Hodge comparison is not directly
applicable.  Treating the factorial divisibility in `J_T` as a Nygaard or
Hodge filtration without such a realization is a type error.

A valid future entry theorem would be:

```text
GeometricRealizationOfJT:
  a perfect geometric cohomology complex C;
  an integral based identification of its relevant differential with J_T;
  compatibility of the marked Bockstein class;
  comparison of its Archimedean/de Rham norm with the literal Roy norm;
  all comparison denominators below the active budget.                 (3.1)
```

Only after (3.1) could integral `p`-adic Hodge theory contribute to (2.2)
or to an all-place slope inequality.

## 4. Iwasawa deformation

Venjakob's characteristic elements live in localized `K_1` of an Iwasawa
algebra and interpolate Euler-characteristic data for suitable torsion
Iwasawa modules:

* [Venjakob, *Characteristic elements in noncommutative Iwasawa theory*](https://arxiv.org/abs/math/0311446).

This suggests a useful organizational analogy for the nested jet depths:
one characteristic element could encode valuations across a compatible
tower.  But an Iwasawa theorem requires a compact `p`-adic Lie tower, a
finitely generated torsion module or perfect complex over its Iwasawa
algebra, specialization maps, and control theorems.  The varying rectangular
matrices `J_T` have not been assembled into such an object.

Even a successful Iwasawa realization would primarily organize the finite
part of (2.3).  Its characteristic power series would not automatically
control the real observation norm or the affine covering radius.  The exact
next interface is therefore

```text
IwasawaJTControl:
  one perfect Lambda_Iw-complex specializing to the literal J_T;
  the marked Bockstein class as one compatible cohomology class;
  a control theorem for its p-primary annihilator;
  a separate comparison to the Archimedean Roy metric.                 (4.1)
```

Without (4.1), Iwasawa terminology supplies no theorem about `mu_mark`.

## 5. Langlands and automorphic trace formulae

Arthur's invariant trace formula equates geometric orbital distributions
and spectral automorphic distributions for reductive groups and compactly
supported test functions:

* [Arthur, *The trace formula in invariant form*](https://www.claymath.org/library/cw/arthur/pdf/10.pdf).

Fargues--Scholze geometrize local Langlands on the Fargues--Fontaine curve,
constructing sheaf categories on `Bun_G`, spectral actions, and parameters
for representations:

* [Fargues--Scholze, *Geometrization of the local Langlands correspondence*](https://arxiv.org/abs/2102.13459).

Neither theorem counts points of `g+2F` in an anisotropic coefficient body.
There is no reductive group, automorphic representation, orbital integral,
Hecke test function, or trace identity whose geometric side has been proved
to equal the marked Hermite--Pade count.  The congruence class is additive
coefficient data; strong approximation for an unrelated reductive group
does not imply additive affine coverage in `F`.

The minimum valid Langlands entry record would require a functorial
realization of (1.2), identification of the marked class with a Hecke or
Galois datum, and a trace formula whose local test functions encode the
literal Roy inequalities.  No such record exists.  At present the trace
formula route is **analogy only**, not a callable supplier.

## 6. Unlikely intersections and Ax--Schanuel

Bakker--Tsimerman prove Ax--Schanuel for pure polarized integral variations;
Gao--Klingler prove it for admissible mixed variations:

* [Bakker--Tsimerman, *The Ax--Schanuel conjecture for variations of Hodge structures*](https://arxiv.org/abs/1712.05088).
* [Gao--Klingler, *The Ax--Schanuel conjecture for variations of mixed Hodge structures*](https://arxiv.org/abs/2101.10938).

These theorems bound dimensions/codimensions of atypical intersections for
period maps.  They do not give an effective lower bound for a fixed
transcendental evaluation, an integral Smith lift, a closest vector in a
specified parity coset, or a height bound uniform in the moving dimensions
`A,B,T`.

They could become relevant after a genuine variation-of-Hodge-structure
realization of the observation family: then they might prove a determinant
is not identically zero outside a weakly special locus.  They still would
not by themselves turn nonidentity into the quantitative inequality (0.2).
For the present gate they are **conditional exceptional-locus tools**, not
affine-minimum tools.

## 7. Proved next lemma

The external theories can be given a precise target via the following
elementary synthesis.

> **Marked affine last-minimum lemma.**  Let `F` be a rank-`d` lattice and
> `K` a closed symmetric convex body.  Let `C>=1`.  If
> ```text
> lambda_d(K,F)<=1/(C d),                             (7.1)
> ```
> then every class in `F/2F` has a representative in `K/C`.  In particular
> `mu_mark(K,F,g)<=1/C` for every marked `g`.

Indeed, Jarnik's inequality gives

```text
mu(K,F)<=1/2 sum_i lambda_i(K,F)
         <=d lambda_d(K,F)/2<=1/(2C).                (7.2)
```

Scaling the lattice gives `mu(K,2F)=2mu(K,F)<=1/C`.
Covering a representative of each parity class by `2F+(K/C)` proves the
claim.

Combine this with (2.2): if an ambient marked residue first passes every
primary Bockstein test, it defines `g in F/2F`; if an actual adelic slope
argument then proves (7.1) for the same metrized `F`, the desired marked
short vector follows.  This is the exact division of labor promised in
(0.3).

For mod 16 the identical argument requires

```text
lambda_d(K,F)<=1/(8 C d),                             (7.3)
```

because `mu(K,16F)=16mu(K,F)`.  A target-specific argument can be cheaper,
but it must estimate the affine minimum itself.

## 8. Research priority

1. Compute the primary Bockstein class of one active growing-`W` marked
   residue using the literal Smith data of `J_T`; this is the part for which
   a Rubinstein-style valuation ledger is immediately legitimate.
2. Put the actual coefficient and halo norms on the same saturated kernel
   and seek a bound for its minimal quotient slope strong enough for (7.1)
   or (7.3).  Average determinant slope is not enough.
3. Attempt an Iwasawa or geometric realization only if it emits the exact
   comparison records (3.1) or (4.1).  Otherwise direct Smith calculations
   are stronger and better typed.
4. Do not invoke automorphic trace formulae or Ax--Schanuel at this gate
   until a functorial realization and a quantitative height comparison have
   been constructed.

The audit does not prove the required slope bound, `mu_mark`, or Schanuel's
conjecture.

## 9. Reproduction

Run

```powershell
python computations/check_langlands_arithmetic_geometry_mu_mark_audit.py
```

The checker verifies the marked last-minimum lemma on exact finite models,
the primary local-global decomposition used by the Bockstein chain, a model
showing homogeneous short vectors can miss a marked parity coset, the
mod-2/mod-16 constants, and the report's classification markers and primary
source links.

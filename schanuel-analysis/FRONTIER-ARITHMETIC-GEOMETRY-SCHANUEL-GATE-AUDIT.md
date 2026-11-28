# Frontier arithmetic geometry audit for the primitive exterior gate

Date: 2026-11-28

## 0. The only target audited here

Let

```text
L=ker(J_T) intersect Z^D,       F=L tensor R,
d=rank(L),                     Pi_F:R^D -> F.
```

For every primitive rank-`q` class
`Y=(y_1,...,y_q)` in the dual quotient
`Z^D/(row_Q(J_T) intersect Z^D)`, the missing theorem is

```text
|| wedge^q(Pi_F Y) ||
  >= covol(L)^(-q/d) exp(-q epsilon_N),             (P)
epsilon_N=o(N),
1<=q<=Q_N=N^(17/10+o(1)).
```

The norm in `(P)` is the actual Roy coefficient Euclidean norm and the
integral classes are those of the literal saturated jet lattice.  Since

```text
||wedge^q(Pi_FY)||^2=det(Y^t Pi_F Y),               (0.1)
Pi_F=I-J_T^t(J_TJ_T^t)^(-1)J_T,                    (0.2)
```

this is simultaneously a primitive Pluecker anti-concentration theorem, a
low/middle-rank quotient-slope theorem, and an arithmetic Christoffel-kernel
lower bound.  Real singular-value estimates, determinant averages, or existence
of one short section have the wrong quantifier.

Classifications:

* **DIRECT**: the theorem applies to the literal normed lattice, but may only
  reformulate `(P)`;
* **CONDITIONAL_INTERFACE**: it could prove `(P)` after a precisely stated new
  comparison or uniformity theorem;
* **DOWNSTREAM**: useful only after `(P)` or the final product-formula gate;
* **NO_DIRECT_INEQUALITY**: no theorem in the family gives a lower bound with
  the objects and quantifiers of `(P)`.

## 1. Focused verdict

| Tool or theorem family | Class | Exact usable statement | Hypothesis or conclusion mismatch with `(P)` |
|---|---|---|---|
| Gaudron adelic vector-bundle slopes | **DIRECT** | The literal finite-place lattices and Roy norm define an adelic vector bundle; quotient slopes and adelic successive minima are legitimate, and slope inequalities transfer estimates through an actual morphism of controlled height. | The formalism does not lower-bound `mu_min(L)` from its average slope.  The available injective observation map has supercritical height; divided-derivative scalar rescaling gives no adelic discount by the product formula. |
| Bost theta invariants | **DIRECT** reduction | If `Q` is a metric quotient of `L`, then `Q^dual` embeds isometrically in `L^dual`; positivity and Poisson give `covol(Q)<=s^q theta(sL^dual)`. | One full-dual theta estimate therefore covers every quotient.  The remaining input is not quotient-uniformity but a jet-specific bound `log theta(sL^dual)=o(N)` at mean scale. |
| Banaszczyk transference / theta method | **DIRECT** benchmark | Relates primal covering/successive minima to shortest vectors in the dual, up to dimension factors. | To use it one must already prove a lower bound for every relevant dual primitive direction or a last-minimum bound.  That polar estimate is equivalent in strength to the missing rank-one part of `(P)` and does not yield all exterior ranks automatically. |
| Sectional capacity (Rumely--Lau--Varley) | **CONDITIONAL_INTERFACE** | Gives the asymptotic normalized volume of adelic unit balls of `H^0(X,L^n)` for an ample line bundle and adelic norms; equivalently an arithmetic Hilbert--Samuel type limit. | The Roy kernels are not yet a multiplicative graded series of sections of powers of one ample line bundle.  Capacity controls total volume/top intersection, while `(P)` controls the lower tail of all quotient slopes and primitive Pluecker classes. |
| Arithmetic intersection / Hilbert--Samuel | **CONDITIONAL_INTERFACE** | Under projective, ample/semipositive hypotheses, top arithmetic intersections govern asymptotic section-ball volume. | Top intersection determines an average degree, not `mu_min` or the bottom `Q_N` slopes.  No semipositive adelic metric whose section lattice is the exact Sobolev residue lattice has been constructed. |
| Boucksom--Chen filtered Okounkov bodies | **CONDITIONAL_INTERFACE** | The concave transform describes the weak asymptotic distribution of filtration jumps/minima for a big graded linear series. | Weak distribution may discard an `o(d)` exceptional tail, whereas `(P)` asks exactly for the bottom tail of size up to `Q_N` and for every primitive class.  The present two-parameter growing `(m,W,T)` kernels are not one fixed graded series. |
| Ballaay asymptotic slopes / essential minimum | **NO_DIRECT_INEQUALITY** | For a normal projective variety and an adelic Cartier divisor satisfying positivity, the essential minimum is identified with an asymptotic maximal slope; applications compare absolute minima and slopes. | The required quantity is the minimum quotient slope (and all low/middle exterior slopes), not the asymptotic maximal slope.  Positivity and a fixed divisor do not hold for the moving kernel. |
| Weighted logarithmic capacity / Fekete--Christoffel asymptotics | **CONDITIONAL_INTERFACE** | The exact projector (0.2) is a growing-order discrete Sobolev Christoffel kernel; equilibrium energy and Fekete determinants can potentially control its real minors. | Existing scalar/fixed-order results do not cover `m=N^(6/5+o(1))`, boundary Toeplitz corrections, or primitive integral classes.  Real determinant asymptotics do not prevent a rational primitive vector from nearly lying in the jet row space. |
| Equidistribution of small points/sections | **NO_DIRECT_INEQUALITY** | Given a generic sequence whose heights approach the essential minimum, semipositive adelic theory can give weak convergence to an equilibrium measure. | It assumes the small sequence rather than producing a lower bound for all primitive classes, is asymptotic/weak rather than finite-`N` with `o(N)` error, and forgets the saturated coefficient lattice. |
| Fargues--Fontaine HN slopes | **CONDITIONAL_INTERFACE** | If a Frobenius isocrystal or modification is supplied, its vector bundle has a canonical HN polygon. | `L` has no canonical semilinear Frobenius realization.  Even one would measure p-adic Frobenius growth, not the Archimedean Roy norm.  An `o(N)` comparison of the two HN polygons is an additional theorem at least as hard as the finite-place half of the problem. |
| Prismatic/Nygaard theory | **NO_DIRECT_INEQUALITY** | Controls integral p-adic cohomology and Frobenius divisibility for genuine prismatic geometric input. | It supplies no Archimedean norm or primitive Euclidean projection lower bound, and the bare jet matrix has no canonical prism. |
| Perfectoid/almost purity | **NO_DIRECT_INEQUALITY** | Controls p-adic ramification/cohomology after perfectoid passage. | Almost integrality neither gives an ordinary primitive integer class nor a lower bound in the Roy norm. |
| Condensed/solid analytic geometry | **NO_DIRECT_INEQUALITY** | Faithfully packages the finite real and derived p-adic realizations and exact completed operations. | In finite dimension closed image is automatic and gives no quantitative least singular value, quotient slope, or primitive-minor bound. |
| Automorphic forms / Langlands / trace formula | **CONDITIONAL_INTERFACE** | A genuine automorphic realization could turn the Sobolev block operator into a Hecke/spectral object with trace-formula estimates. | No Hecke-equivariant model preserving the literal integral residue lattice and Roy metric exists.  Spectral density alone controls averages, not every primitive exterior class. |
| Derived geometry / motives / Chabauty / unlikely intersections / anabelian geometry / Galois deformation | **NO_DIRECT_INEQUALITY** | These can organize relation syzygies, periods, rational points, functional intersections, fundamental groups, or congruence modules in their own settings. | None supplies a theorem lower-bounding `det(Y^t Pi_FY)` in the same saturated lattice.  Their possible roles are elsewhere in the proof and are omitted from the inequality program. |

The verdict is deliberately narrow: **no catalogue theorem currently proves
`(P)`**.  Arakelov slopes identify the exact invariant; potential/capacity
theory is the most plausible analytic supplier; neither closes the primitive
arithmetic tail.

## 2. What the direct Arakelov formalism really gives

For a primitive `q`-tuple `Y`, its image defines a saturated rank-`q` quotient
`Q_Y` of `L`.  Exact Euclidean duality gives

```text
covol(Q_Y)=1/||wedge^q(Pi_FY)||.                   (2.1)
```

Therefore `(P)` is equivalent to

```text
mu(Q_Y) >= mu(L)-epsilon_N                         (2.2)
```

for every such quotient and every `q<=Q_N`.  This is precisely a truncated
minimum-slope/Harder--Narasimhan assertion.  Gaudron's formalism applies without
changing the norm, so it is **DIRECT** as a dictionary and as an assembly tool.

It is not a proof of (2.2).  The universal integral Cauchy--Binet estimate is

```text
||Pi_F y|| >= 1/covol(L),                          (2.3)
```

whose allowed logarithmic defect is `log covol(L)=N^(27/10+o(1))`, far above
`o(N)`.  Exact rank-one semistability is also false in a finite confluent
window.  Thus neither saturation nor determinant integrality can be promoted
to `(P)` by invoking slope terminology.

The slope inequality for a surjective adelic morphism can transfer a
minimum-slope estimate from a local window packet to the global kernel with the
already controlled `O(log W)` morphism height.  It still requires the local
minimum-slope estimate.  This isolates, rather than solves, the analytic gate.

## 3. Theta invariants: the quotient quantifier collapses

Bost's theta mass

```text
h_theta^0(E)=log sum_(x in E) exp(-pi||x||^2)
```

and Poisson duality are directly compatible with the Roy Euclidean norm.  A
direct lattice lemma removes the separate quotient family.  For every metric
quotient `Q` of rank `q`, `Q^dual` embeds isometrically in `L^dual`, and

```text
covol(Q) <= s^q theta(s L^dual).                    (3.1)
```

Writing `sigma=covol(L)^(1/d)`, it is enough to find one `s` such that
`log(s/sigma)=o(N)` and `log theta(sL^dual)=o(N)`.  This proves `(P)` for all
`1<=q<=d` at once.  More strongly, a rank-one estimate
`lambda_1(L^dual)>=sigma^(-1)exp(-o(N))` implies every exterior rank by
Minkowski's first theorem, with only `(1/2)log d+O(1)=o(N)` additional defect.

Thus theta is now a **DIRECT** reduction, not a missing all-quotient theorem.
The genuinely open analytic input is the equivalent discrete-Gaussian local
CLT/minor-arc bound for the literal jet matrix.

## 4. Capacity and potential theory: what must be strengthened

The Sobolev Gram matrix has an exact block Christoffel representation and an
exact boundary symbol.  This makes weighted potential theory relevant to the
real part of `(P)`.  Sectional capacity and arithmetic Hilbert--Samuel theorems,
however, determine a limit of normalized logarithmic volumes of whole unit
balls.  In HN language they determine an integral/average of the slope polygon.
They do not determine its bottom `Q_N` ordinates.

To become sufficient, capacity theory would need all three additions:

```text
CapacityTailTransfer:
  C1. realize the literal lattices L_N as a multiplicative adelic filtered
      graded series, without replacing the boundary matrices or Roy metric;
  C2. prove a boundary-uniform vector/Sobolev equilibrium estimate for all
      Christoffel exterior minors of order q<=Q_N;
  C3. prove arithmetic discrepancy: every primitive Pluecker class is at
      distance exp(-q o(N)) from the equilibrium exceptional set.           (4.1)
```

`C1` is absent because `m,W,T` grow on different scales and kernel formation is
not visibly multiplicative.  `C2` is beyond scalar fixed-order Christoffel or
Fekete asymptotics.  `C3` is the essential same-lattice arithmetic input and
cannot follow from real capacity alone.

Filtered Okounkov bodies improve average volume to a limiting distribution of
slopes, but weak convergence still permits a vanishing-proportion bad tail.
Here `Q_N` can be sublinear in `d` yet exponentially large as a family of
primitive subspaces; precisely that tail is queried.  A large-deviation bound
with speed strong enough to union over primitive Pluecker heights, plus an
integral boundary comparison, would be relevant.  Existing weak
equidistribution does not provide it.

## 5. Arithmetic intersection and equidistribution mismatches

Arithmetic top self-intersection and sectional capacity are well matched to
determinant-line asymptotics.  They can verify the mean term
`(q/d)log covol(L)` in `(P)`.  The missing information is deviation below the
mean for every rank-`q` quotient.  Positivity of a metrized line bundle can
sometimes compare maximal slopes or essential minima, but:

1. the current kernel is not `H^0(X,L^n)` for a fixed positive metrized line
   bundle;
2. the boundary Sobolev weights are moving and not known semipositive;
3. maximal-slope/essential-minimum theorems face the opposite end of the HN
   polygon;
4. top intersections are unchanged by a small number of arbitrarily bad
   slopes, whereas `(P)` detects the first bad primitive quotient.

Equidistribution has an additional logical mismatch: it starts with small
points/sections and describes their limiting measures.  `(P)` is a uniform
nonexistence statement for too-small primitive quotients.  Without an effective
large-deviation converse and a height count on primitive Pluecker points,
equidistribution is not a supplier.

## 6. Fargues--Fontaine and automorphic routes

Fargues--Fontaine theory offers a canonical HN formalism only after one has an
isocrystal, p-adic Galois representation, or modification of vector bundles on
the curve.  The jet kernel has none.  More importantly, its slopes are p-adic;
`(P)` is Archimedean and uses the literal Euclidean projection.  A valid route
must construct

```text
FFComparison:
  L_N -> E_N on the Fargues--Fontaine curve,
  |HN_Roy(L_N)-HN_FF(E_N)| <= rank * o(N)           (6.1)
```

on every relevant subquotient.  This is a new bi-place comparison theorem, not
an application of existing Fargues--Fontaine HN theory.

Likewise, an automorphic route needs a representation whose Hecke operator is
unitarily equivalent to the block Sobolev projector **and** whose canonical
integral structure equals the residue lattice.  Trace formulas could then
control spectral averages.  To imply `(P)` they would additionally need a
uniform lower-tail/period bound for all rational primitive Pluecker vectors.
No such realization is presently available.

## 7. Classification of the remaining suppliers

The catalogue routes now separate into one active supplier and two secondary
formulations.

### A. Full-dual theta / rank-one local CLT

Prove `log theta(sL^dual)=o(N)` at mean scale, equivalently the structured
upper local CLT at zero for `JX`, or prove the corresponding rank-one first
minimum bound.  This is the active route.

### B. Boundary-uniform capacity plus arithmetic discrepancy

Pure real capacity proves existence of a good coordinate section but cannot
control every primitive class; an explicit primitive shear family makes this
failure sharp.  Capacity remains useful for the central Gaussian main term,
while its arithmetic `C3` role is replaced by the full-dual theta lemma.

### C. Truncated HN-tail large deviation

Construct a multiplicative filtered model satisfying `C1` and prove, for its
HN empirical measures `nu_N`, not merely weak convergence but

```text
nu_N((-infinity,mu(L)-epsilon_N))=0
```

through the first `Q_N` quotient ranks, with `epsilon_N=o(N)`.  This is much
stronger than existing Okounkov-body distribution results but states exactly
the upgrade needed from capacity/intersection theory.

The order of attack is therefore A.  Use B for central-arc estimates and C
only if a genuine graded series emerges.  Fargues--Fontaine, automorphic, and
the remaining catalogue families are not active suppliers until one of these
interfaces is built.

## 8. Primary sources checked

* E. Gaudron,
  [Adelic vector-bundle slopes](https://arxiv.org/abs/math/0605408): adelic
  slopes with non-Hermitian Archimedean norms and their relation to successive
  minima.
* J.-B. Bost,
  [Theta invariants of Euclidean lattices](https://arxiv.org/abs/1512.08946)
  and [Euclidean lattices, theta invariants, and thermodynamic formalism](https://arxiv.org/abs/1909.04992):
  Gaussian mass, subadditivity, duality, and transference context.
* R. Rumely, C. F. Lau and R. Varley,
  [Existence of the Sectional Capacity](https://doi.org/10.1090/memo/0690):
  existence of the volume/capacity limit for adelic norms on powers of an
  ample line bundle.
* S. Boucksom and H. Chen,
  [Okounkov bodies of filtered linear series](https://arxiv.org/abs/0911.2923):
  weak asymptotic distribution of filtration jumps and specialization to
  minima in Arakelov geometry.
* F. Ballaay,
  [Successive minima and asymptotic slopes in Arakelov geometry](https://arxiv.org/abs/2002.06026):
  essential minimum versus asymptotic maximal slope under positivity.
* L. Fargues and P. Scholze,
  [Geometrization of the local Langlands correspondence](https://arxiv.org/abs/2102.13459):
  the vector-bundle/HN setting that requires p-adic representation data.
* B. Bhatt and P. Scholze,
  [Prisms and Prismatic Cohomology](https://arxiv.org/abs/1905.08229):
  confirms that the input is prismatic geometric data, not an arbitrary
  Euclidean lattice.
* D. Clausen and P. Scholze,
  [Lectures on Analytic Geometry](https://arxiv.org/abs/2605.03655): categorical
  analytic completeness, with no finite-dimensional minimum estimate.

## 9. Status

```text
PRIMITIVE_EXTERIOR_TARGET_TYPED_FOR_Q_LE_QN:        PROVED
ADELIC_SLOPE_DICTIONARY_FOR_LITERAL_LATTICE:        DIRECT
AVERAGE_DEGREE_IMPLIES_MINIMUM_QUOTIENT_SLOPE:      FALSE
FULL_DUAL_THETA_IMPLIES_ALL_PRIMITIVE_EXTERIORS:    PROVED
RANK_ONE_NEAR_SEMISTABILITY_IMPLIES_ALL_EXTERIORS:  PROVED
SECTIONAL_CAPACITY_CONTROLS_BOTTOM_QN_SLOPES:       FALSE
OKOUNKOV_WEAK_LIMIT_EXCLUDES_VANISHING_BAD_TAIL:    FALSE
FF_SLOPES_EQUAL_ROY_ARCHIMEDEAN_SLOPES:             NOT PROVIDED
UNIFORM_QUOTIENT_THETA_BOUND:                       REDUCED_TO_FULL_DUAL
CAPACITY_TAIL_ARITHMETIC_DISCREPANCY:               BYPASSED_BY_FULL_DUAL_THETA
JET_LOCAL_CLT_MINOR_ARC_BOUND:                      OPEN
PRIMITIVE_EXTERIOR_INEQUALITY_P:                    REDUCED_TO_RANK_ONE
SCHANUEL_PROVED:                                    FALSE
```

This audit does not broaden the research program.  It removes tools that do
not address `(P)` and leaves one active structured minor-arc lemma, with two
secondary geometric formulations.

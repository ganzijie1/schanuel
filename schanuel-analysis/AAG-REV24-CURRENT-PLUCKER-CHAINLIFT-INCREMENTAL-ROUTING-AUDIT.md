# AAG revision 24: current Pluecker/chain-lift incremental routing

Date: 2026-11-28

Source: Feishu `XIyxd9hcPoYqpBxPBfYcEELdnIg`, current API
`revision_id=24`.  The catalogue structure is unchanged; this audit routes
its tools against the later local conclusions, not against a textual delta.

## 0. New baseline and verdict

Four later results change the active question.

1. On the derivative-orbit columns
   `Q_h=D^hP`, `0<=h<2r`, the nonorigin analytic Hankel--Wronskian is
   nonzero and Roy-small with total gain `2rU` and subcritical Cauchy loss.
2. The low-origin coefficient chart has an exact finite/analytic transition,
   but after normalization its exterior is `I^(2r)`, so the argument is only
   the individual Cauchy-integrality inequality raised to a power.
3. A generic multi-auxiliary frame gives a genuine independent analytic
   exterior but does not supply the prescribed clean/boundary two-channel
   labels.
4. The finite matrix `A_fin` has exact selected-prime depth
   `2rT-r^2` and attaches to actual repeated T2 lines.  A complete T4 lift
   exists for one small label placement and fails over `Q` for another.

The remaining gates are therefore precisely:

```text
A. NonoriginFiniteAnalyticPlueckerBridge:
   compare the Roy-small nonorigin Wronskian norm with the actual A_fin/T2
   norm on the same primitive derivative-orbit determinant line, at total
   logarithmic cost o(r N^u).

B. GrowingLabelledAfinChainLift:
   identify the growing (p,k,clean/boundary) labels with literal production
   labels and lift A_fin through relation/conormal/four-face degrees by
   integral, subcritical, adjacent-window-compatible chain maps.          (0.1)
```

No revision-24 family currently supplies A or B.  The strongest immediately
usable pieces are narrower:

* Arakelov/Hermitian determinant lines can package A after the comparison
  metric and its graph height are independently constructed.
* Derived Hom complexes give an exact obstruction class for B after the
  growing label map is specified.
* Prismatic/Nygaard/BKF, motivic/syntomic and condensed theories can validate
  realizations of those maps, but do not construct the missing maps or
  quantitative bounds from the present packet.

```text
NONORIGIN ROY-SMALL TOP EXTERIOR:                    PROVED
FINITE A_fin DEPTH AND REPEATED-T2 OWNER:            PROVED
LOW-ORIGIN EXACT TRANSITION CLOSES A:                FALSE, POWER COLLAPSE
REV24 DIRECT SUPPLIER FOR A:                         NONE
REV24 DIRECT SUPPLIER FOR B:                         NONE
ARAK/HERMITIAN ROLE:                                 CONDITIONAL CONSUMER
PRISMATIC/NYGAARD/BKF ROLE:                          CONDITIONAL FINITE REALIZATION
DERIVED DEFORMATION/PATCHING ROLE:                   OBSTRUCTION COMPILER
MOTIVIC/SYNTOMIC ROLE:                               CONDITIONAL COMMON OWNER
CONDENSED/SOLID ROLE:                                EXACT TRANSPORT ONLY
SCHANUEL PROVED:                                     FALSE
```

## 1. Typed interface A

Let

```text
O_Z=<P,DP,...,D^(2r-1)P>_sat,
omega_O in det O_Z                                  (1.1)
```

be the primitive orbit determinant section.  The proved analytic functional
and finite map give two quantities:

```text
||omega_O||_Wr = |W_(2r)(f)(z_*)|,
||omega_O||_fin^2 = det(q_* A_fin^t A_fin),          (1.2)
```

including the orbit saturation index, factorial clearing and actual
repeated-line metric in the second expression.  A sufficient interface is:

```text
NonoriginFiniteAnalyticPlueckerBridge(N,p,r):
  line             the based primitive det O_Z and one adelic model;
  analytic_metric  the nonorigin Wronskian norm on that exact line;
  point_owner      z_* fixed by a declared rule, not chosen circularly after
                   seeing a zero, and compatible with the Roy disk estimate;
  finite_metric    the A_fin/repeated-T2 pullback norm on the same line;
  graph_map        an explicit based comparison before exteriorization;
  owner_ledger     F_L, orbit saturation, p-depth, q_*, delta_* and all
                   transition determinants charged exactly once;
  transition_bound log(||omega_O||_fin/||omega_O||_Wr)
                   =o(r N^u), or a stronger signed inequality leaving gain;
  product_formula  one rational determinant section with the above local
                   metrics, not two unrelated Pluecker coordinates.       (1.3)
```

The existential choice of a nonzero point `z_*` is not yet an adelic metric
owner.  A metric selected after locating the zero set of the particular
auxiliary polynomial can encode the desired conclusion.  A must therefore
include `point_owner` or replace point evaluation by a predeclared integral
norm whose Roy-small bound and nondegeneracy are both proved.

The low-origin chart does not satisfy A.  Its exact transition gives
`I^(2r)` and the selected-prime multiplication matrices contribute the same
power at infinity that they contribute as finite divisibility.  Rephrasing
this identity as an Arakelov degree, a Nygaard length or a syntomic regulator
does not create a surplus.

## 2. Typed interface B

Let `C_N` denote the coefficient-fibre complex carrying the two high-
precision channels and `T_N` the actual literal T4 production/conormal/
four-face complex.  B requires more than a degree-zero matrix:

```text
GrowingLabelledAfinChainLift(N,p,r):
  label_map     (channel,k,p) -> (production,ordinary-jet,colour,face);
  J_0           equals A_fin on exactly those labelled rows;
  J_i           based integral maps C_(N,i)->T_(N,i), 1<=i<=3;
  chain_law     d_T J_i=J_(i-1)d_C for every i;
  image_law     J_0 preserves the literal production image;
  kernel_law    the primitive relation kernel and old F_T owner are retained;
  smith_owner   all nonunit factors and minimal clearances are explicit;
  height_bound  label-local/bounded-stencil entries and indices have total
                logarithmic cost o(r N^u);
  window_law    compatibility with T->T+2r and adjacent-window inclusions;
  metric_law    determinant-line pullback agrees with the A metric.         (2.1)
```

For specified finite complexes and `J_0`, existence is decidable by the
integer system `Lx=b(J_0)`.  Rational rank detects the free obstruction and
HNF/Smith membership detects the integral obstruction.  This is a complete
finite criterion, not a growing theorem: a generic solution bound involving
the full rank of `L` can be supercritical, and it does not construct the
required `label_map`.

Label sensitivity is strict.  The same unimodular two-coordinate map can
preserve a production image in one label placement and fail over `Q` after
conjugating by a label permutation.  Hence no invariant depending only on
rank, Smith factors, determinant, slopes or perfectness can supply B.

## 3. Arakelov and arithmetic intersection

### Exact current role

Once (1.3) exists, the two norms define Hermitian/adelic metrics on one
rational determinant line.  Arithmetic degree and Bost slope inequalities
then combine the selected finite depth with the distinguished infinite norm
without a scalar fold.  Arithmetic intersection can similarly record the
height of the graph of the comparison map.

The exact conditional theorem would be:

```text
ArithmeticPlueckerGraphBound:
  the closure of Graph(graph_map) in a declared arithmetic model is flat;
  its finite vertical intersections equal the literal Smith/clearing owners;
  its Green/Archimedean term equals the nonorigin Wronskian-to-T2 metric;
  its arithmetic degree is o(r N^u).                 (3.1)
```

### No-go

Arakelov theory computes or bounds the degree of a supplied metrized object;
it does not identify two independently defined metrics.  Fixing the entire
finite lattice, its Smith polygon and `A_fin`, one may rescale the
Archimedean norm of `omega_O` by any positive rational factor `H`.  The
finite data and all p-adic slopes remain unchanged while the transition in
(1.3) changes by `log H`.  Arakelov degree records this change exactly; it
does not bound it.

For B, arithmetic intersection has no chain-lifting mechanism.  It can book
the height of `J` after `J` exists, but cannot turn a label assignment that
fails `J_0 im d_C subset im d_T` into a morphism.

Classification: closest final consumer for A; no producer for A or B.

## 4. Prismatic, Nygaard and BKF tools

### Possible typed contribution

A `LiteralAfinBKFComplex` could realize `C_N`, `T_N` and `J` integrally,
with its specialization in the declared bases equal to (2.1).  Nygaard and
Frobenius divisibility could then recover the exact selected-prime polygon
of `A_fin`, while the determinant functor records the relative
`T -> T+2r` modification.

Necessary assumptions are:

```text
* a p-adic formal/geometric object whose integral specialization is the
  literal exponential coefficient complex, not merely an isogenous complex;
* Frobenius-compatible labelled maps realizing J_0,...,J_3;
* specialization preserving primitive kernels, F_T and every Smith factor;
* a global polarized Betti/de Rham realization identifying the Wronskian
  metric with the actual repeated-T2 metric.                          (4.1)
```

### No-go

The finite owner is already known exactly, so reproducing its polygon alone
does not advance A.  Local prismatic/BKF data permit arbitrary rescaling of
the real metric in Section 3.  Nygaard filtration cannot bound the
nonorigin complex Pluecker ratio.

For B, a comparison after inverting `p` is insufficient: the bad label
assignment can remain rationally nonliftable, while an isogeny can erase the
integral obstruction that must be owned.  A BKF module constructed from the
matrix after forgetting labels also cannot distinguish the liftable and
nonliftable placements.

Classification: conditional finite realization/verification; useful only
after the literal labelled geometric object in (4.1) is constructed.

## 5. Derived deformation and patching

### Exact diagnostic

The obstruction to B is the class of `b(J_0)` in the relative cokernel of
the differential of `Hom(C_N,T_N)`.  Derived deformation theory is exactly
the right language for retaining its free and torsion parts.  A derived
mapping stack can organize compatible lifts across windows, and its
cotangent complex can expose the obstruction group.

### Conditional patching route

Taylor--Wiles--Kisin style patching would become relevant only under a
`RoyLabelledDeformationProblem` with:

```text
cotangent differential = the literal simultaneous lift matrix L;
dual obstruction       = the actual Hom-complex obstruction class;
auxiliary variables    = label-preserving regular parameters;
patched perfect complex= compatible in N,T,L and specializing to T_N;
control theorem        = preserves J, Smith owners and determinant metrics;
height theorem         = produces bounded-stencil/subcritical representatives.
                                                               (5.1)
```

No Galois representation, deformation ring, Hecke module or control theorem
realizing (5.1) is present.  Moreover, killing an obstruction after adding
formal variables or passing to a derived thickening changes the endpoint
unless specialization returns the old literal T4 complex.  The universal
graph cylinder illustrates this danger: it creates a chain map by adding a
contractible factor, but its canonical return kills `A_fin` and its raw
graph metric adds `I+A_fin^tA_fin`.

Derived methods have no direct access to A's Archimedean norm.  Perfectness
of a complex or vanishing of an Ext class does not bound a Pluecker
condition number.

Classification: best obstruction compiler for B; patching is a remote
conditional construction, not a current supplier.

## 6. Motivic and syntomic routes

A genuine common motive or mixed realization is the only rev24 family that
could, in principle, own both sides of A rather than compare unrelated
objects.  The required object is much more specific than a motivic slogan:

```text
RoyOrbitRealization:
  one integral/rational determinant object M_N;
  Betti/de Rham period equal to the nonorigin Roy Wronskian;
  p-adic/syntomic regulator equal to the labelled A_fin determinant;
  realization functors carrying J_0,...,J_3 and the repeated-T2 bottom map;
  a period/regulator height theorem giving (1.3).             (6.1)
```

Syntomic cohomology can combine Frobenius and Hodge filtration and is a
natural target for p-adic regulators.  It does not provide the positive
complex metric or the period comparison in (6.1).  Motivic cohomology and
six operations can transport a chain map after a motivic class and its
realizations exist; they do not show that the exponential-polynomial orbit
is motivic or that the growing labels arise from one compatible tower.

The low-origin power-collapse identity is realization-independent.  Sending
it through a regulator still sends the normalized section to `I^(2r)`; a
motivic package cannot turn that chart into independent gain.

Classification: potentially ideal common owner under all clauses of (6.1),
but currently the most assumption-heavy route.  No listed accepted theorem
constructs (6.1) for the Roy packet.

## 7. Condensed and solid mathematics

Condensed/solid modules can form completed tensor products of the analytic
function spaces with the integral complexes while preserving exactness and
continuous maps.  They are useful for making `analytic_metric` and the
completed T4 maps coexist in one categorical environment.

They cannot supply either missing assertion:

* solidification preserves the arbitrary Archimedean rescaling in Section
  3, so it gives no bound for A;
* an exact/faithful base change preserves the rational nonliftability of a
  bad label assignment, so it gives no B;
* derived completion records torsion and Fitting ideals but does not shorten
  them or construct a bounded-height representative.

Classification: exact transport and topology bookkeeping only.

## 8. Incremental routing decision

The optimized rev24 catalogue changes no proof status, but the new local
results sharpen the order of use:

```text
P0  explicitly construct the nonorigin-to-A_fin based Pluecker graph and
    a predeclared nonvanishing analytic metric owner;
P0  construct the growing channel-to-production label map and solve the
    Hom-complex lift by a bounded local stencil;
P1  put the resulting determinant graph in an Arakelov/Hermitian line and
    prove ArithmeticPlueckerGraphBound;
P1  use derived Hom/Ext to certify obstruction vanishing and window
    compatibility of the explicit lift;
P2  seek prismatic/BKF or syntomic realizations only as independent checks
    of the same finite owners;
P3  invoke motivic common ownership only after an actual geometric class is
    constructed;
P3  use condensed/solid tools when completion/topological tensor products
    become necessary, not as an inequality source;
HOLD patching until a literal deformation/Hecke problem satisfying (5.1)
    exists.
```

The minimal new mathematical package remains the pair (1.3), (2.1).
Neither can be inferred from slopes, filtrations, perfectness, realization
vocabularies or exact completion.  The report's two countermodels show why:
finite local data do not bound an Archimedean metric ratio, and unlabeled
matrix invariants do not decide chain liftability.

## 9. Reproduction

Run:

```powershell
python computations/check_aag_rev24_current_plucker_chainlift_incremental_routing.py
```

The checker verifies the arbitrary-metric-ratio countermodel, the label-
sensitive rational chain-lift countermodel, and all typed-interface/status
contracts used by this routing audit.

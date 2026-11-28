# Integer-height inequality: literature and subject routing

Date: 2026-11-28

## 0. Exact problem split

For the current half-quadratic ordinary-jet certificate, the real and integral
problems are different.  With `N=floor(s^2/2)` and

```text
S_s f=(f^(r)(j))_(0<=j,r<s),
```

the real extremal is

```text
H_R(s)=sup_(deg f<N) |f(s)| / ||S_s f||_1.          (0.1)
```

The integral height additionally requires a point in one prescribed affine
integer coset and endpoint coordinate one.  The local primitive condition is
already closed by the endpoint-one Smith theorem.  The former phase-blind
covering route has since been refuted, so the live tools are:

```text
CDR: confluent discrete Remez/Christoffel control of (0.1);
PAC-TCVP: phase-anchored coset theta/CVP control of the endpoint displacement.
```

The following three formerly proposed global hypotheses are equivalent at
the `s^2` logarithmic scale and are all false for the literal jet lattice by
the two-confluent-minor ratio no-go:

```text
IJCS_LITTLE_O:                    FALSE_BY_MINOR_RATIO_NOGO
EUCLIDEAN_RANK_ONE_LITTLE_O:      FALSE_BY_MINOR_RATIO_NOGO
ALL_RANK_SCHUR_SLOPE_LITTLE_O:    FALSE_BY_MINOR_RATIO_NOGO
```

Their conditional implications to a global covering radius remain correct;
the premise, not the transference theorem, has been disproved.  This no-go
does not determine the height of the one endpoint affine coset because the
short dual vectors carry a nontrivial endpoint phase.

The current rigorous window remains

```text
exp(Omega(s^(3/2))) <= H_min(s) <= exp(O(s^2)).
```

No cited paper closes either endpoint.

## 1. Highest-priority branches

### 1.1 Confluent approximation theory and Sobolev orthogonal polynomials

This is the closest branch to `CDR`.  Coppersmith--Rivlin determines the
growth scale for polynomials bounded at equally spaced **values**, but its
degree range and sampling operator do not match the present all-derivative
grid.  It should be treated as the prototype for a new confluent theorem, not
as an applicable black box.

Sobolev orthogonal polynomials and derivative Christoffel kernels match the
operator more closely.  The exact object needed is the endpoint kernel of the
full discrete Gram matrix

```text
G_s=sum_(j,r) ev_(j,r)^* ev_(j,r),
```

plus an `l1/l2` delocalization estimate for its extremizer.  An ordinary
Christoffel function using values alone is insufficient.

Primary starting points:

- D. Coppersmith and T. J. Rivlin, *The Growth of Polynomials Bounded at
  Equally Spaced Points*, SIAM J. Math. Anal. 23 (1992), 970--983,
  https://doi.org/10.1137/0523054.
- J. C. Garcia-Ardila and M. E. Marriaga, *Approximation by polynomials in
  Sobolev spaces associated with classical moment functionals*, Numer.
  Algorithms 95 (2024), 285--318,
  https://doi.org/10.1007/s11075-023-01572-3.
- The Hermite--Fejer and derivative-Christoffel literature is useful for
  kernel identities, but a theorem for an equispaced grid with multiplicity
  growing like `s` was not found.

The sharper potential-theoretic route is a constrained logarithmic-energy
problem.  Dragnev--Saff allow an upper constraint on the equilibrium measure,
which matches the bounded multiplicity at each grid node.  The proposed
program is to identify the `s^2` coefficient of the confluent determinant
with that constrained energy.  Only if its optimized main energy vanishes can
one expect an `o(s^2)` bound.  Weighted Fekete estimates then suggest an
`O(s log^2 s)`-type remainder, but no theorem currently handles simultaneously
growing node count and growing confluence order.

- P. D. Dragnev and E. B. Saff, *Constrained energy problems with
  applications to orthogonal polynomials of a discrete variable*, J. Analyse
  Math. 72 (1997), 223--259, https://doi.org/10.1007/BF02843160.
- I. E. Pritsker, *The Gelfond--Schnirelman method in prime number theory*,
  weighted Fekete estimates, https://math.okstate.edu/people/igor/gsm.pdf.

Ordinary Coppersmith--Rivlin has scale `exp(Theta(d^2/m))`.  Substituting
`d=Theta(s^2)` and even the optimistic effective sample count `m=Theta(s^2)`
still gives a critical `exp(Theta(s^2))` bound.  It is therefore a prototype,
not by itself the missing estimate.

### 1.2 Endpoint-phase theta, closest vectors, and adelic geometry

This is the closest branch to `PAC-TCVP`.  Bombieri--Vaaler controls a
homogeneous kernel basis.  Bost/Gaudron slopes organize adelic minima and
tensor/exterior powers.  Covering-radius transference controls the worst real
translate of a lattice through its dual minimum.  That worst-phase route is
now known to be too strong for the literal jet lattice.

The correct object is the specified endpoint fiber.  If `c_*` is the
minimum-norm real solution, `c_0` an integral endpoint-one solution, and
`delta=c_0-c_* mod Lambda_s`, then the remaining quantity is

```text
dist(delta,Lambda_s),
```

not the global covering radius.  Equivalently it is the grade-one coefficient
of the Jacobi theta series of the augmented endpoint lattice.  Poisson
summation weights each dual vector by
`exp(2 pi i<xi,delta>)`; these phases must be retained.

Primary starting points:

- E. Bombieri and J. Vaaler, *On Siegel's lemma*, Invent. Math. 73 (1983),
  11--32, https://doi.org/10.1007/BF01393823.
- E. Gaudron, *Pentes des fibres vectoriels adeliques sur un corps global*,
  https://arxiv.org/abs/math/0605408.
- E. Gaudron and G. Remond, *Minima, pentes et algebre tensorielle*,
  https://arxiv.org/abs/1109.2812.
- D. Aggarwal and N. Stephens-Davidowitz, *An improved constant in
  Banaszczyk's transference theorem*, https://arxiv.org/abs/1907.09020.

Reverse Minkowski gives the following conditional route from dual determinant
data to the global covering radius:

```text
sup_(0!=Gamma subset Lambda_s^*)
  -(1/rank Gamma)log det(Gamma)=o(s^2).
```

Writing `P_s` for orthogonal projection onto the real kernel, this becomes
the all-rank Schur--Gram inequality

```text
-(1/(2r))log det(Z^t P_s Z)=o(s^2)
```

for every primitive projected integer `r`-frame.  This is exactly a maximal
HN-slope target and can use all Fitting ranks, whereas the total determinant
alone is insufficient.  However, Minkowski's first theorem now collapses
this hereditary condition back to rank one:

```text
det(Gamma)^(1/r)>=lambda_1(Lambda_s^*)/sqrt(r).
```

The Euclidean first minimum and the IJCS polar first minimum differ by at
most the factor `sqrt(s^2)=s`.  Thus the all-rank condition, Euclidean
rank-one gap, and IJCS are equivalent at the `s^2` scale.  The propagation
theorem is correct, but the two-confluent-minor ratio proves

```text
-log lambda_1(Lambda_s^*)
 >=(log(2)/4+o(1))s^2
```

along the even subsequence.  Hence every one of these little-oh premises is
`FALSE_BY_MINOR_RATIO_NOGO`; exterior/HN theory is no longer a live supplier
for a phase-blind covering bound.

- O. Regev and N. Stephens-Davidowitz, *A Reverse Minkowski Theorem*, Ann.
  of Math. 199 (2024), 1--49, https://arxiv.org/abs/1611.05979.
- B. Letwin, V. Reis and T. Rothvoss, *Strongly log-concave measures and
  lattices*, https://arxiv.org/abs/2610.29238.  Its arbitrary-convex-body
  methods remain relevant only if applied to the specified endpoint phase;
  substituting the false global rank-one gap is invalid.

The paper search should therefore target phased lattice theta series,
inhomogeneous CVP for one prescribed torsion phase, theta coefficients of
graded/augmented lattices, and relative theta factorization.  A valid theorem
must lower-bound the grade-one theta mass or directly produce a short vector
in `delta+Lambda_s`; replacing the phased dual sum by absolute values returns
to the refuted global smoothing condition.

### 1.3 Several complex variables and mixed-flow tube estimates

The mixed `D,D_3` branch has an exact two-variable analytic model:

```text
F_(x,y)(z,w)=P(x+z+w,y exp(z+3w)),
partial_z^a partial_w^bF(0,0)=D^aD_3^bP(x,y).
```

Thus several-complex-variable Cauchy estimates would solve the analytic part
if the same Roy polynomial were uniformly small in a transverse tube.  For

```text
rho_N=exp(-N^(gamma+o(1))),
```

the elementary nonzero-integer and Cauchy budgets leave exactly the
compatible window

```text
3/20<=gamma<3/4.                                    (1.1)
```

The fixed-radius case contradicts nonvanishing, while the upper endpoint is
forced by `N^(3/5)` transverse derivatives.  Roy supplies only `w=0`.
Continuation based solely on coefficient height gives radius exponent
`27/20`, far outside (1.1).

Polarization and commuting derivations are algebraically exact but do not
create transverse smallness.  Reselecting an auxiliary polynomial with
independent transverse constraints permits only

```text
h<1+t0+t1-2u=1/10,
```

whereas the required depth is `t1=3/5`.  Relevant literature must therefore
provide a shared-gain tube theorem, a vector-valued/multilevel auxiliary
construction, or a phase-compatible analytic family; ordinary multivariate
Hermite interpolation merely reproduces the product constraint count.

### 1.4 Integer-valued polynomials, p-orderings, and factorial ideals

This branch directly controls local denominators and explains why the optimal
residue ordering is prime-dependent.  Bhargava p-orderings, removed
p-orderings, and derivative-integrality results are likely ingredients of the
finite-place part of `AAC` and of the higher Smith/Bockstein gate.

Their limitation is equally important: mixed divided differences, nodewise
ordinary derivatives, and nodewise Hasse derivatives are different owners.
Moreover, prime-by-prime optimal bases do not automatically glue with small
archimedean height.

Primary starting points:

- M. Bhargava, *On P-orderings, rings of integer-valued polynomials, and
  ultrametric analysis*, JAMS 22 (2009), 963--993,
  https://doi.org/10.1090/S0894-0347-09-00638-9.
- B. Farhi, *On the derivatives of the integer-valued polynomials*,
  https://arxiv.org/abs/1810.07560.
- L. Klingler and Y. Villanueva, *Rings of integer-valued polynomials and
  derivatives on finite sets*, Arch. Math. 100 (2013), 245--254,
  https://doi.org/10.1007/s00013-013-0495-2.

## 2. Second-line branches

### 2.1 Arithmetic Nullstellensatz and effective Bezout identities

This is relevant when several local or Hermite--Pade certificates must be
combined into an endpoint-one global certificate.  It gives explicit degree
and coefficient-height costs and is therefore a good diagnostic for whether a
multi-multiplier construction can remain below the quadratic budget.

The existing general bounds usually pay ambient degree/height and are not by
themselves subquadratic for the present structured matrix.  What is needed is
a sparse/confluent refinement that preserves the factorial and Toeplitz
structure.

- T. Krick, L. M. Pardo and M. Sombra, *Sharp estimates for the arithmetic
  Nullstellensatz*, https://arxiv.org/abs/math/9911094.

### 2.2 Parametric geometry of numbers

Roy's rigid systems convert possible successive-minimum profiles into a
combinatorial object.  This is useful for diagnosing the exceptional long
direction that homogeneous Siegel lemmas leave uncontrolled, and for designing
a structured transference statement.  It does not itself select the required
affine coset or endpoint coordinate.

- D. Roy, *On Schmidt and Summerer parametric geometry of numbers*,
  https://arxiv.org/abs/1406.3669.
- A. Poels and D. Roy, *Parametric geometry of numbers over a number field and
  extension of scalars*, https://arxiv.org/abs/2202.08642.

### 2.3 Smith theory, determinantal ideals, and p-adic Bockstein lifts

This branch is directly relevant to the local content of the jet matrix:
Fitting ideals measure gcds of maximal minors, Smith factors measure the exact
integral loss, and Bockstein maps measure failure to lift finite-field rank
through `p^2,p^3,...`.  General Smith/eigenvalue results are only templates;
the useful theorem must exploit the translated confluent-Pascal structure.

- M. Elsheikh and M. Giesbrecht, *Relating p-adic eigenvalues and the local
  Smith normal form*, https://arxiv.org/abs/1401.1773.

### 2.4 Harmonic analysis and structured observability

Large-sieve, uncertainty, and nonharmonic Fourier estimates can control how a
dual obstruction spreads across translated windows.  This is promising for
excluding a single Fibonacci-like long direction and for the same-object
Schur-angle excess.  A scalar spectral estimate is insufficient: the theorem
must retain Smith saturation and the literal block-Toeplitz window map.

## 3. Low-priority unless a new interface is supplied

Iwasawa/prismatic theory could organize repeated prime-power lifts only after
a genuine Frobenius or delta structure is constructed on the literal jet
module.  Langlands, automorphic forms, condensed mathematics, and random
matrix theory currently have no verified map to `CDR` or `AAC`.  They should
not displace the four direct programs above.

## 4. Recommended attack order

```text
1. CDR: derive the full discrete Sobolev kernel and endpoint asymptotics.
2. Prove l1/l2 delocalization for its extremal vector.
3. PAC-TCVP: compute the endpoint character on structured short dual vectors
   and retain it in the grade-one Jacobi theta coefficient.
4. Prove a phase-filtered theta-mass lower bound or a direct closest-vector
   construction for the single endpoint coset; do not use global covering.
5. In parallel, seek a same-object mixed-flow tube with
   `3/20<=gamma<3/4`; reject ordinary reselection beyond its `<1/10` depth.
6. Use p-orderings/Fitting ideals for the remaining local Bockstein and
   certificate-height control.
7. Use arithmetic Nullstellensatz solely for the final multi-certificate glue.
```

The main invention opportunity is therefore not another generic Siegel lemma
or another phase-blind transference theorem.  It is the coupling of a
**confluent discrete Remez theorem** to an **endpoint-phase anchored
theta/CVP theorem**, with the mixed-flow tube supplier as a separate
same-object analytic route.

## 5. Post-capacity correction: vector equilibrium is now the direct branch

The scalar positive-contact rectangle has now been ruled out by an explicit
dual capacity witness, and the common-factor `2 by 2` exterior-power model
has the same obstruction. Consequently the most relevant approximation-
theory branch is no longer scalar Christoffel optimization inside that
carrier. It is Hermite--Pade **vector equilibrium with genuinely different
component measures or phases**.

Primary starting points:

- S. P. Suetin, *On the equivalence of the scalar and vector equilibrium
  problems for a pair of functions forming a Nikishin system*,
  https://arxiv.org/abs/1906.04626. This is useful for converting a
  two-component interaction problem to a scalar problem on a Riemann
  surface, where a proposed signed cancellation can be tested exactly.
- S. P. Suetin, *On a new approach to the problem of the zero distribution
  of Hermite--Pade polynomials for a Nikishin system*,
  https://arxiv.org/abs/1805.07577. The harmonic external field on a
  two-sheeted surface is the closest established language for two different
  anchor phases.
- N. R. Ikonomov and S. P. Suetin, *Scalar equilibrium problem and the limit
  distribution of the zeros of Hermite--Pade polynomials of type II*,
  https://arxiv.org/abs/1910.11614. This supplies an asymptotic zero-
  distribution model for testing a type-II matrix carrier.
- R. Kozhan and M. Vaktnas, *Szego mapping and Hermite--Pade polynomials for
  multiple orthogonality on the unit circle*,
  https://doi.org/10.4171/JST/635. Its compatibility relations,
  Christoffel--Darboux identities, and determinantal representations are
  relevant if phases are placed on a circle rather than copied at one real
  endpoint.

These papers supply the correct variational and determinant frameworks, not
the missing theorem by themselves. Standard Nikishin/Angelesco interaction
energies can still add positive scalar costs. Every candidate must exhibit an
explicit vector potential whose marked anchor wedge stays nonsingular and
whose coefficient-height rate is zero or negative after conversion from
minors to entries. The common-density pair `P,xP` fails this test exactly.

The literal rank-two follow-up is negative: distinct densities tropicalize
to assignment maxima, while the Nikishin negative mutual energy would
require a cross-root resultant absent from the evaluation determinant.
These papers become actionable only after such a resultant-bearing identity
is realized integrally on the exponential jet module.

A separate literal interface audit shows an even earlier limitation. The
exponential jet problem is an incomplete type-I problem with multi-index
`(s,...,s,2)`, contact only `floor(s^2/2)`, and two independent marked anchor
fibers. Classical normal type I has contact `s^2+1` and one solution line.
After Borel transform, `z^r e^(jz)` becomes `r!/(w-j)^(r+1)`, requiring
derivatives of point masses rather than positive measures. Hence the cited
Nikishin/Angelesco results are methodology sources for a future confluent
non-Hermitian theory, not applicable theorems for the current module.

## 6. Determinant-native zero estimates and multiplicity theory

The cross-object Wronskian audit leaves a conditional height--multiplicity
window, but ordinary scalar dimension charging is too expensive. The closest
existing theories are:

- Yu. V. Nesterenko, *Measures of algebraic independence of numbers and
  functions*, https://www.numdam.org/article/AST_1987__147-148__141_0.pdf.
  Its differential-ideal induction is the primary template for turning a
  common differential system into a multiplicity estimate.
- P. Philippon, *Lemmes de zeros dans les groupes algebriques commutatifs*,
  https://www.numdam.org/item/BSMF_1986__114__355_0/. This supplies the
  algebraic-subgroup exceptional-set mechanism needed for the literal
  `G_a x G_m` exponential graph.
- G. Wustholz, *Multiplicity Estimates on Group Varieties*,
  https://doi.org/10.2307/1971514. Its Hilbert-function/intersection-theory
  framework is the strongest classical source for several differential
  directions on algebraic groups.
- S. Fischler and M. Nakamaye, *Connecting Interpolation and Multiplicity
  Estimates in Commutative Algebraic Groups*,
  https://arxiv.org/abs/1209.2354. The interpolation--multiplicity duality is
  directly relevant to converting an independent low-contact family into a
  determinant statement.
- G. Binyamini, *Sharp zero estimates for trajectories of polynomial vector
  fields*, https://arxiv.org/abs/2609.24148. This is a current sharp source
  for the differential-trajectory side and the role of Nesterenko's
  D-property.

None of these results can be inserted as a black box. Their published
complexity charges are ordinary degrees, Hilbert functions, or trajectory
degrees. The required new theorem must retain the common exponential anchor
and charge only the additional determinant/exterior complexity by
`o(sum N_l)`, while still excluding the monomial Wronskian counterexample.
The most plausible extra hypotheses are several arithmetic evaluation
points, a product-formula phase, and absence of a proper algebraic subgroup
compatible with every anchor.

## 7. Post-audit correction: what the classical zero estimates cannot supply

The low-contact lattice construction now supplies the independent integral
family with total height `o(t^4)`. The classical references remain useful
for exceptional-set structure, but their numerical charges do not close the
ledger. With row bidegrees `(t^2,t^2)`, the determinant has declared
bidegrees `(t^3,t^3)`, and the standard Hilbert charge is `Theta(t^6)` for
only `Theta(t^4)` contact. Even after degree cancellation, actual bidegrees
obey `(A_eff+1)(B_eff+1)>=ord_0(W)+1`, so a faithful Hilbert charge cannot
be `o(t^4)`.

Finitely many product-formula phases are also insufficient: anchor
normalization erases a common shift `T` from the exact monomial Wronskian,
whereas raw local divisibility is paid by the raw anchor height. Therefore
Philippon/Wustholz subgroup alternatives or a Nesterenko D-property are
necessary classifiers but not a complete estimate. The new literature
search should target primitive/common-factor-sensitive arithmetic
determinants, differential resultants, Fitting/Plucker invariants, and
intersection multiplicities charged by transverse defect rather than by
the ambient Hilbert function.

The subsequent audit puts a hard boundary on that search. Bost--Gillet--
Soule arithmetic Bezout and the D'Andrea--Krick--Sombra multiprojective
height theorem genuinely charge a divisor/curve intersection by a mixed
term such as `Av+Bu`. However the exponential trajectory is not algebraic;
an algebraic surrogate following its `M`-jet has
`(u+1)(v+1)>=M+1`. In the current balanced window the best possible mixed
charge is therefore at least `t^5`, above the `t^4` contact. Philippon--
Sombra Chow weights retain cycle multiplicity, Nakamaye's Dyson index needs
a full partial-derivative simplex rather than one `delta`-jet, and Fitting
support codimension does not bound determinant height. These theories remain
the correct ledgers for a genuinely transverse successor, but they exclude
the present common-point scalar Wronskian rather than close it.

Primary additions:

- Bost, Gillet, Soule, *Heights of projective varieties and positive Green
  forms*, JAMS 7 (1994), 903--1027.
- D'Andrea, Krick, Sombra, *Heights of varieties in multiprojective spaces
  and arithmetic Nullstellensatze*, arXiv:1103.4561, Corollary 2.61.
- Philippon, Sombra, *Geometrie diophantienne et varietes toriques*,
  Theorem 4.1 on Chow weights.
- Nakamaye, *Dyson's Lemma and a Theorem of Esnault and Viehweg*, Invent.
  Math. 121 (1995), Theorem 0.4 and Corollary 0.5.

## 8. Same-source differential Bezout and confluent Krylov boundary

Krick--Pardo--Sombra's arithmetic Nullstellensatz retains an outer
additive-degree factor and gives exponent `2.45` in the active parameters.
Effective differential Nullstellensatz bounds prolongation order rather
than integer multiplier height. Differential Chow forms and sparse
differential resultants control order and algebraic degree but not the
primitive Smith--Pluecker certificate quotient. Ruppert--Gao differential
factorization supplies a useful kernel presentation, while its generic
determinant bounds retain degree-times-height loss.

The correct new object is the confluent Krylov/Hermite matrix of the cyclic
`D`-module generated by one `P`, with separated spectrum `0,...,B`, followed
by polynomial-gcd and Smith-content removal. A useful import would be a
fraction-free Popov/Smith pivot-product theorem whose total height is
charged once globally. None of the audited sources states that theorem.
The fixed-node Veronese counterexample also requires any candidate to use
the active anisotropy `B<<K` or the growing relation-conditioned orbit.

Primary sources for this boundary are Krick--Pardo--Sombra
`arXiv:math/9911094`, Gustavson--Kondratieva--Ovchinnikov
`arXiv:1411.1000`, Gao--Li--Yuan `arXiv:1009.0148`, Li--Yuan--Gao
`arXiv:1111.1084`, and Ruppert `arXiv:math/9808021`.

The two-node audit adds a routing constraint: multihomogeneous resultant
and determinant-of-cohomology formulas correctly preserve the intersection
degrees `g_U q_3` and `g_V q_2`; changing from Sylvester to an ordinary
Koszul mapping cone cannot lower them. Therefore future literature search
should exclude generic joint-resultant bounds and target primitive content
theorems for an unsplit, oversampled confluent Krylov complex over the
curve coordinate ring.

The fraction-free/structured-linear-algebra audit adds Bareiss,
Beckermann--Labahn--Villard, Kannan--Bachem, modern Smith multipliers,
minimal approximant bases, and displacement-rank solvers as representation
tools only. Their theorems control minors, pivot degrees, bit complexity, or
field-operation counts; none gives an additive primitive integral pivot-
height bound. They become useful only after a separate theorem places
common spectral/contact factors in the Smith determinantal divisor.

## 9. Hermitian quotient metrics and determinant-line routing

Bost--Kunnemann admissible Hermitian exact sequences give the correct
language for the curve quotient: a saturated sublattice carries the
orthogonal quotient metric and arithmetic determinant degree is additive;
finite torsion is a separate Smith/index term. Knudsen--Mumford determinant
lines, Bismut--Gillet--Soule anomaly formulas, arithmetic Riemann--Roch, and
Reidemeister/analytic torsion organize the same comparison, but do not by
themselves bound a `P`-dependent Macaulay angle.

For canonical monic graph relations the needed local estimate is elementary
and sharper. The high block is an identity, the sequence is saturated, and
a Schur complement shows that changing between two comparable metrics
costs at most `0.5 log(beta/alpha)` in an adjacent primitive quotient, once
and without a rank factor. Fixed `G` has `log kappa=O_G(E)`. This permits the
missing intrinsic bound to be sought in a convenient `L2`, Bergman,
balanced, or Quillen-compatible metric, provided its comparison with the
coefficient metric stays subcritical. The literature search should now
target the remaining `P`-dependent adjacent determinant and finite Smith
orbit, not generic mapping-cone torsion.

## 10. Local Smith routing: saturated kernels before sieve theory

The finite adjacent ratio has the exact form
`Delta_(r+1)([c;B])/Delta_r(B)=gcd(c(ker_Z B))`. Accordingly, local analysis
must reduce the saturated integral kernel modulo `p^e`; the full modular
kernel can be larger at primes dividing `Delta_r(B)`. Chebotarev and large-
sieve arguments can restrict good-prime rank drops, but cannot bound deep
valuation at the remaining small primes. Fitting ideals package the same
identity without supplying its height bound.

The useful search target is therefore constructive: Hermite/Padé or
fraction-free syzygy methods that output one exact deleted-row kernel vector
with a small nonzero constant-row return. Complete confluent reconstruction
has return gcd one, while the fixed-orbit model `P=Z^d` has return `d!` and
already meets the subcritical logarithmic scale. Any p-adic method should
be judged by whether it controls this exact return through all `p^e`, not
merely by square-free bad-prime density.

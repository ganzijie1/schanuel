# T4-R2 primary-literature audit for the two remaining gaps

Date: 2026-11-27

## 1. Verdict

This audit searched for primary results that could directly supply one of the
following missing inputs:

1. a prime-by-prime, multiplicity-sensitive Smith theorem for the actual
   confluent Hermite evaluation matrix;
2. a determinant-line comparison under acyclic stabilization whose Hermitian
   anomaly is uniformly subcritical;
3. uniform dual nonresonance for the explicit, growing exponential-polynomial
   Taylor matrix.

No cited theorem directly supplies any of the three inputs.  The literature
does supply useful interfaces, but each stops at a precisely identifiable new
lemma.

For the two requested production endpoints, the result is therefore exactly:

```text
FILTERED_BOCKSTEIN_TO_SMITH_CARRY_PRIMARY_BRIDGE     NOT FOUND
GLOBAL_WEIGHTED_GRAM_CONDITION_NUMBER_PRIMARY_BOUND NOT FOUND
```

Here “not found” is deliberately stronger than “a nearby formalism exists.”
Bhargava gives local factorial/value-interpolation data but no filtered
Bockstein-to-confluent-Smith carry theorem.  BGS gives an exact metric anomaly
identity but no bound for the condition number of the production weighted
Gram comparison.  Neither may be cited as closing the corresponding gap.

```text
BHARGAVA_P_ORDERING_CONTROLS_ORDINARY_VALUE_DENOMINATORS     YES
BHARGAVA_IMPLIES_CONFLUENT_HASSE_SMITH_INTERLACING           NO
CONFLUENT_VANDERMONDE_DETERMINANT_DETERMINES_FULL_SMITH      NO
BGS_GIVES_CANONICAL_DETERMINANT_LINE_AND_ANOMALY_FORMULA     YES
ACYCLIC_STABILIZATION_IS_AUTOMATICALLY_ISOMETRIC             NO
BGS_GIVES_SUBCRITICAL_UNIFORM_ANOMALY_BOUND                  NO
MATVEEV_APPLIES_TO_GENERAL_TAYLOR_MATRIX_DUAL_COORDINATES    NO
METRIC_EXTREMALITY_GIVES_POINTWISE_EFFECTIVE_NONRESONANCE    NO
BANASZCZYK_SUPPLIES_ARITHMETIC_DUAL_MINIMUM                  NO
DIRECT_PRIMARY_SUPPLIER_FOR_EITHER_ACTIVE_GAP_FOUND          NO
SCHANUEL_PROVED                                              NO
```

The positive outcome is a sharper research specification.  The arithmetic
gap needs a **confluent p-ordering theorem**, not ordinary p-ordering alone.
The determinant-line gap needs an **isometric or quantitatively conditioned
stabilization**, not algebraic acyclicity alone.  The covering gap needs an
**effective pointwise dual separation theorem for the actual matrix family**,
not a metric almost-everywhere theorem.

## 2. Primary sources and local copies

The following original papers or author/institutional copies were checked.
Local copies are under `literature/targeted-primary-2026-11-27/`.

* Manjul Bhargava, *P-orderings and polynomial functions on arbitrary subsets
  of Dedekind rings*, J. Reine Angew. Math. 490 (1997), 101--128,
  [DOI record](https://doi.org/10.1515/crll.1997.490.101) and
  [EuDML record](https://eudml.org/doc/153942).  The publisher scan was not
  downloaded from the available endpoints; only the official bibliographic
  record is used below.
* Jean-Michel Bismut, Henri Gillet, and Christophe Soule,
  *Analytic torsion and holomorphic determinant bundles III: Quillen metrics
  on holomorphic determinants*, Comm. Math. Phys. 115 (1988), 301--351,
  [author copy](https://www.imo.universite-paris-saclay.fr/~jean-michel.bismut/Bismut/1988b.pdf).
* Jean-Michel Bismut, Henri Gillet, and Christophe Soule,
  *Analytic torsion and holomorphic determinant bundles I: Bott-Chern forms
  and analytic torsion*, Comm. Math. Phys. 115 (1988),
  [author copy](https://www.imo.universite-paris-saclay.fr/~jean-michel.bismut/Bismut/1988.pdf).
* E. M. Matveev, *An explicit lower bound for a homogeneous rational linear
  form in logarithms of algebraic numbers II*, Izv. Math. 64 (2000),
  1217--1269, [MathNet original](https://www.mathnet.ru/eng/im314).
* Dmitry Kleinbock and Grigory Margulis, *Flows on homogeneous spaces and
  Diophantine approximation on manifolds*, Ann. Math. 148 (1998), 339--360,
  [Annals record](https://annals.math.princeton.edu/1998/148-1/p17) and
  [author copy](https://people.brandeis.edu/~kleinboc/Pub/fldajournal.pdf).
* Vanni Noferini and Gerald Williams, *Smith forms of matrices associated with
  polynomials*, J. Algebra 587 (2021), 1--19,
  [institutional copy](https://repository.essex.ac.uk/30948/).
* Wojciech Banaszczyk, *New bounds in some transference theorems in the
  geometry of numbers*, Math. Ann. 296 (1993), 625--635,
  [publisher record](https://doi.org/10.1007/BF01445125).

## 3. Prime-by-prime p-ordering and confluent Smith invariants

### 3.1 What Bhargava actually supplies

For a prime ideal `P` and a subset `S` of a Dedekind domain, a `P`-ordering
chooses each new element by minimizing the `P`-valuation of the product of
its differences from the previous elements.  The resulting `P`-sequence is
independent of the choice of ordering.  Combining the local sequences gives
generalized factorial ideals and regular bases for rings of integer-valued
polynomials.

For `S=Z` and the consecutive ordering, this recovers

\[
 v_p(n!)=\sum_{j\geq1}\left\lfloor {n\over p^j}\right\rfloor .
\]

This is directly useful for ordinary Newton interpolation and for bounding
denominators one prime at a time.  It validates the local language already
used in the Smith-budget work.

### 3.2 Why it does not close the confluent gap

The active matrix records several Hasse derivatives at each node and mixes
two spectral directions.  Ordinary `P`-ordering minimizes products of
pairwise node differences for **value evaluation**.  The cited theorem does
not state:

* a derivative-multiplicity or divided-power `P`-ordering;
* the Smith factors of a confluent Hermite matrix;
* an interlacing law between successive multiplicity levels;
* compatibility of such local factors with the rank-two mixed-direction
  quotient used by the Roy packet.

The standard confluent Vandermonde determinant only gives the sum of the
`p`-valuations of all Smith factors.  It cannot recover their distribution.
For example, over `Z`,

\[
 \operatorname{diag}(1,p^2),\qquad \operatorname{diag}(p,p)
\]

have the same determinant valuation `2` but different Smith spectra.  Thus a
determinant formula plus a generalized factorial is not the requested
interlacing theorem.

Noferini--Williams prove Smith-form reductions for matrices of the form
`f(C_g)` over an elementary divisor domain and identify a last nonzero
determinantal divisor with a resultant.  Confluent Vandermonde matrices enter
their treatment of multiple roots after scalar extension, but their theorem
does not compute the Smith form of the integral confluent Hermite evaluation
matrix.  It therefore does not bridge the missing implication.

### 3.3 Exact new theorem that would be usable

A usable supplier must prove, for the actual divided-power jet matrix
`H(S,m)` and every prime `p`, bounds on each determinantal ideal

\[
 v_p(\Delta_j(H(S,m)))
\]

that are stable when the multiplicity `m` is raised level by level.  The
needed output is an upper bound for the relevant largest invariant factor or
rank-one quotient, not merely `v_p(det H)`.  It must also survive the
rank-two curve quotient.  This is a new confluent-p-ordering lemma; none of
the checked primary sources states it.

## 4. Determinant lines, acyclic stabilization, and metric anomaly

### 4.1 What Bismut--Gillet--Soule supplies

BGS III constructs Quillen metrics on determinant bundles for proper
holomorphic, locally Kahler fibrations with Hermitian holomorphic data.  Its
anomaly theorem expresses the change of Quillen norm under changes of fibre
metric and bundle metric through integrals of Bott--Chern secondary classes.
The exact-sequence results identify the analytic determinant section with the
Knudsen--Mumford section and express its norm through analytic torsion.  BGS I
gives the corresponding additivity/transgression formalism for exact
complexes.

This is a genuine structural match to the desired slogan: determinant-line
identifications are canonical, while the metric comparison is an explicit
secondary invariant.  It supports keeping the algebraic determinant line and
the Archimedean owner cost in separate ledgers.

### 4.2 Why acyclicity is not enough

The BGS anomaly formula is an identity, not a uniform smallness theorem.  In
the finite-dimensional two-term acyclic complex

\[
 0\longrightarrow \mathbf C\mathop{\longrightarrow}^{a}\mathbf C
 \longrightarrow0,
\]

the determinant line is canonically trivial algebraically, but the metric
torsion contains `log|a|` (up to the harmless sign convention for which norm
is inverted).  Scaling `a` makes this arbitrarily large.  Hence

```text
acyclic or contractible != isometric owner-neutral.
```

For a rank-`r` diagonal differential, the anomaly is the sum of logarithms of
its singular values.  A stabilization can only be declared subcritical after
controlling that singular-value sum.  Algebraic `Cone(id)` has zero cost in
orthonormal compatible bases; a nonunitary comparison or a cone with growing
differential does not.

There is also a hypothesis mismatch.  The current object is a finite integral
Roy/Hasse chain, not yet a proper holomorphic locally Kahler fibration with a
specified Hermitian bundle complex.  Even after constructing such a
realization, one would still need to estimate the Bott--Chern and torsion
integrals by `o(N^u)`.  BGS does not give that estimate without geometric
curvature, metric, and spectral bounds supplied separately.

### 4.3 Usable replacement target

Either of the following would be sufficient:

1. an explicit based chain contraction whose comparison matrices and
   inverses have total `log` singular-value cost `o(N^u)`; or
2. a geometric realization satisfying uniform curvature/injectivity-radius
   and small-spectrum estimates from which the BGS anomaly integral and
   analytic torsion are `o(N^u)`.

The first target is much closer to the finite matrix problem.  BGS is an
accounting framework for the second, not an automatic bound.

In particular, the desired global weighted-Gram statement would have to
control

\[
 \log\kappa(G_N)=o(N^u)
\]

or, more precisely, the sum of logarithms of the singular values actually
entering the determinant-line comparison.  No checked primary theorem gives
this for the Roy/Hasse weighted Gram matrix.  This endpoint is `NOT FOUND`,
not a consequence of the Quillen anomaly formula.

## 5. Exponential-polynomial Taylor dual nonresonance

The covering audit requires, for the normalized Taylor matrix `A`,

\[
 \operatorname{dist}(A^Tq,\mathbf Z^r)
 \geq \exp(-N^{d+o(1)})
 \quad(0<\|q\|\leq\exp(N^{u+o(1)})),
\]

with `d=1` and `u=17/15`.

### 5.1 Matveev

Matveev treats a nonzero linear form

\[
 b_1\log\alpha_1+\cdots+b_n\log\alpha_n
\]

where the `alpha_i` are algebraic numbers in a fixed number field and the
`b_i` are rational integers.  The lower bound depends on `log B`, the field
degree, and a product of logarithmic-height terms.  This is powerful for a
fixed logarithmic linear form, but a coordinate of `A^Tq-p` in the current
problem is not supplied as such a form: Taylor translation produces powers
and products of logarithmic/transcendental data, the dimensions grow, and
the matrix depends on `N`.

Even under the favorable unsupported reduction to a fixed number of
logarithms of controlled height, `log B=N^{u+o(1)}` naturally gives an
exponent on the `N^u` scale.  It does not imply the larger separation
`exp(-N^{d+o(1)})` when `d<u`.  If the number of logarithms grows, Matveev's
dimension-dependent constants further worsen the estimate.

### 5.2 Kleinbock--Margulis

Kleinbock--Margulis prove metric strong extremality for nondegenerate
manifolds by quantitative nondivergence of flows on homogeneous spaces.  The
quantifiers are almost-everywhere in the manifold parameter.  The current
problem asks for an effective, uniform bound at one explicit and
`N`-dependent Taylor matrix, through an exponentially large frequency range.
No genericity measure, effective exceptional-set avoidance, or uniform
nondegeneracy constants for this sequence have been proved.  Therefore the
metric theorem cannot be specialized to the required pointwise inequality.

### 5.3 Banaszczyk

Banaszczyk's transference theorem converts a lower bound for the shortest
dual vector into an upper bound for a primal covering radius.  It does not
prove the arithmetic lower bound for that dual vector.  Thus it remains the
correct final geometric interface but supplies none of the missing
nonresonance.

### 5.4 Exact new theorem that would be usable

One needs a theorem tailored to the actual family `A_N`, proving either the
displayed dual separation directly or an effective exceptional-set theorem
plus an independent proof that every `A_N` avoids the exceptional set with
the required margin.  A fixed-dimensional logarithmic-form theorem or an
almost-everywhere extremality statement is not enough.

## 6. Consequence for the proof program

The checked literature changes the routing, but does not close a gap:

* continue the arithmetic branch by constructing a divided-power/confluent
  `p`-ordering and bounding the relevant determinantal ideals, with the
  existing consecutive-node Hermite bound as the base case;
* treat determinant stabilization as a conditioned-metric problem and record
  the singular-value/torsion cost explicitly; do not infer metric neutrality
  from acyclicity;
* do not spend further effort applying generic transference until an
  arithmetic theorem for `dist(A_N^Tq,Z^r)` is available.

The accompanying checker verifies the downloaded-source manifest, the
Legendre valuation recovered by consecutive p-ordering, the equal-determinant
but unequal-Smith counterexample, the unbounded metric anomaly of an acyclic
scalar complex, and the strict exponent mismatch `d<u`.

Run:

```powershell
python computations/check_t4_r2_primary_literature_two_gap_audit.py
```

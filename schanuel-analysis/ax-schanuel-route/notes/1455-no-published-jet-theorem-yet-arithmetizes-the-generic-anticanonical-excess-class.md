# No published jet theorem yet arithmetizes the generic anticanonical excess class

## 1. Question and verdict

Note 1439 audited Philippon's scalar small-value criterion, Massold's
tangent-derivative criterion, and a representative arithmetic slope setup.
Note 1453 subsequently identifies the intrinsic excess line on the smooth
minimal locus `U` as

\[
             L_{\rm exc}\simeq\omega_U^{-1}.                 \tag{1.1}
\]

The present note audits the strongest adjacent primary literature through
December 2026: exponential and jet Ax--Schanuel theorems, foliated principal
bundles, unlikely intersections, arithmetic formal germs and jet spaces,
directional multiplicity estimates, and the new global trajectory zero
estimate of Binyamini--Salant.

The verdict is precise:

> No located published theorem takes a nonzero class in
> `omega_U^(-T)` (equivalently the generic transverse principal-parts class)
> at the transcendental generic point, assigns it an adelic height or a
> Liouville lower bound, and returns either a scalar small-value contradiction
> or a positive-dimensional exponential germ.

There are, however, two genuine partial interfaces.  Directional group
multiplicity estimates consume jets along a fixed Lie subalgebra, and Bost's
slope method consumes first nonzero Taylor coefficients of an arithmetic
formal germ based at a closed algebraic point.  The exact failures of those
interfaces determine the next theorem that would be useful here.

## 2. Ax--Schanuel and its jet refinements are analytic-incidence theorems

Ax's exponential theorem starts with nonconstant solutions of

\[
                       Dy=yDx                                  \tag{2.1}
\]

in a differential field and bounds the transcendence degree by the rank of
the derivative matrix.  With all coordinates constant, the differential rank
is zero.  Thus it cannot manufacture a germ from finite transverse contact at
one constant complex point.

The same boundary remains in the modern geometric formulations.  Theorem A
of Blazquez-Sanz--Casale--Freitag--Nagloo assumes an *already existing*
irreducible analytic subvariety

\[
                  \mathcal V\subset V\cap\mathcal L           \tag{2.2}
\]

inside the intersection of an algebraic variety with a horizontal leaf.  If
the intersection has excess dimension, its projection is special.  An exact
order-`T` class

\[
 I_{\Delta}^{T}/I_{\Delta}^{T+1}\ne0                          \tag{2.3}
\]

does not provide `mathcal V`: isolated contact can have arbitrarily high
finite order.  Moreover their Theorem A assumes a sparse Galois group, and the
paper explicitly notes that algebraic tori are not sparse, so the general
principal-bundle theorem is not by itself an exponential-torus replacement
for Ax.

Chiu's jet Ax--Schanuel theorem likewise starts with the analytic set `W_k`
of actual `k`-jets of local liftings of a period map.  Its Theorem 1.2 and
Corollary 1.4 turn an anomalously small Zariski closure of an analytic family
of such jets into a weakly special containment.  They do not attach an
arithmetic norm to an isolated conormal vector.  Noguchi's 2026 Theorems 1.3
and 1.6 concern a nondegenerate entire curve

\[
       \widehat{\operatorname{ex}}_A f:\mathbf C
             \longrightarrow A\times\operatorname{Lie}(A)    \tag{2.4}
\]

and its global jet lifts.  The output is a Nevanlinna characteristic/counting
inequality.  It neither supplies an entire curve through our prescribed point
nor gives a pointwise arithmetic lower bound at that point.

Consequently, derivative or jet Ax--Schanuel becomes applicable only *after*
one has promoted compatible finite jets to a formal/analytic exponential
germ.  It does not perform that promotion.

Primary sources:

- J. Ax, [*On Schanuel's conjectures*](https://annals.math.princeton.edu/1971/93-2/p03).
- D. Blazquez-Sanz, G. Casale, J. Freitag, J. Nagloo,
  [*A differential approach to Ax--Schanuel, I*, Theorem A](https://arxiv.org/abs/2102.03384).
- K. C. T. Chiu,
  [*Ax--Schanuel with derivatives for mixed period mappings*, Theorem 1.2
  and Corollary 1.4](https://arxiv.org/abs/2110.03489).
- J. Noguchi,
  [*Analytic Ax--Schanuel Theorem for semi-abelian varieties and Nevanlinna
  theory*, Theorems 1.3 and 1.6](https://arxiv.org/abs/2203.00470).

## 3. Unlikely-intersection results do not supply the missing arithmetic input

Geometric unlikely-intersection theorems use Ax--Schanuel to classify or
force special subvarieties once an atypical analytic/algebraic intersection
has been produced.  For example, the likely-intersections theorem of
Eterovic--Scanlon assumes an Ax--Schanuel property and persistent dimension
inequalities, then proves density of special intersections.  Its hypotheses
and conclusions are incidence-theoretic; they contain no coefficient height,
norm of a principal-parts vector, or lower bound at a specified embedding.

Thus these results can classify the obstruction produced by a successful
zero estimate, but they cannot turn (1.1) into that obstruction.

Primary source: S. Eterovic and T. Scanlon,
[*Likely intersections*](https://arxiv.org/abs/2211.10592).

## 4. Directional multiplicity estimates consume jets, but only fixed Lie directions

This is the closest positive interface on the geometric side.  In
Huicochea's Theorems 1.1--1.4, one fixes an algebraic group `G`, a Lie
subalgebra

\[
                     \mathfrak b\subset\operatorname{Lie}G,   \tag{4.1}
\]

and uses its universal enveloping algebra to define
`ord_g(mathfrak b,P)`.  High order at every point in a finite product set
produces an obstruction subvariety or, under additional normality
hypotheses, an algebraic subgroup.  Hence an ordinary scalarization is not
needed before applying the multiplicity theorem: the collection of
directional derivatives is legitimate input.

It still does not accept the class of Notes 1439 and 1453 for three separate
reasons.

1. `mathfrak b` is one fixed translation-invariant Lie direction.  The normal
   direction to `Delta_V` inside `V x V` is governed by `T_v V` and varies
   with `v`; for a general minimal locus it is not the restriction of a fixed
   Lie subalgebra of the ambient group.
2. The theorem assumes vanishing of *all* operators of order at most `T`
   along that fixed direction at a finite translate set.  A single nonzero
   class in `I_Delta^T/I_Delta^(T+1)` records exact local contact, not this
   translate packet.
3. The conclusion is an algebraic obstruction variety and a degree
   inequality.  There is no adelic norm or scalar lower bound.  Enlarging the
   coefficient field to contain the transcendental point makes the geometric
   theorem formally applicable in some special cases, but erases precisely
   the number-field height needed by Philippon.

The ordinary commutative-group interpolation/multiplicity theorem of
Fischler--Nakamaye has the same boundary: its evaluation map uses fat
neighborhoods at a finite subset of the algebraic group and its output is
injectivity/surjectivity or a subgroup obstruction, not a specified-embedding
lower bound.

Primary sources:

- M. Huicochea, [*On the multiplicity estimates*, Theorems
  1.1--1.4](https://arxiv.org/abs/1511.09145).
- S. Fischler and M. Nakamaye,
  [*Connecting Interpolation and Multiplicity Estimates in Commutative
  Algebraic Groups*, Propositions 3.1--3.3](https://arxiv.org/abs/1209.2354).

## 5. Polynomial-vector-field estimates consume tangent jets, not generic conormal height

Binyamini's multiplicity theorem bounds

\[
             \operatorname{mult}^{\xi}_{p}P             \tag{5.1}
\]

for the restriction of a polynomial `P` to the trajectory of a fixed
polynomial vector field `xi` through a nonsingular point, provided `P` is not
identically zero on that trajectory.  This is a powerful tangent zero
estimate, but its input is a scalar polynomial restricted to a pre-existing
one-dimensional trajectory.  It does not evaluate a normal class to a
varying subvariety.

The 2026 theorem of Binyamini--Salant is a genuine strengthening relevant to
the arithmetic question.  Under a global (or arithmetic) D-property for an
algebraic polynomial vector field and a Zariski-dense analytic trajectory,
it bounds the global order and the number of zeros in a compact disk in terms
of degree and logarithmic height.  Corollary 64 also gives a lower bound for
an algebraic polynomial along the trajectory *outside a union of small
disks*.

This still does not give the required bridge:

- the object is `P(gamma(z))`, not a vector in the conormal fiber of `V`;
- the trajectory and global D-property must already be available;
- the lower bound is attained away from an exceptional disk union and need
  not hold at the prescribed center `z=0`;
- the theorem controls tangent restriction to `gamma`, whereas our surviving
  class is transverse to `Delta_V`.

It may become useful after a future theorem constructs a Zariski-dense
algebraic-ODE trajectory on which a fixed contraction of (1.1) remains
nonzero.  It does not construct that contraction or trajectory.

Primary sources:

- G. Binyamini, [*Multiplicity Estimates: a Morse-theoretic approach*,
  Corollary 1 and Theorems 6--7](https://arxiv.org/abs/1406.1858).
- G. Binyamini and Y. Salant,
  [*Sharp zero estimates for trajectories of polynomial vector fields*,
  Theorem 1 and Corollary 64](https://arxiv.org/abs/2609.24148).

## 6. Bost--Herblot slope theory is closest, but its center must be algebraic

Bost's arithmetic algebraization criterion is built from exactly the type of
filtered evaluation map one would like to imitate.  For a smooth formal germ
`Vhat` in the completion of a variety `X` at a rational point `P`, a global
section vanishing to order `i` has first coefficient in a symmetric power of
the cotangent/tangent line at `P`.  The maps are morphisms of adelically
normed vector bundles, so their heights enter the slope inequality.

Theorem 6.1 of Bost assumes:

\[
 X/K,\qquad P\in X(K),\qquad
 \widehat V\subset\widehat X_P\text{ smooth and }A\text{-analytic}, \tag{6.1}
\]

together with a Liouville condition at one place, and concludes that the
formal germ is algebraic.  Bost--Chambert-Loir Theorem 6.1 requires the same
arithmetic center and positivity of the canonically normed tangent line.
Herblot allows closed, not necessarily rational, points, but their residue
fields are still number fields; her Theorem 6.1 assumes smooth
`alpha_j`-arithmetic formal curves at those closed points and a finite-order
uniformization.  Druel's 2024 extension to separatrices likewise starts at
`P in X(K)` and proves `A`-analyticity under a `p`-curvature hypothesis.

These are not cosmetic assumptions.  They provide the `O_K`-lattice and the
finite-place norms of the jet target.  At the selected transcendental generic
point `eta`, the fiber of `omega_U^(-T)` is only a complex line.  It has no
Arakelov degree and no product-formula lower bound.  Moving to an algebraic
closed point `P in U(Qbar)` changes the problem: the formal exponential leaf
through `P` does not encode the original value at `eta`, and the derived
excess line gives only first-order tangency, not a formal invariant leaf
inside `V`.

Accordingly, this literature validates the *shape* of the missing theorem but
does not supply it.

Primary sources:

- J.-B. Bost, [*Evaluation maps, slopes, and algebraicity criteria*,
  Theorems 6.1 and 7.1](https://www.imo.universite-paris-saclay.fr/~jean-benoit.bost/Accueil_files/ICM06BostDef.pdf).
- J.-B. Bost and A. Chambert-Loir,
  [*Analytic curves in algebraic varieties over number fields*, Theorem
  6.1](https://arxiv.org/abs/math/0702593).
- M. Herblot, [*Algebraic points on meromorphic curves*, Theorem
  6.1](https://webusers.imj-prg.fr/~mathilde.herblot/publi/SL.pdf).
- S. Druel, [*A-analyticity of separatrices of foliations*, Theorem 1.1 and
  Corollary 1.2](https://arxiv.org/abs/2407.01105).

## 7. Arithmetic jet spaces are local finite-place formalisms

Buium--Borger arithmetic jet spaces replace ordinary derivatives by
`p`-derivations and truncated power-series rings by Witt vectors.  They
produce canonical `p`-adic jet spaces, differential characters, and filtered
F-isocrystals.  These constructions may organize finite-place divisibility
of a future contraction of (1.1), but the cited theorems do not attach a
global Arakelov height to a conormal vector at a transcendental complex point
and do not state a Philippon-type algebraic-independence criterion.

Primary sources:

- J. Borger and A. Buium,
  [*Differential forms on arithmetic jet spaces*](https://arxiv.org/abs/0908.2512).
- A. Bertapelle, E. Previato, A. Saha,
  [*Arithmetic jet spaces*](https://arxiv.org/abs/2003.12269).

## 8. Exact usable interface and the remaining theorem

The literature audit gives the following exact division of labor.

| Available theorem | What it can consume | What is missing here |
|---|---|---|
| Ax / jet Ax--Schanuel | an actual nonconstant differential solution or analytic jet family | promotion of compatible finite transverse jets to a germ |
| foliated Ax--Schanuel | a positive-dimensional analytic component of a leaf intersection | finite high contact is not an analytic component; tori are not sparse in the general theorem |
| directional group multiplicity | all jets along one fixed Lie subalgebra at many translates | the varying normal distribution of `Delta_V` and an arithmetic lower bound |
| trajectory zero estimates | a scalar polynomial on a fixed algebraic-ODE trajectory | a nonzero bounded-height contraction at the prescribed center |
| Bost--Herblot slopes | an arithmetic formal germ based at an algebraic closed point | an adelic lattice at the transcendental generic point |
| arithmetic jet spaces | finite-place Witt/`p`-jet data | a global specified-embedding small-value criterion |

Combining Notes 1439 and 1453, a sufficient new result can now be stated more
intrinsically.

> **Generic anticanonical jet criterion.**  Let `U` be the smooth minimal
> exceptional locus over a number field and let
> `L_exc = omega_U^(-1)` be equipped with the boundary lattice determined by
> an integral compactification.  A sequence of nonzero generic sections in
> `L_exc^T tensor L^D`, with controlled global degree/height and sufficiently
> small norm at the selected embedding, should imply either a Philippon-type
> dimension lower bound or a positive-dimensional horizontal exponential
> germ through the selected point.

No theorem above has this statement.  To reduce it to existing results it is
enough to construct one of the following additional bridges:

1. a bounded-height `K`-linear contraction of `omega_U^(-T)` whose value at
   the selected point retains the analytic smallness;
2. a fixed algebraic Lie subdistribution and a translate packet realizing
   the varying conormal jets, so a directional multiplicity theorem applies;
3. an arithmetic formal section over a number-field base whose generic fiber
   specializes to the selected exponential point and whose jet lattice has
   the required positive Arakelov slope;
4. compatible jets of unbounded order with a quantitative convergence bound,
   yielding an actual horizontal germ to which Ax--Schanuel applies.

The first and third options are the adelic anticanonical-slope problem isolated
in Note 1453.  The second would be a new rigidity theorem for the Gauss map of
the minimal locus.  The fourth is a genuine finite-jet-to-germ theorem; no
finite-order Ax--Schanuel statement supplies it automatically.

No checker is attached.  The assertions audited here concern the hypotheses
and outputs of primary theorems rather than a finite algebra identity.

# Research map for the anchored integer-height inequality

Date: 2026-11-28

## Current decision after exact audits

The literature branches below no longer have equal status.  Exact
computations and all-`s` arguments now separate the finite-place and
Archimedean parts as follows.

```text
ENDPOINT_INTEGRAL_SOLVABILITY_FOR_ALL_S:            PROVED
PROJECTED_KERNEL_PRIMITIVE_FOR_ALL_S:                PROVED
MARKED_RELATIVE_MAXIMAL_MINOR_CONTENT:               ONE
RATIONAL_SHIFTED_POPOV_DEGREE_STAIRCASE:             VERIFIED
STANDARD_POPOV_ANCHOR_HAS_SUBQUADRATIC_HEIGHT:        FALSE_IN_DATA
KAWASHIMA_2025_DIRECT_ROW_HAS_CORRECT_ORDER_CAPS:     VERIFIED
KAWASHIMA_SINGLE_ROW_GRADE_ONE_FOR_S_GE_3:            FALSE
KAWASHIMA_ADJACENT_N_GRADE_ONE_S3_TO_S10:             FALSE
KAWASHIMA_FULL_PACKET_SATURATED_GRADE_ONE:             PROVED
KAWASHIMA_FULL_PACKET_SHORT_BEZOUT_HEIGHT_o_S2:        OPEN
FINITE_S_SHORT_DUAL_ENDPOINT_OBSTRUCTION:             PROVED_S4_TO_S10
CORNER_Q_UPPER_EXP_MINUS_POINT_TWO_S2:                 PROVED
ASYMPTOTIC_QUADRATIC_ENDPOINT_LOWER_BOUND:             PHASE_OPEN
ORDINARY_TOTAL_POSITIVITY_PROVES_CORNER_SIGN:          FALSE
HALF_QUADRATIC_CORNER_WEIGHT_RANGE_S4_TO_S12:          EXACT
ALL_S_HALF_QUADRATIC_CORNER_WEIGHT_RANGE:              OPEN
```

A subsequent explicit-family audit sharpens the last line.  With

```text
xi_s=(I-A_s^t(A_sA_s^t)^(-1)A_s)e_(s-1,s-1),
```

`xi_s` belongs to the dual lattice for every `s`.  It is the strongest
coordinate projection for `4<=s<=10` and gives a positive normalized height
lower exponent for `5<=s<=10`.  Its norm is a complementary discrete
Sobolev Christoffel quantity.  Its phase is the fractional part of the
corner minimum-norm extrapolation weight.  Exact arithmetic proves that the
weight lies strictly in `(0,1/2)` on `4<=s<=12` (and a separate corner-only
computation extends the same finite observation through `s=14`), so the
phase equals the weight on that range.  The leading
question is now whether this analytic gap has a positive limit inferior.

The resulting priority classification is:

| priority | branch | exact role now |
|---|---|---|
| A | signed growing-order Sobolev/Christoffel kernels | prove the corner weight sign and `log(1/w_s)=o(s^2)` |
| A | marked affine geometry of numbers / Bost extensions | bound the specified endpoint coset, not the worst coset |
| A | prime-adaptive Kawashima/PM-Basis saturation | construct a grade-one representative with short local Bezout lifts |
| B | multiple orthogonality and nearest-neighbour recurrences | expose a low-complexity transition law for the full packet |
| B | confluent potential theory and Schur large deviations | optimize the already proved norm exponent and seek signed boundary control |
| B | p-orderings and generalized factorials | organize derivative denominators prime by prime |
| C | arithmetic Nullstellensatz, generic Siegel, generic Smith form | benchmarks only; their generic height loss is supercritical |
| C | Langlands, Iwasawa, automorphic and harmonic analysis | useful only after a concrete representation of this marked affine class is found |

The `A` branches touch the missing inequality directly.  The `B` branches
can supply structure needed by an `A` theorem.  The `C` branches do not
currently provide a direct height estimate for this matrix family.

Thus Smith/Fitting theory has settled the existence of a primitive marked
class, but it does not provide a small representative of that class.  The
binding issue is now Archimedean and phase-sensitive: determine whether the
specific endpoint extension class has distance `exp(o(s^2))` from the kernel
lattice.  The first eight short LLL dual-basis rows at every `4<=s<=10` have
nonzero endpoint phase, and exact members among them give quadratic-scale
finite-`s` lower bounds.  These are rigorous certificates at each tested
`s`, not an asymptotic theorem.

Kawashima's 2025 Proposition 3.8 and Corollary 3.9 give a closed rational
Newton--log row with the required degree and order geometry after a monomial
shift.  Its endpoint coefficient is `1/(floor(s/2)!)^s`; primitive clearing
has grade greater than one for every checked `s>=3`.  It is therefore a
source for a recurrence or multirow Bezout construction, not by itself the
integer-height inequality.

The first multirow test confirms that this qualification is substantive.
After exact cancellation of all illegal degree-`s` logarithmic boundary
channels, the adjacent packet `q in {floor(s/2)-1,floor(s/2),floor(s/2)+1}`
has endpoint grade ideals

```text
s=3,...,10:  1,1,1,1,5,1,21,7.
```

Thus cross-layer Smith cancellation can turn very large single-row grades
into one, but a fixed radius-one packet is not uniformly grade one.  Wider or
prime-adaptive packets remain a legitimate construction branch; the exact
small-scale data do not establish a uniform height bound.

The full `q,k` staircase now spans the complete rational Pade space.  After
imposing the degree-`s` boundary equations, its saturated integer lattice has
endpoint grade one for every `s`: an order-`s(s+1)` constant-coefficient ODE
proves the required jet rank, and the known integral endpoint solution
supplies a marked vector of endpoint `-1`.  This closes algebraic existence
for the full packet, but it does not produce a short integral change of
basis.  The packet question is now whether prime-local Bezout lifts can be
glued with logarithmic height `o(s^2)`.

The most direct adjacent-layer normalization is now ruled out.  For the
`k=1` Kawashima row, the newest simple-pole residue is exactly `1/(q!)^s`,
so the `(1,1)` entry of the layer transition is `t/(q+1)^s`.  Clearing every
full transition separately therefore pays at least

```text
(s!)^s,       log((s!)^s)=s^2 log s-s^2+O(s log s),
```

which is supercritical.  The restriction of denominator primes to `p<=s`
does not help without valuation bounds.  A successful recurrence must cancel
content across rows before any layerwise denominator clearing.

## 0. Literal target

Put `N=floor(s^2/2)`.  The unresolved theorem is the existence of
`P_0,...,P_(s-1) in Z[z]`, `deg P_j<s`, such that

```text
exp(sz)+sum_(j=0)^(s-1) P_j(z)exp(jz)=O(z^N),
log max_j H(P_j)=o(s^2).                            (0.1)
```

Equivalently, in Newton--log coordinates, one needs integral polynomials
`D_r(t)`, `deg D_r<s`, with

```text
sum_(r=0)^(s-1) D_r(t)log(1+t)^r=t^s mod t^N       (0.2)
```

and coefficient height `exp(o(s^2))`.  Any useful theory must control the
literal coefficient one of `exp(sz)`; a homogeneous short vector with anchor
zero or anchor `d!=1` is insufficient.

## 1. Highest-priority suppliers

### 1.1 Exponential Hermite--Pade arithmetic and Mahler duality

This is the closest existing subject because (0.1) is exactly a growing-rank
anchored Type-I Hermite--Pade problem.  The useful objects are explicit
Type-I/Type-II duality, perfect systems, nearest-neighbour recurrences, and
common divisors of maximal minors.

Matala-aho and Seppala prove a large common factor of maximal minors in an
exponential Hermite--Pade matrix and use it in the Bombieri--Vaaler form of
Siegel's lemma:

* T. Matala-aho and L. Seppala, *Hermite--Thue equation: Pade
  approximations and Siegel's lemma*, https://arxiv.org/abs/1805.00750.

Mahler duality and asymptotics for exponential Hermite--Pade systems are
developed in:

* A. B. J. Kuijlaars, H. Stahl, W. Van Assche and F. Wielonsky,
  *Type II Hermite--Pade approximation to the exponential function*,
  https://arxiv.org/abs/math/0510278.

The maximal-minor transfer to the specified affine anchor is now known to be
primitive: its relative marked content is one for all `s`.  The required new
theorem is narrower and harder: construct a small representative of that
primitive affine class, or prove from a phase-visible explicit dual family
that no such representative exists.

### 1.2 Determinantal ideals, Smith/Fitting invariants and p-adic content

The finite-place gain is the difference between raw determinant size and the
gcd/ideal of the relevant minors.  The right language is not a single
determinant but the Fitting ideal of the jet cokernel, its local Smith
exponents, and a *marked* cofactor ideal retaining the endpoint column.

This branch has already decided the marked solvability question.  The
projected kernel is primitive and the relative marked maximal-minor ideal is
the unit ideal for all `s`; hence no unavoidable quadratic `p`-adic content
remains in the anchor quotient.  Local Smith data can still help construct a
multirow Bezout cancellation, but it cannot alone bound its Archimedean
coefficients.

### 1.3 Integer-valued polynomials, p-orderings and generalized factorials

Bhargava-style orderings organize the exact denominators of evaluation and
divided-difference interpolation.  Higher-order/removed orderings and
generalized factorials are plausible tools for the ordinary-derivative
factorial layers in (0.2):

* J. C. Lagarias and W. Yangjit, *B-orderings for all ideals B of Dedekind
  domains and generalized factorials*, https://arxiv.org/abs/2502.19072.

Ordinary point p-orderings alone do not see confluent derivative rows.  The
research target is a confluent two-parameter ordering for the pairs `(n,r)`
whose generalized factorial ideal equals the actual determinantal divisor.

### 1.4 Minimal approximant bases and shifted Popov forms

Equation (0.2) is a simultaneous modular approximation problem.  Minimal
approximant bases give a canonical basis for all such relations, while the
shift can encode the degree caps and the distinguished anchor:

* C.-P. Jeannerod, V. Neiger, E. Schost and G. Villard, *Fast Computation of
  Minimal Interpolation Bases in Popov Form for Arbitrary Shifts*,
  https://arxiv.org/abs/1602.00651.
* C.-P. Jeannerod, V. Neiger and G. Villard, *Fast computation of
  approximant bases in canonical form*, https://arxiv.org/abs/1801.04553.

These papers control polynomial degree and canonical form, not integer
coefficient height.  Exact shifted-Popov computation confirms the balanced
degree staircase, but its canonical anchor row has very large primitive
height and sometimes grade greater than one.  Their surviving value is the
divide-and-conquer skeleton for a new *marked saturated* recurrence, not the
selection of the usual Popov anchor row.

### 1.5 Growing-order discrete Sobolev Christoffel kernels

The explicit corner dual turns the obstruction into the comparison of two
entries of the discrete Sobolev reproducing kernel

```text
K_s(x,y)=v_N(x)^t(A_sA_s^t)^(-1)v_N(y).
```

The required asymptotics are nonstandard: the number of nodes, the maximal
derivative order, and the polynomial degree all grow with `s`.  Classical
discrete Sobolev theory with finitely many fixed derivative masses does not
apply uniformly.  Two useful structural inputs are:

* Alex Little, *A Riemann--Hilbert representation for Sobolev orthogonal
  polynomials*, https://arxiv.org/abs/2608.08397.  It converts a Sobolev
  system to Type-I multiple orthogonality and supplies a Christoffel--Darboux
  projection-kernel representation, but treats a fixed continuous Sobolev
  inner product rather than the present growing discrete confluent array.
* S. Majumder and A. Swaminathan, *Sobolev Orthogonal Polynomials on the unit
  circle with varying inner product*, https://arxiv.org/abs/2610.31994.  This
  is relevant because the inner product varies with polynomial degree, but
  the derivative order remains fixed; it does not cover simultaneous growth
  of nodes, derivative order, and degree.

Ordinary total positivity is no longer a viable proof route.  After the
correct confluent Taylor sign normalization, four `2 x 2` minors already
form a negative sign cycle, so no diagonal row/column reorientation makes
the matrix totally nonnegative.  The Cauchy--Binet numerator for the corner
weight contains genuine negative summands, and the same node/derivative
family has a negative corner weight at another cutoff (`s=6,m=7`).  Thus
J. M. Delgado et al., *Total positivity and least squares problems in the
Lagrange basis*, https://arxiv.org/abs/2309.12695, remains useful for stable
linear algebra but cannot supply the sign theorem by itself.

The honest target is narrower: prove a sign and asymptotic theorem for the
off-diagonal derivative kernel specifically at `N=floor(s^2/2)`, or prove a
quantitative signed-minor domination theorem at that cutoff.

There is now an exact low-displacement-rank formulation.  In the centered
divided-power basis the bivariate Gram series factors as

```text
F_s(z,w)=C_s(z+w)R_s(zw),
C_s(u)=sinh(su/2)/sinh(u/2),
R_s(v)=(1-v^s)/(1-v).
```

It implies full displacement rank at most `2s`.  Centered node pairing and
the inverse-displacement theorem improve each parity block to at most `2s`
forward and inverse channels, yielding an exact generalized
Christoffel--Darboux/Gohberg--Semencul formula with at most `2s`
convolutional concomitants.  Classical total positivity does not apply:
both parity blocks have exact negative `4 x 4` minors already at `s=5`, and
their inverse checkerboard sign rule fails.  Positive definiteness alone is
also insufficient; a two-dimensional positive-data example has `q->0` but
signed weight identically zero.

The smallest live analytic theorem is therefore an `O(s)`-channel signed-CD
boundary estimate: canonically pair the at most `2s` concomitants and prove
their total is at least `exp(-o(s^2))`.  The stronger central
binomial lower bound remains optional.

An exact scalar reformulation is also available.  The block-Jordan Krylov
operator has an anti-diagonal binomial symmetrizer.  It identifies every jet
kernel vector with a polynomial `p` orthogonal to
`ell(f)=sum_j f^(s-1)(j)`, with corner coordinate `p(s-1)`.  Its
Cauchy--apolar transform identifies the same kernel with

```text
n(z)/product_(j=0)^(s-1)(z-j)^s,
deg n<ceil(s^2/2),
```

and the Euclidean jet norm becomes the factorial-weighted norm of all
principal-part coefficients.  This fixed-denominator rational model is now
a primary route for a phase-visible Bezoutian or model-space theorem.

There is now an exact determinantal-process reformulation.  If `C_s` is
`A_s` with the corner column deleted and
`q_s=||P_s e_corner||_2^2`, then for every `s`

```text
q_s=det(C_s C_s^t)/det(A_s A_s^t)
   =Pr_volume-sampling(corner is omitted),
exp(-O(s^4 log s))<=q_s<=1.
```

An explicit multiplicity polynomial now sharpens this substantially.  A
piecewise-constant root density of total mass `1/2` has a rigorously certified
endpoint logarithmic-potential gap greater than `1/10`.  Discretization and
full root multiplicity `s` give

```text
q_s<=exp(-0.2s^2+O(s log s)).
```

Thus the norm/free-energy side is no longer the missing theorem.  The live
problem is phase-sensitive: prove that the corner extrapolation weight
`w_s` is positive and `log(1/w_s)=o(s^2)`, or prove a comparable lower bound
for its distance from the integers.  Direct Cauchy--Schwarz transfer from the
explicit multiplicity polynomial does not close: its jet exponent is `0.1`,
while exact minimum-energy data already give
`log sqrt(K_s(s,s))/s^2>0.1` at `s=9`.  A signed/reflection correlation
estimate, or a larger potential gap, is required.

This branch can potentially prove an asymptotic obstruction, rather than an
upper construction.  Its unsigned norm half is proved at quadratic scale;
the endpoint phase half remains open.  A positive phase/norm limit inferior
would refute the current anchored `o(s^2)` supplier and require a different
Schanuel route.

### 1.6 Confluent Schur expansions and boundary large deviations

This is the most concrete bridge from the exact determinant ratio to an
asymptotic theorem.  Generalized confluent Vandermonde determinants can be
factored into a base confluent Vandermonde part and a symmetric-polynomial
part.  A directly relevant algebraic reference is:

* L. A. Gonzalez-Serrano and E. A. Maximenko, *Bialternant formula for Schur
  polynomials with repeating variables*, https://arxiv.org/abs/2312.15680.

The probabilistic half is supplied in model cases by large-deviation theory
for biorthogonal and multiple-orthogonal polynomial ensembles:

* P. Eichelsbacher, J. Sommerauer and M. Stolz, *Large deviations for
  disordered bosons and multiple orthogonal polynomial ensembles*,
  https://arxiv.org/abs/1102.0792.
* P. Eichelsbacher, T. Kriecherbauer and K. Schuler, *Precise Deviations
  Results for the Maxima of Some Determinantal Point Processes: the Upper
  Tail*, https://arxiv.org/abs/1603.04328.

Neither theorem applies directly.  The first missing bridge is a positive
or sign-controlled Schur expansion for all maximal derivative patterns in
the present confluent ensemble.  The second is a large-deviation principle
uniform when the number of derivative species grows with `s`.  Even a bulk
principle would only determine the `s^4` free energy; the target ratio needs
the boundary correction on the `s^2` scale.

### 1.7 Effective Bezout bounds and arithmetic Nullstellensatz

The full Kawashima packet has endpoint ideal one, so it is natural to ask
for an effective Bezout identity among its marked minors.  The benchmark is:

* T. Krick, L. M. Pardo and M. Sombra, *Sharp estimates for the arithmetic
  Nullstellensatz*, https://arxiv.org/abs/math/9911094.

This theory proves degree and height bounds for general integral Bezout
identities and has sparse/intrinsic variants.  It is relevant as an upper
envelope and as a source of local-height bookkeeping.  Applied generically
to a packet whose dimensions and input heights grow with `s`, however, its
degree/height dependence is supercritical for the required `o(s^2)` bound.
What is needed is a structured linear analogue: exploit the adjacent-layer
Kawashima recurrence and the fact that all denominator primes are at most
`s`, rather than invoke a general Nullstellensatz on all minors.

The correct deliverable from this branch is therefore a **short marked
Bezout recurrence**.  It must bound the sum of local `p`-adic lifting costs
and the Archimedean gluing cost, not merely certify that their final gcd is
one.

### 1.8 Prescribed affine cosets and transference

The sharpest generic interface that respects endpoint `1` is Banaszczyk's
covering-radius transference theorem:

* W. Banaszczyk, *New bounds in some transference theorems in the geometry
  of numbers*, Math. Ann. 296 (1993), 625--635,
  https://doi.org/10.1007/BF01445125.

If `Lambda_s=ker_Z(A_s)` has rank `r` and `c_R` is the minimum-norm real
solution, it yields

```text
min_(c in c_R+Lambda_s)||c||_2
 <=||c_R||_2+r/(2 lambda_1(Lambda_s^*)).             (1.8.1)
```

Thus a lower bound `-log lambda_1(Lambda_s^*)=o(s^2)` would close the
integer-height problem, provided the real term is also subcritical.  This is
an exact reduction, not a solution: the short dual directions are precisely
the Christoffel/phase objects already isolated above.

Other generic affine or saturation results pay the wrong scale or control
the wrong column: Veselov's affine Diophantine bound pays the largest maximal
minor (https://arxiv.org/abs/0806.4966); the computable Bombieri--Vaaler form
controls a homogeneous kernel but not endpoint one
(https://arxiv.org/abs/1707.05941); Smith multipliers can have one designated
determinant-size exceptional column (https://arxiv.org/abs/2111.09949); and
translated-cube Siegel lemmas pay projected covolume and inverse lifting cost
(https://arxiv.org/abs/math/0409375).  None implies `log H=o(s^2)` from
grade one alone.

## 2. Important compilers, but not standalone suppliers

### 2.1 Adelic vector bundles, Bost slopes and absolute Siegel lemmas

The slope formalism can combine local content and Archimedean norms across
all quotients and exterior powers:

* E. Gaudron, *Pentes des fibres vectoriels adeliques sur un corps global*,
  https://arxiv.org/abs/math/0605408.
* E. Gaudron and G. Remond, *Minima, pentes et algebre tensorielle*,
  https://arxiv.org/abs/1109.2812.

It is a compiler: once one proves favorable local slopes for the actual
marked Hermite--Pade filtration, it converts them to a small section.  It
does not by itself supply the missing minimum slope, and an average degree
bound does not force the endpoint quotient to be short.

A more exact Arakelov formulation uses the short exact sequence

```text
0 -> ker_Z(A_s) -> ker_Z[A_s|b_s] -> Z -> 0.
```

Bost--Kunnemann identify the size of such a Hermitian extension class with
an integral splitting/covering-radius problem:

* J.-B. Bost and K. Kunnemann, *Hermitian vector bundles and extension
  groups on arithmetic schemes I*, https://arxiv.org/abs/math/0701343.

This precisely models the anchor-one requirement.  The generic covering
radius remains quadratic because the known short dual direction is bad; the
live target is a bound for this *particular extension class*, equivalently
phase-specific distances `dist(<xi,delta_s>,Z)` for short dual vectors.

### 2.2 Geometry of numbers and Bombieri--Vaaler

Bombieri--Vaaler is valuable only after the large common divisor of maximal
minors is retained.  Generic Minkowski, LLL/BKZ, or an inhomogeneous Siegel
bound pays the worst determinant or covering-radius scale and is currently
quadratic.  A viable refinement must be phase-specific or marked: it must
bound the particular coset with anchor one, not the worst affine coset.

### 2.3 Multiple orthogonal polynomials and Riemann--Hilbert asymptotics

Perfectness, recurrence relations and equilibrium measures can control the
Archimedean size and reveal stable staircases.  The relevant limitation is
that most strong asymptotics assume a fixed number of weights, whereas here
the number of exponentials grows with `s`.  A useful result must be uniform
in growing rank and must retain integrality.

The nearest-neighbour mechanism itself is available in:

* W. Van Assche, *The nearest neighbor recurrence coefficients for multiple
  orthogonal polynomials*, https://arxiv.org/abs/1104.3778.
* A. Branquinho, J. E. F. Diaz, A. Foulquie-Moreno and M. Manas,
  *Classical multiple orthogonal polynomials for arbitrary number of weights
  and their explicit representation*, https://arxiv.org/abs/2404.13958.

These are high-value structural templates for the Kawashima transition
matrix.  They do not control denominator saturation or integral Bezout
height, so an arithmetic refinement is still required.

## 3. Secondary or conditional routes

* **Arithmetic combinatorics of factorial ratios and p-adic valuations.**
  Useful for summing local Smith gains and detecting carry/valuation
  cancellation, but only after the correct marked minors are identified.
  Farhi's universal denominator for derivatives of integer-valued
  polynomials contains `lcm(1,...,n)`; at `n asymp s^2` its logarithm is
  already `Theta(s^2)`, so a universal derivative theorem is too weak:
  https://arxiv.org/abs/1810.07560.
* **Valuated matroids and tropical linear algebra.**  Useful for selecting
  one minor or cofactor that is simultaneously good at many primes.  It does
  not control cancellation among equal-valuation terms without an additional
  initial-form theorem.
* **Analytic combinatorics in several variables.**  Potentially useful for
  deriving coefficient asymptotics from a closed recurrence for the
  Newton--log staircase.  It cannot create integrality.
* **Discrepancy and vector balancing.**  Could reduce Archimedean norm after
  an integral affine parametrization is available, but generic bounds do not
  preserve the exact anchor or all `N` moment equations.
* **Random matrices / statistical mechanics.**  Useful only if the actual
  determinant or coefficient ensemble admits a positive integral or a
  concentration theorem uniform in growing rank.  Random existence in the
  homogeneous kernel does not solve the affine fiber.

## 4. Routes already ruled out in generic form

```text
generic homogeneous Siegel lemma:                 insufficient
generic inhomogeneous determinant bound:           supercritical
abstract theta positivity / primitive-grade move:  false
generic Weil/Galois transitivity:                  insufficient
generic SCV propagation from one slice:            false
fixed-rank Hermite--Pade asymptotics:               nonuniform here
plain LLL certificate data:                        evidence, not asymptotics
```

## 5. Recommended attack order

1. Prove an all-`s` sign and subquadratic reciprocal bound for the canonical
   corner weight, preferably through its even/odd reflection blocks.
2. Prove or refute a positive limit inferior for
   `log(dist(<P_K z_s,delta_s>,Z)/||P_K z_s||)/s^2`.
3. Build a marked saturated PM-Basis recurrence on the full Kawashima packet
   and seek short prime-local Bezout lifts; grade one itself is already proved.
4. Track at every recursive product the endpoint image ideal, local row
   contents, and primitive Archimedean norm; ordinary rowwise denominator
   clearing is already known to fail.
5. Use adelic slopes or Bombieri--Vaaler only as the final compiler after a
   phase-specific or recurrence-specific estimate has been proved.

The highest-probability new tool is therefore a **marked adelic approximant
basis**: a shifted-Popov Hermite--Pade basis equipped with a distinguished
anchor quotient, local Fitting norms, and an Archimedean row norm.  Existing
subjects contain its separate components, but no located theorem currently
combines all four requirements.

An equivalent geometric formulation is a **marked Hermitian extension
estimate** for the endpoint class.  It must prove that the distinguished
extension avoids the exponentially bad short dual directions; bounding the
worst extension or the average slope cannot do this.

```text
ANCHORED_INTEGER_HEIGHT_INEQUALITY:                 OPEN
MARKED_ADELIC_APPROXIMANT_BASIS:                    PROPOSED_TOOL
SCHANUEL_PROVED:                                    FALSE
```

## 6. Quantitative triage after the constrained-potential and local-content audits

The branch ranking can now be made against an exact critical constant.  The
mass-`1/2` constrained equilibrium problem has the density

```text
alpha_*(x)=1                                      on [0,a] union [1-a,1],
alpha_*(x)=(2/pi)asin(1/(4 sqrt(x(1-x))))         on (a,1-a),
a=(2-sqrt(3))/4,
```

and endpoint/free-band potential gap

```text
G_*=(3/4)log(3)-log(2)=0.1308120359411369... .
```

Thus growing-confluence Sobolev/Christoffel or discrete Riemann--Hilbert
theory is a direct supplier only if it proves either

```text
limsup_s log(sqrt(K_s(s,s)))/s^2 < G_*,
```

or a signed off-diagonal estimate that avoids the global Cauchy--Schwarz
comparison.  Existing discrete Riemann--Hilbert results allow a growing
number of nodes and degree, but not a derivative Jordan stack of height `s`
at each of `s` nodes.  This identifies a precise theorem to invent: a
**growing-confluence discrete Riemann--Hilbert/Christoffel transfer theorem**.

On the arithmetic side, every `k=1` Kawashima layer is automatically
anchored with raw endpoint `(q!)^(-s)`.  After endpoint normalization and one
fraction-free clearing, exact calculation gives

```text
gcd_(q0<=q<s) g_(s,q)=1,                  3<=s<=20.
```

The best single-layer grade and a fixed sequential Bezout construction both
remain quadratic-scale in the tested range.  Therefore Smith/Fitting theory
and Bhargava-style orderings should be used to prove the local gcd/content
recursion, but the missing supplier is a simultaneous **short Archimedean
Bezout lift** across layers.  Unit ideal or grade one alone is insufficient.

The resulting priority order is:

1. growing-confluence discrete Riemann--Hilbert/Sobolev Christoffel theory;
2. signed low-displacement-rank reflection estimates for the marked kernel;
3. confluent `p`-orderings plus fraction-free cross-layer content recurrences;
4. phase-anchored short Bezout/Hermitian extension estimates;
5. Bost slopes and Bombieri--Vaaler as final local-to-global compilers.

Adelic capacity is a conditional sixth route, not a current black box.
Bhargava `p`-orderings characterize value lattices and local factorial ideals,
but removed orderings give only a one-sided comparison for the repeated-node
Hasse/principal-part lattice here.  Cantor--Rumely capacity permits several
poles, and sectional capacity controls asymptotic section volumes for powers
of a fixed line bundle.  Neither presently retains all three nonstandard
features of the problem: the moving divisor
`D_s=s sum_(j<s)[j]`, the half-degree subspace, and one marked affine
coordinate.  The exact missing interface is therefore a **marked
moving-divisor sectional-capacity theorem** with a uniform `o(s^2)` remainder
and a marked successive-minimum conclusion.

Detailed audits:

* `T4-H3-CONSTRAINED-EQUILIBRIUM-POTENTIAL-OPTIMIZATION-AUDIT.md`;
* `T4-H3-KAWASHIMA-FRACTION-FREE-LOCAL-CONTENT-AUDIT.md`;
* `T4-H3-INVERSE-DISPLACEMENT-GENERALIZED-CD-AUDIT.md`;
* `T4-H3-GROWING-CONFLUENCE-CHRISTOFFEL-LITERATURE-AUDIT.md`;
* `T4-H3-FIXED-DENOMINATOR-INTEGER-VALUED-ADELIC-CAPACITY-AUDIT.md`.

## 7. Updated classification: the local ideal is closed, the metric lift is not

The `k=1` Kawashima layers now admit an all-`s` prime-full argument, not just
the finite check previously recorded.  For every prime `p<=s-1`, a layer
`q_p` in the upper half can be chosen with the largest power of `p` below
`s` dividing `q_p`; its cleared row content is a `p`-adic unit.  Therefore

```text
gcd_(floor(s/2)<=q<s) g_(s,q)=1                    for every s>=2.
```

This moves Bhargava-style `p`-ordering and Smith/Fitting methods from the
primary obstruction to a completed local compiler for this packet.  It does
not supply small Bezout coefficients.  In fact each prime `s/2<p<s` forces
the inclusion of its own layer, so a successful lift must combine
`Omega(s/log s)` rows.  The remaining arithmetic target is precisely a
structured simultaneous Bezout theorem whose logarithmic Archimedean height
is `o(s^2)`.

On the analytic side, the marked phase now has the exact rational projection
form

```text
w_s=<E,(I-P_H)D>_*=R_*(s-1)/((s-1)!)^(s+1),
deg R_*<=ceil(s^2/2),  R_*(s)=(s!)^s.
```

The corresponding Christoffel kernel is a positive ratio of two
confluent-minor partition functions.  The initial-segment saddle predicts
`log sqrt(K_s)/s^2 -> G_*`, exactly the same constant as the optimized
endpoint potential gap.  Consequently the highest-value analytic suppliers
are now:

1. a subleading growing-confluence Riemann--Hilbert/free-energy expansion;
2. a signed Christoffel--Darboux or oscillation theorem for `R_*(s-1)`;
3. a finite-difference/Pascal controllability inequality proving the observed
   central-binomial lower bound;
4. a structured many-layer short Bezout theorem.

Generic leading-order Cauchy--Schwarz, generic Smith theory, and bounded-layer
CRT are no longer credible complete routes.

```text
FINITE_LOCAL_IDEAL                                  CLOSED_ALL_S
ARCHIMEDEAN_SHORT_LIFT                              OPEN
LEADING_CHRISTOFFEL_MARGIN                          CRITICAL_CANDIDATE
SIGNED_OR_SUBLEADING_PHASE_CONTROL                  OPEN
SCHANUEL_PROVED                                     FALSE
```

The finite-difference branch has also been narrowed.  Pascal transport gives
an exact `s`-dimensional Riccati/Schur formula for the marked weight, but the
natural difference matrix is not totally nonnegative and the Riccati inverse
does not have checkerboard signs.  Classical oscillatory-matrix theory is
therefore not a black-box supplier.  What remains viable is the scalar Schur
comparison itself, possibly proved by a problem-specific reflection identity
or a signed Christoffel--Darboux formula.

The local valuation ledger is now quantitative for all `s`.  It proves

```text
log lcm_q g_(s,q)<=(s-1)psi(s-1)+log((s-1)!)=(1+o(1))s^2.
```

This is a genuine one-logarithm improvement over separately cleared
transitions, but it lands exactly at the forbidden quadratic threshold.
Moreover, scalar Bezout height is not the final metric: the complete
primitive rows can already be quadratically large.  The arithmetic supplier
must therefore be a fraction-free **whole-row convolution Bezout theorem**,
not merely a sharper gcd, product tree, or scalar CRT theorem.

## 8. Formal-group reformulation and revised supplier ranking

The exact core is now to construct

```text
F(z,y)=y^s+sum_(k<s)B_k(z)y^k,
F(z,e^z-1)=O(z^floor(s^2/2)),  deg B_k<s,            (8.1)
```

with integral coefficients of logarithmic height `o(s^2)`.  The binomial
change from the anchored exponential basis is integral in both directions,
preserves the monic endpoint, and costs only `O(s)` logarithmic height.  The
contact matrix has integer entries `(h)_r k! S(h-r,k)`.

Prime-adaptive divided-difference coordinates are locally unimodular over
`Z_p`, but their direct Archimedean expansion is too large.  Meanwhile the
natural scalar affine convolution of Kawashima layers cannot cancel a common
top band, and the corrected critical Cauchy profile opens in the unfavorable
subleading direction.  The leading supplier is therefore a **marked adelic
formal-group approximant basis** with:

1. monicity in `y` retained at every recursion;
2. p-typical Newton coordinates chosen prime by prime;
3. fraction-free matrix, rather than scalar affine, layer operations;
4. a global Archimedean norm theorem of size `exp(o(s^2))`.

The analytic alternative is a direct signed theorem for the mixed Plucker
pairing of the marked Riccati numerator.  Ordinary LGV positivity, natural
reflection pairing, and total-positive Dodgson condensation have explicit
small-rank counterexamples.

```text
MONIC_FORMAL_GROUP_CONTACT_EQUIVALENCE               PROVED
P_TYPICAL_LOCAL_JET_COORDINATES                      PROVED
SCALAR_AFFINE_Q_CONVOLUTION                          OBSTRUCTED
CRITICAL_PROFILE_CAUCHY_BRIDGE                       NUMERICALLY_UNFAVORABLE
MARKED_ADELIC_FORMAL_GROUP_APPROXIMANT_BASIS         PROPOSED_PRIMARY_TOOL
```

## 9. Minimal recursive carrier after the block-LU and saturation audits

The rational total-degree triangle is too small integrally: its endpoint
grades for `s=2,...,12` are

```text
1,1,1,1,1,2,5,125,7,7,343.
```

The full rectangle is unnecessarily large for the observed finite-place
repair.  Adding only the first omitted antidiagonal `k+r=s` restores grade
one for every tested `7<=s<=12`.  This suggests the compressed carrier

```text
C_s=<z^r y^k:k+r<=s, 0<=r,k<s>.
```

Its intended recursive state has four parts:

1. the node-adapted triangular LU core;
2. the width-one boundary band;
3. the primitive oriented Fitting/Plucker class of the capped row lattice;
4. one marked Archimedean representative norm.

The full capped PM computations through `s=10` confirm that cross-row
saturation restores marked grade one even when a single anchor row has huge
grade.  Scalar gcd/content data are insufficient under PM multiplication;
orientation in the exterior-power convolution is essential.

Generic Siegel or Bost covering-radius estimates do not close the metric
part: even an optimistic tail-pivot geometric mean costs
`(1/2)s^2 log s+O(s^2)`.  The live theorem is an endpoint-specific
width-one boundary-band cancellation estimate, not a generic lattice bound.

```text
TRIANGULAR_ONLY_CARRIER                              INSUFFICIENT_INTEGRALLY
FULL_RECTANGLE_CARRIER                               CORRECT_BUT_UNCOMPRESSED
TRIANGLE_PLUS_ONE_BAND                               PRIMARY_COMPRESSED_CANDIDATE
ALL_S_GRADE_AND_o_S2_HEIGHT                          OPEN
```

## 10. Correction: one band and every sublinear band are excluded

The Section 9 candidate does not survive the next exact rank. At `s=13`
its endpoint grade is `49=7^2`; a direct `7`-adic dual certificate is
available. The complete second omitted band repairs the grade, but no
single column in that band does.

More decisively, an explicit degree-`N-1` dual root polynomial proves

```text
log H >= (1/2-o(1))s^2
```

for every total-degree bandwidth `w=o(s)`, even for rational normalized
relations. A prefix logarithmic-potential witness extends the obstruction
to `w~alpha s` for every

```text
alpha < 0.181675018786785...
```

The research target is therefore a linearly wide sector above this proved
threshold, or a genuinely non-total-degree prime-adaptive carrier. The
correct supplier fields are weighted logarithmic potential theory,
integer-valued Hermite polynomials, local Smith/Fitting theory, and
Archimedean transference on the surviving sector.

```text
WIDTH_ONE_GRADE_ONE_ALL_S                            FALSE
SUBLINEAR_BANDWIDTH_SUBQUADRATIC_HEIGHT              FALSE
MINIMUM_TOTAL_DEGREE_WIDTH_FRACTION_PROVED           0.181675018786785...
NEXT_FINITE_PLACE_OBJECT                             LINEAR_SECTOR_FITTING_CLASS
NEXT_ARCHIMEDEAN_OBJECT                              WEIGHTED_CAPACITY_OBSTACLE
```

## 11. Full-square correction: the former height target is impossible

The linear-sector search is also superseded. Using the already rigorous
two-boundary-tenths/middle-`3/8` root density, place every degree-rounding
defect at a middle node. This gives a degree-`N-1` dual polynomial for which
all boundary jets vanish and every surviving jet obeys

```text
|P^(r)(j)/P(s)|<=exp(-0.1s^2+O(s log s)).
```

The exact endpoint extrapolation identity then forces every normalized
relation in the complete `s by s` carrier to have

```text
log H>=0.1s^2-O(s log s).
```

Therefore the old little-`o(s^2)` integer-height inequality is false even
over the reals. The Schanuel program must stop optimizing this lattice and
redesign the auxiliary object. Viable redesign variables are:

1. non-square degree distributions and a different contact ratio;
2. several coupled anchors and a matrix signed phase;
3. determinant or exterior-power auxiliary functions;
4. a capacity-first optimization before any arithmetic saturation.

```text
OLD_FULL_SQUARE_HEIGHT_TARGET                        FALSE
ARITHMETIC_SATURATION_AS_REPAIR                      IMPOSSIBLE
NEW_RESEARCH_CLASS                                   CAPACITY_FIRST_AUXILIARY_DESIGN
SCHANUEL_PROVED                                      FALSE
```

## 12. Rectangular no-go and the replacement search space

The same dual-capacity construction applies to an `m` by `d` scalar
Hermite--Pade rectangle with contact `N~c m d`. For every fixed `0<c<1`
and `log d=o(m)`, it proves

```text
log H >= (G(c)-o(1)) m d,
G(c)=c atanh(c)+(1/2)log(1-c^2)>0.
```

Thus a different fixed aspect ratio cannot support little-oh height at
positive contact density. The viable classification is now architectural:

1. low-density multilevel: take `c->0`, where `G(c)=c^2/2+O(c^4)`, and
   compose levels without reintroducing the sum of scalar capacity costs;
2. signed matrix carrier: use several anchors and a determinant or exterior
   power so leading endpoint potentials can cancel;
3. nonuniform support: compute its constrained capacity before arithmetic
   construction.

The first mandatory test is continuum dual capacity. Smith forms and
finite-prime repairs come only after that real-place test passes.

The first matrix test is now closed negatively. For anchors
`e^(sz),z e^(sz)`, the dual pair `P,xP` has anchor wedge `P(s)^2`.
Cauchy--Binet and the Hermite product rule show that the doubled exterior
potential is divided by two when converted back to coefficient height, so
the scalar rate survives unchanged. The viable matrix branch must therefore
use genuinely different component densities or signed phases; a common
scalar factor placed in an exterior power is not enough.

Low-contact scalar splitting is also completely classified. If all levels
are flattened back to one scalar carrier, the final rate is
`G(sum c_l)`, not `sum G(c_l)`. Direct sums keep the final contact density at
most the largest layer density, while natural nested substitutions multiply
the densities. Hence no scalar multilevel parameter window has both
macroscopic contact and subextensive height.

A prime-power spine support does repair the endpoint grade through `s=13`,
including the exact two-channel repair at `s=13`. But it is still a subset
of the full square, so the full-square dual proves the same quadratic height
lower bound. It is retained only as a finite-place coordinate tool.

Allowing two different root densities does not rescue the minimal rank-two
matrix carrier. Its main exterior rate is a tropical assignment of the two
scalar potentials. The negative mutual energy familiar from Nikishin
systems would require a cross-root resultant, which is absent from the
literal two-anchor evaluation determinant. Since the dual capacity is a
supremum over all legal pairs, the still-legal common-density pair `P,xP`
already enforces the positive rate. The next vector branch must change the
algebraic identity itself, for example through a genuinely resultant-bearing
higher biorthogonal determinant.

There is one conditional positive window. Keep many low-contact scalar
objects separate and take their Wronskian. Contact orders add up to the
standard `binomial(L,2)` derivative tax, while capacity and Hadamard costs
can both be little-oh of total contact. The explicit schedule
`L=t,Q_l=t^4,N_l=t^3` passes this resource test. It still lacks two theorems:
an independent integral approximant family attaining the capacity scale,
and a determinant-native arithmetic zero estimate whose extra structural
charge is little-oh of total contact. Ordinary dimension charging is too
large; a rank-only theorem is false for monomials.

Classical Nikishin/Angelesco theory cannot supply that estimate directly.
The exponential jets have an exact incomplete type-I representation, but
its contact order and two-dimensional marked anchor disagree with normal
type I. After Borel transform the jets become higher poles corresponding to
derivative distributions rather than positive measures, and the type-II
denominator is fixed. The relevant new branch is therefore confluent,
nonpositive, incomplete-contact Hermite--Pade theory, not a black-box use of
classical vector equilibrium.

The independent-family side of the Wronskian branch is now rigorous. For
`L=t`, `Q=t^4`, `N=t^3`, the saturated integer jet-kernel lattice contains
`t` independent primitive vectors of logarithmic height `O(t^2 log t)`.
Their total height is `o(t^4)`, so real capacity and geometry of numbers no
longer block this branch. What remains is anchoring and the arithmetic zero
estimate.

Two natural closures are now excluded. Finitely many arithmetic evaluation
points cannot see a common monomial shift after anchor normalization, and
the unnormalized finite-place gain is exactly paid by anchor height. Also,
Philippon/Wustholz degree or Hilbert-function charges are at least the full
vanishing-order scale and are `t^6` under the declared bidegrees, versus
only `t^4` contact. The live invention target is therefore an anchored
nondegree arithmetic invariant: it must exclude common-factor/proper-
subgroup families without charging the full faithful bidegree dimension.

This invention target is now narrowed further. Since all common-point
approximants vanish to order `N`, they share the local factor `z^N`, and
their Wronskian contains `z^(LN)`. Removing common factors loses exactly the
claimed accumulated contact; retaining them restores an order/degree charge.
Thus the scalar common-point Wronskian branch is closed negatively despite
its valid height resource window. The next auxiliary geometry must distribute
contact across distinct points or independent tangent directions, or use a
same-source syzygy with a separately bounded divisor.

The two direct transverse replacements are now audited. Distinct centers
can accumulate coprime local factors, but nonzero algebraic centers forbid
cross-frequency cancellation and logarithmic algebraic centers force a
spectral factor; the `t`-window height is `Theta(t^4 log t)`. Different
tangent directions can reduce the ambient multivariate box to the union-jet
Hilbert function, but that exact length is `LN-binomial(L,2)` in dimension
two and `Theta(LN)` before saturation in fixed dimension. Therefore neither
ordinary multipoint nor ordinary multidirection contact is subcritical. The
remaining direct branch is the special same-source derivative/subresultant
family, where syzygies may amortize a removed divisor additively.

That branch has split sharply. A Veronese-pencil construction proves that
no universal fixed-node additive primitive-certificate theorem can hold,
even for genuine consecutive invariant derivatives with generic gcd one.
Its exact realization requires `B>=K-1`, however, and does not cover the
active anisotropic regime `B=N^0.5<<K=N^1.25`, `A=N^1.2`.
Exact `(A,B,K)=(2,1,4)` and `(3,1,5)` pencils retain positive primitive
defects even with all high jets and `K>A+B`, so redundancy alone is not a
proof of additivity. These are finite witnesses, not the missing uniform
`AB/K` lower bound.

At the target point, the growing Roy grid also collapses to one flow:
`(D^kP)(mx+y,3*2^m)=f^(k)(mx)` for
`f(t)=P(y+t,3 exp(t))`. The next object is therefore a primitive confluent
Hermite/Krylov matrix for `t^i exp(jt)`, not a two-direction multiplicity
matrix. General arithmetic Nullstellensatz gives exponent `2.45`, versus
the target `1.25`; the live inequality is an arithmetic pivot-product
estimate after common-divisor and Smith-content removal, preferably in a
relation-curve mapping cone.

The two-fixed-node version is now also classified. Below the linear
capacity `K(q_2+q_3)<(A+1)(B+1)`, one common `P` can carry two arbitrary
prescribed residual divisors. The genuine `G`-dependent joint resultant has
multidegree linear in `q_2,q_3`, and primitive squarefree examples force the
corresponding `q log H` cost. Ordinary joint subresultants, Koszul complexes,
or mapping cones therefore do not improve the exponent. The only surviving
ordering is to keep the full Roy grid intact, use its numerical smallness,
and prove primitive compression directly in the curve quotient before
splitting into node gcds.

Fraction-free elimination, Popov/minimal approximant bases, Smith form, and
low-displacement-rank algorithms do not provide the missing Archimedean
height cancellation. They charge degrees, operations, or the finite-place
invariant-factor product efficiently, but coefficients remain minors with a
rank-times-entry-height bound. Combining `C_B(D)` spectral lowering with
one-variable arithmetic Nullstellensatz lowers only `N^0.75` of `N^1.2`
additive levels; the main certificate exponent remains `2.45`.

The first unsplit curve-quotient scan gives a limited positive finite-place
signal: for the correct Roy derivatives and `G=V^2-U-1`, the intrinsic
quotient changes an adjacent Smith index from `28838` to `2`. A later exact
graph-cone theorem separates this from the misleading raw-cone metric. By
choosing relations `h-NF_G(h)`, the relation lattice is saturated and the
cone and quotient Smith divisors agree exactly. A Schur-complement identity
shows that an adjacent metric comparison pays only one condition number,
not rank times height. For fixed monic `G` this costs `O_G(E)`, subcritical
at `E=O(N^1.2)`. Thus fixed-curve metric torsion is no longer the obstacle;
the next inequality must use Roy numerical smallness inside the intrinsic
`P`-dependent quotient to bound its adjacent determinant and finite Smith
orbit.

An infinite anisotropic obstruction is now rigorous. For every `d>=2`
there is a same-source family with `B=1,A=d,K=d+2`, all high jets included,
and primitive certificate defect exactly one. Hence `B<<K` and crossing
`K>A+B` do not by themselves force height additivity. Since this family's
`AB/K` stays bounded, the active growing-defect theorem remains the next
sharp negative target.

The intrinsic grid has exact integer recurrences in both directions, but
this does not yet give compression. Their generic minimal order is
`R=(A+1)(B+1)=N^(1.7+o(1))`, whereas the jet and node windows are only
`K=N^(1.25+o(1))` and `M=N^(0.7+o(1))`. No complete recurrence stencil lies
inside the box. The final target must therefore be formulated below minimal
recurrence order: a short-window primitive-content/adjacent-determinant
inequality exploiting the shared coefficients of the unsplit Roy packet.

The finite part of that target now has an exact one-vector formulation. For
`A=[c;B]`, the adjacent Smith ratio is the gcd of `c` on the saturated
integer kernel of `B`. Hence it is enough to construct one kernel vector
with nonzero subcritical return. Naive mod-`p` ranks fail at primes already
dividing the deleted-row determinantal divisor, and controlling only bad
prime support does not control valuation depth. The model `P=Z^d` returns
`d!`, whose logarithm is `O(A log A)` and therefore subcritical; the open
problem is to produce an analogous kernel return uniformly for the actual
Roy-selected `P`.

Two-dimensional grid area alone does not construct that return. The fixed-
evaluation state has dimension `(A+1)(B+1)`, but the coefficientwise
translation/jet feature space has dimension
`(B+1)binom(A+2,2)`. The active grid lies strictly between them. A universal
commuting-shift polynomial in the active rectangle is ruled out by the
fat-point inequality `K>=B(A+1-M)`. Hence the next construction must depend
on the actual `P`, using its spectral-component gcd/subresultant structure
or a special staircase boundary estimate; a generic border basis only
repackages the open Smith content.

The fixed-node obstruction now reaches the exact active anisotropic scale.
For `r=floor((A+1)(B+1)/K)`, rectangular spectral-Hermite interpolation
produces a same-source pencil with `K>A` consecutive jets and primitive
adjacent defect at least `r-1=Omega(AB/K)`. Thus the missing theorem cannot
be a universal short-window additivity statement, even after imposing the
actual `A,B,K` exponents. It must distinguish the Roy packet through its
many node values, simultaneous smallness, or the special origin of `P`.

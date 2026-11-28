# External supplier audit: stable window coordinates and accumulated metric defect

Date: 2026-11-26

## 0. Scope and claim discipline

This audit is limited to two current gaps:

1. a stable integral coordinate object for a cokernel that moves when the finite
   window grows;
2. a cumulative metric-defect bound for the nonautonomous changing-mode transfer.

It does not use, and none of the proposed hypotheses may contain, algebraic
independence of exponentials, a Roy product-formula contradiction, Schanuel's
conjecture, or any statement equivalent to those conclusions.  The sources below
are original papers, author copies, journal pages, or the Stacks Project.  A theorem
is marked usable only after its hypotheses are translated into fields that can be
checked on the current matrices and filtrations.

## 1. Exact current objects

### 1.1 Moving cokernel

For each fixed finite window the actual and raw endpoints have a saturated free
coordinate quotient

\[
  \rho_q:C_{0,q}\twoheadrightarrow L_q\cong\mathbb Z^2.
\]

For the literal forward inclusion (I_0:C_{0,0}\to C_{0,1}), exact calculation
gives

\[
  \rho_1I_0=0.
\]

Because (ho_0) has an integral section, every commuting map
(J_{0,1}:L_0\to L_1) is zero.  Thus the currently chosen top-row coordinates
do not form an injective direct system.  Equal rank, equal Smith type at each
window, and the existence of a basis in every individual (L_q) do not repair
this failure.

The existing window telescope kills the three structural-zero free collar
classes because their transition is zero.  It preserves the active mod-two class
whose transition is the identity.  This is useful cancellation evidence, but it
does not yet emit a finite free, based, torsion-free coordinate lattice that can
replace the moving (L_q).

### 1.2 Nonautonomous metric defect

The current changing-mode data consist of positive 45-dimensional fibre Grams
(G_k), transfers (T_k:V_k\to V_{k+1}), products

\[
  P_0=I,\qquad P_{k+1}=T_kP_k,
\]

and exact defects

\[
  E_k=G_k-T_k^TG_{k+1}T_k.
\]

The cap-to-bottom identity is already exact:

\[
  P_n^TG_nP_n
   =G_0-\Theta_n,
  \qquad
  \Theta_n:=\sum_{k=0}^{n-1}P_k^TE_kP_k.             \tag{1.1}
\]

The first calibrated instance has a negative diagonal witness in (E_k), so
(E_k\succeq0) is false in the present local identity metric.  The missing result
is a bound on the transported **sum** (Theta_n), not positivity of each local
defect and not a product of local inverse norms.

## 2. Supplier audit for stable moving coordinates

### 2.1 Strict filtered/Rees route

The Stacks Project defines strictness of a filtered map by

\[
  f(F^iA)=f(A)\cap F^iB
\]

and warns that a composite of strict maps need not be strict without an extra
injectivity/surjectivity hypothesis
([Filtrations, Definition 12.19.3 and Lemma 12.19.8](https://stacks.math.columbia.edu/tag/0120)).
Artin--Rees gives eventual finite control of intersections in a Noetherian
filtration
([Stacks, Artin--Rees, Tag 01YA](https://stacks.math.columbia.edu/tag/01YA)).

These results support the following **instantiable sufficient package**.

```text
StableReesCokernelTail(D,q0,r):
  R = Z[1/D];
  one fixed finitely presented graded Rees endpoint Phi^R over R[t];
  C = coker(Phi^R) is t-torsion-free;
  a fixed monic Groebner/Schreyer package proves strict specialization;
  for every q>=q0, the standard monomials of C_q are exactly
      t^(q-q0)e_1,...,t^(q-q0)e_r
      plus a bounded endpoint module supported below q0;
  multiplication by t sends this displayed basis at q to the basis at q+1;
  clearing D gives saturated integral lattices and a recorded finite owner.
```

Under these hypotheses, the tail (L_q^{st}=\langle t^{q-q_0}e_a\rangle_R)
has a literal based transition, and the bounded endpoint module is charged once.
Every field is algorithmic: colon saturation tests (t)-torsion, Gröbner normal
forms list standard monomials, and Smith/Hermite form checks the cleared integral
lattice.

**Current applicability:** `OPEN`.  The workspace has fixed-window Rees strictness
criteria and monic localized subclasses, but no single fixed Rees cokernel whose
eventual standard monomial tail equals the actual moving coordinate quotient.
Indeed the current (L_q\cong\mathbb Z^2) with naive forward maps fails the last
two fields already at (q=0\to1).  Artin--Rees alone only bounds an eventual
intersection pattern; it does not create the displayed free tail or its basis.

### 2.2 FI-modules and representation stability

Church--Ellenberg--Farb--Nagpal prove that a sub-FI-module of a finitely generated
FI-module over a Noetherian ring is finitely generated, and that over a field the
dimensions are eventually polynomial
([author PDF, Theorems A and B](https://www.math.uchicago.edu/~farb/papers/FImodNoetherian.pdf)).
An FI-module is a functor from finite sets and injections, so the transition maps
and permutation compatibility are part of the input, not consequences.

An FI route would require:

```text
FIWindowCoordinates:
  a functor from finite label sets and every injection to endpoint complexes;
  the saturated cokernels form a finitely generated FI-module;
  a stable range with injective transition maps;
  a torsion-free integral quotient and based saturated transition;
  compatibility with evaluation, primitive constant and the eventual metric.
```

**Current applicability:** `NOT SATISFIED`.  The Roy windows are ordered
orbit--jet/Rees rectangles with truncation faces, not a supplied FI functor, and
the one emitted adjacent coordinate map is zero.  Even eventual polynomial rank
would not supply a canonical or low-height integral basis.  FI theory is therefore
a possible organizational language only after the missing functor and injectivity
have independently been constructed.

### 2.3 VI-modules

Putman--Sam prove Noetherianity for `VI(R)` when (R) is a **finite** ring, and
explicitly note that `VI(Z)` is not Noetherian
([Representation stability and finite linear groups, Theorem A and Remark 1.4](https://arxiv.org/abs/1408.3694)).

**Current applicability:** `REJECTED AS AN INTEGRAL SUPPLIER`.  The desired object
is a saturated free (mathbb Z)-lattice with Smith and metric data.  Passing to
every finite ring can diagnose primary behavior but does not reconstruct one
based integral lattice or its archimedean Gram.  Invoking VI-Noetherianity over
(mathbb Z) would contradict the stated scope of the theorem.

### 2.4 General quasi-Gröbner categories

Sam--Snowden prove that representations of a quasi-Gröbner category over a
left-Noetherian ring form a Noetherian category
([Theorem 5.2.2](https://public.websites.umich.edu/asnowden/papers/catgb-090414.pdf),
[journal record](https://doi.org/10.1090/jams/859)).

This becomes relevant only after one proves that the actual window category is
quasi-Gröbner and that the endpoint/cokernel assignment is a finitely generated
representation of it.  Noetherianity would then reduce subobjects and relations to
finite categorical data.

**Current applicability:** `CONDITIONAL, NOT YET TYPED`.  No admissible order,
property `(F)`, categorical finite generation, or identification of the resulting
representation with the actual cokernel has been emitted.  Moreover, finite
generation still does not imply an eventually free rank-two tail, a primitive
basis, or a polynomial metric comparison.  `StableReesCokernelTail` remains the
more direct target.

### 2.5 Mapping telescope and derived limits

For complexes of modules, exact sequential colimits give

\[
  H(\operatorname{hocolim}K_q)=\operatorname{colim}H(K_q)
\]

([Stacks, Derived colimits, Lemmas 13.33.7--13.33.8](https://stacks.math.columbia.edu/tag/0A5K)).
Consequently a telescope preserves, kills, or identifies classes according to
their actual transition maps; it does not improve those maps.

For the present coordinate quotients, a direct system
(mathbb Z^2\xrightarrow0\mathbb Z^2\xrightarrow0\cdots) has zero colimit.
Thus telescoping the already-quotiented (L_q) cannot produce the desired stable
rank-two lattice.  A telescope remains viable only at the **full complex** level:

```text
StableComplexTelescope:
  chain maps K_q -> K_(q+1) on actual labelled complexes;
  a saturated free rank-r summand L_st of H_0(hocolim K_q);
  explicit cycles and compatible retractions at every sufficiently large q;
  finite Smith exponent and based height for the cycles/retractions;
  evaluation and metric descend to this same summand.
```

**Current applicability:** `PARTIAL`.  The unit telescope on the three ephemeral
free collar directions is explicit.  The stable torsion-free summand, compatible
retractions, and metric descent are not.

Derived inverse limits are not a shortcut.  The homotopy limit is the cone of
`1-shift` on a product, and its cohomology can contain an (R^1\!\lim) term
([Stacks, Derived limits, Tag 08TB](https://stacks.math.columbia.edu/tag/08TB)).
A usable reverse-window route would require explicit surjective restriction maps,
the Mittag--Leffler condition, vanishing (R^1\!\lim), and a finite free based
limit.  None of these reverse maps is currently defined.

### 2.6 Coordinate verdict

| Mechanism | What it genuinely supplies | Missing hypothesis on current object | Verdict |
|---|---|---|---|
| strict Rees + monic Gröbner tail | explicit eventual based coordinates and bounded endpoint defect | one fixed `t`-torsion-free actual Rees cokernel and its standard-monomial tail | **best positive target; OPEN** |
| FI module | finite generation, eventual representation/dimension behavior | FI functor, stable injectivity, integral based quotient | not currently applicable |
| VI module | Noetherianity over finite rings | integral theorem is unavailable; no metric reconstruction | reject as supplier |
| quasi-Gröbner category | finite categorical generators and relations | actual category, admissible order/property `(F)`, eventual free tail | conditional preprocessor |
| full-complex telescope | exact colimit of homology under actual transitions | stable free summand, retractions, Smith/height and metric descent | partial |
| derived inverse limit | compatible reverse-limit object plus possible `lim^1` | reverse maps, Mittag--Leffler and finite free limit | not currently applicable |

## 3. Supplier audit for accumulated metric defect

### 3.1 Direct Loewner telescope: the minimal theorem

Equation (1.1) immediately gives the exact sufficient condition

\[
  \Theta_n\preceq\theta_nG_0,qquad \theta_n<1,        \tag{3.1}
\]

and hence

\[
  P_n^TG_nP_n\succeq(1-\theta_n)G_0.                 \tag{3.2}
\]

This is the closest match to the current object.  It permits indefinite individual
(E_k), noncommuting (T_k), and cancellation between transported defects.  For
the full cap-only assembly identity one also needs

\[
  \sum_{k=0}^{n-1}(n-k)P_k^TE_kP_k
    \preceq \vartheta_n(n+1)G_0,qquad\vartheta_n<1.  \tag{3.3}
\]

The quantitative Schanuel-side requirement is only that the loss contributed by
((1-\theta_n)^{-1}), the based metric comparison and (3.3) be subcritical in
the already declared Roy parameter.  It does not assume any transcendence result.

Proposed executable record:

```text
AccumulatedMetricDefect(N,p):
  same_object_keys       : all G_k,T_k,P_k use one transported lattice bundle;
  exact_defects          : E_k = G_k - T_k^T G_(k+1) T_k;
  exact_products         : P_(k+1)=T_k P_k;
  endpoint_sum           : Theta_n = sum P_k^T E_k P_k;
  loewner_certificate    : theta_n G_0 - Theta_n is PSD;
  assembly_sum           : weighted analogue (3.3), when required;
  asymptotic_owner       : log(1/(1-theta_n)) and basis distortion charged once;
  quantifiers            : one bound for all windows and admissible fixed p.
```

For exact rational data, positive semidefiniteness can be checked by exact LDL,
principal minors with a rank certificate, or a rational factorization
(	heta_nG_0-\Theta_n=B_n^TB_n).

**Current applicability:** the identities and products are `CLOSED`; the Loewner,
weighted-assembly and uniform asymptotic fields are `OPEN`.

### 3.2 Discrete Lyapunov equation

Pogan--Preda--Preda prove that an evolution family is uniformly exponentially
stable exactly when it admits a bounded positive solution to a discrete Lyapunov
equation with uniformly positive forcing
([New York Journal of Mathematics 11 (2005), Theorem 1](https://www2.math.ethz.ch/EMIS/journals/NYJM/j/2005/11-21.pdf)).
In finite dimensions the directly usable specialization is a uniformly coercive,
bounded sequence (W_k) satisfying

\[
  W_k-T_k^TW_{k+1}T_k=Q_k,\qquad Q_k\succeq0.        \tag{3.4}
\]

Transporting and summing (3.4) gives exactly

\[
  \sum_{k<n}P_k^TQ_kP_k=W_0-P_n^TW_nP_n\preceq W_0.\tag{3.5}
\]

Thus a Lyapunov sequence is a genuine supplier for an once-paid accumulated
defect.  To use it here one must additionally prove a two-sided comparison

\[
  a_NG_k\preceq W_k\preceq b_NG_k                 \tag{3.6}
\]

with subcritical (log(b_N/a_N)), because a dynamically adapted norm unrelated
to the weighted T2 Gram does not reach the same-object consumer.

**Current applicability:** `OPEN`.  The current (E_k) has a negative witness,
so (W_k=G_k,Q_k=E_k) does not satisfy (3.4).  No alternative (W_k), uniform
coercivity, boundedness, or comparison (3.6) has been constructed.  The theorem
does not manufacture (W_k) from local pointwise eigenvalues.

### 3.3 Cocycle and exponential dichotomy

Dragičević--Preda characterize a uniform exponential dichotomy using bounded,
self-adjoint invertible Lyapunov sequences and operator inequalities; their theorem
requires invariant projections and forward/backward control
([Lyapunov theorems for exponential dichotomies in Hilbert spaces](https://web.math.pmf.unizg.hr/cnd/userfiles/downloads/papers/10%20Dragicevic%20Preda%20-%202016.pdf)).
The same paper records the admissibility characterization through invertibility of
the difference operator on (ell^2).

An applicable dichotomy package would require:

```text
CocycleDichotomyMetric:
  projections Pi_k with T_k Pi_k = Pi_(k+1) T_k;
  invertibility on the unstable fibres;
  uniform forward/backward exponential estimates;
  a Lyapunov sequence whose positive part is uniformly comparable to G_k;
  the cap and rank-28 defect lie in declared bundles;
  projection/basis heights are subcritical.
```

**Current applicability:** `NOT SATISFIED`.  No invariant stable/unstable
projection or two-sided evolution estimate exists.  Pointwise eigenvalues of the
moving matrices are not cocycle exponents.  Moreover an indefinite Krein/Lyapunov
form for a dichotomy is not itself the positive Gram required by the assembly.
This route is useful if a natural splitting emerges, but it is stronger than the
direct Loewner target (3.1).

### 3.4 Riccati route

Discrete time-varying Riccati theory produces positive storage metrics under
stabilizability/detectability or Popov positivity hypotheses.  For example,
Nishimura--Kano give a periodic discrete theorem relating the unique nonnegative
periodic solution and closed-loop stability to stabilizability and detectability
([journal article and DOI](https://doi.org/10.9746/sicetr1965.14.486)); Hager's
operator treatment explains the corresponding uniform hypotheses for time-varying
systems
([SIAM paper author copy](https://people.clas.ufl.edu/hager/files/Riccati.pdf)).

**Current applicability:** `NOT YET TYPED`.  There is no declared control operator,
observation operator, quadratic cost, uniform controllability, or detectability for
the T2 changing-mode system.  Treating residual coordinates as controls is only a
proposal until the actual cap/rank-28/bottom incidence is identified.  Riccati
theory could then optimize a complement metric, but at present it adds more missing
hypotheses than the direct Lyapunov/Loewner route.

### 3.5 Krein and Loewner boundaries

Krein-space or variable-sign Lyapunov functions naturally encode an exponential
dichotomy, not a positive source Gram.  They become useful only with the invariant
splitting and a controlled conversion of the positive component back to (G_k).
They do not weaken the missing fields in Section 3.3.

Loewner order, by contrast, is exactly the right output language, but it is not an
external source of (3.1).  The identity (1.1) reduces the proof to positivity of one
explicit matrix.  Local inequalities

\[
  T_k^TG_{k+1}T_k\succeq(1-\varepsilon_k)G_k
\]

give a product bound, but they are acceptable only if
(sum_k\varepsilon_k) has a proved subcritical bound.  Replacing that proof by
“each step is well conditioned” recreates the forbidden window-length multiplier.

### 3.6 Metric verdict

| Mechanism | Instantiable output | Current missing hypothesis | Verdict |
|---|---|---|---|
| exact Loewner telescope | direct lower bound on the actual cap orbit | uniform PSD certificate for (3.1), plus (3.3) if full assembly is used | **best minimal target; OPEN** |
| discrete Lyapunov equation | endpoint potential whose transported forcing sums once | bounded coercive `W_k`, PSD `Q_k`, comparison to actual `G_k` | strong positive supplier; OPEN |
| exponential dichotomy/cocycle | stable/unstable bundles and adapted Lyapunov sequence | invariant projections, two-sided estimates, same-object positive part | conditional and stronger than needed |
| Riccati | optimized storage/complement metric | control/observation typing and uniform stabilizability/detectability | not currently typed |
| Krein metric | indefinite form detecting dichotomy | positive-Gram conversion and invariant splitting | diagnostic only |
| stepwise Loewner bounds | product estimate controlled by `sum epsilon_k` | summable/subcritical relative defects | usable only with a global sum theorem |

## 4. Recommended supplier order

### 4.1 Stable coordinates

First attempt `StableReesCokernelTail`, using the already present fixed localized
monic Rees/Schreyer machinery.  The decisive computation is not another list of
windowwise Smith factors.  It is the standard-monomial tail of **one** fixed Rees
cokernel and the action of (t) on that tail.

If that tail is not free or multiplication by (t) has torsion, retain the full
complex and compute `StableComplexTelescope`.  FI/VI should not be introduced
unless an actual injection-category functor is first emitted.

### 4.2 Metric defect

Compute the exact finite-window matrices

\[
  \Theta_n=\sum_{k<n}P_k^TE_kP_k
\]

and test the generalized eigenvalues of ((\Theta_n,G_0)), separately by parity
and across the central defect.  Search first for a rational factorization of
(	heta_nG_0-\Theta_n).  This directly targets the needed theorem and allows
signed cancellation.

Only if a stable pattern suggests an adapted potential should one solve the
backward Lyapunov recursion for (W_k), followed by the mandatory comparison
(3.6).  Exponential dichotomy or Riccati theory should be used only when their
extra projections/control maps arise naturally from the seven-layer decomposition.

## 5. Final status

```text
external theorem classes audited:                     COMPLETE FOR STATED SCOPE;
fixed-window saturated cokernels:                     CLOSED;
naive adjacent persistent coordinate map:             DISPROVED (zero);
StableReesCokernelTail instance:                       OPEN;
StableComplexTelescope free coordinate instance:      OPEN;
exact cap-to-bottom defect identity:                  CLOSED;
individual-defect positivity in current metric:       DISPROVED;
uniform accumulated Loewner bound:                    OPEN;
bounded comparable discrete Lyapunov sequence:        OPEN;
exponential dichotomy/Riccati hypotheses:             NOT CURRENTLY SATISFIED;
Schanuel or equivalent conjectural input used:         NONE.
```


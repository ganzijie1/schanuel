# Schanuel Iwasawa-tower audit for ActualRoyJetDivisorSeparation

Date: 2026-11-27

## 1. Verdict

Classical, multivariable and noncommutative Iwasawa theory, Coleman power
series, p-adic logarithms/regulators, Kummer towers and the proved
Ax--Schanuel theorems do not currently control the value of an actual Roy
determinant section at an arbitrary prescribed complex exponential point.

The obstruction is structural, not merely a missing estimate.  Standard
Iwasawa data are functorial in an algebraic or p-adic tower.  They do not see
which transcendental complex embedding of the base function field has been
selected.  The same Kummer tower, norm-compatible units, Iwasawa module and
characteristic element can be evaluated at complex embeddings where the
base determinant value is arbitrarily small or not small.

An exact universal counterexample is supplied by

\[
 K=\mathbf Q(T),\qquad \delta=1-T.                  \tag{1.1}
\]

Let `F_infinity/Q` be any fixed cyclotomic `Z_p`-extension and put
`K_infinity=K F_infinity`.  The tower, the pullback divisors of `delta`, and
every Iwasawa module functorially built from them are independent of the
complex embedding `sigma_tau:T->tau`.  But

\[
 |\sigma_\tau(\delta)|=|1-\tau|.                    \tag{1.2}
\]

This can be arbitrarily small.

There is also an exact Kummer norm prototype.  Fix a primitive `p`-th root
of unity, put `K_n=Q(zeta_p,T_n)`, recursively impose
`T_{n+1}^p=T_n`, and put `u_n=1-T_n`.  Along each degree-`p` radical
subextension,

\[
 N_{K_{n+1}/K_n}(u_{n+1})=u_n.                     \tag{1.3}
\]

Thus `(u_n)` has the formal norm-coherence required by a Coleman/Kummer
package at the finite prototype level.  This norm identity and the genuine
cyclotomic Iwasawa tower above are both insensitive to `sigma_tau`.
Consequently no invariant depending
only on the classical tower, its characteristic ideal/element, Coleman
series or p-adic regulator can uniformly bound the Green defect at an
arbitrary complex embedding.

```text
CLASSICAL_IWASAWA_CONTROLS_P_PRIMARY_TOWER_DATA        TRUE
MULTIVARIABLE_IWASAWA_ADDS_COMPLEX_EMBEDDING_CONTROL   FALSE
NONCOMMUTATIVE_K1_ADDS_COMPLEX_EMBEDDING_CONTROL        FALSE
COLEMAN_SERIES_REQUIRES_NORM_COHERENT_LOCAL_UNITS       TRUE
COLEMAN_SERIES_CONTROLS_ARBITRARY_COMPLEX_VALUE         FALSE
P_ADIC_LOG_REGULATOR_CONTROLS_ARBITRARY_COMPLEX_LOG     FALSE
KUMMER_TOWER_DETECTS_COMPLEX_LOG_BRANCH                 FALSE
AX_SCHANUEL_GIVES_EFFECTIVE_FIXED_POINT_LOWER_BOUND     FALSE
ABSTRACT_TOWER_DETERMINES_ROY_GREEN_DEFECT              FALSE
CLASSICAL_IWASAWA_ROUTE_STRUCTURAL_NOGO                 PROVED
ARCHIMEDEAN_ANCHORED_IWASAWA_CONTROL                    NEW_OPEN_INTERFACE
ACTUAL_ROY_JET_DIVISOR_SEPARATION                       OPEN
SCHANUEL_PROVED                                          FALSE
```

The only viable "new Iwasawa tool" must therefore enlarge Iwasawa theory by
an explicitly branch-framed archimedean regulator and a cross-place control
law.  Section 7 defines the exact interface.  No claim is made that it has
been constructed.

## 2. What the established theories actually control

### 2.1 Classical one-variable theory

For a cyclotomic or other `Z_p`-extension `F_infinity/F`, the Iwasawa algebra
is

\[
 \Lambda=\mathbf Z_p[[\Gamma]]\simeq\mathbf Z_p[[S]]. \tag{2.1}
\]

Finitely generated torsion `Lambda`-modules package inverse limits of
`p`-primary class groups, Selmer groups or related Galois modules.  Their
characteristic ideals control finite-level growth and specializations.  This
is finite-place arithmetic attached to an algebraic number/global field
tower.  It has no input slot for a chosen transcendental complex embedding
of `Q(T)`.

The AMS survey [*Iwasawa Theory: A Climb Up*](https://www.ams.org/journals/notices/201901/rnoti-p16.pdf)
states the classical structure theorem and the characteristic ideal in this
scope.

### 2.2 Multivariable theory

For `Gamma~=Z_p^d`, the coefficient ring becomes a multivariable completed
group ring.  Control and specialization compare Selmer/Iwasawa modules over
`Z_p^d`- and `Z_p^e`-subextensions.  Tan's
[*Selmer groups over Z_p^d-extensions*](https://arxiv.org/abs/1205.3907)
explicitly studies how the characteristic ideal varies under such algebraic
subextensions.

Adding Iwasawa variables adds independent `p`-adic Galois directions.  It
does not turn a complex evaluation `T->tau` into a continuous Iwasawa
character.  Complex continuous characters of the compact pro-`p` group that
arise at finite order take values in `p`-power roots of unity; they do not
parameterize arbitrary complex points.

### 2.3 Noncommutative theory

For a suitable compact `p`-adic Lie group `G`, a characteristic element lives
in `K_1` of a localization of `Lambda(G)`.  Venjakob relates evaluations at
Artin representations to twisted Euler characteristics and applies the
construction to division-point extensions of elliptic curves.  See
[*Characteristic Elements in Noncommutative Iwasawa Theory*](https://www.mathi.uni-heidelberg.de/~venjakob/papervenjakob/venjakob08-en.html)
and the [original preprint](https://arxiv.org/abs/math/0311446).

Replacing an ideal by a localized `K_1` element handles noncommuting Galois
directions.  Its evaluations are still representation-theoretic and p-adic;
they do not evaluate a determinant section at an arbitrary complex
transcendental point.

## 3. Coleman series and p-adic regulators

Coleman's theorem starts with a norm-compatible sequence of units in a
cyclotomic or Lubin--Tate tower of local fields and produces a unique power
series interpolating its values at division points.  The norm operator and
Coleman map convert this local unit system into an Iwasawa-algebra element.
The original source is Coleman,
[*Division Values in Local Fields*](https://doi.org/10.1007/BF01390028),
Invent. Math. 53 (1979), 91--116.

The hypotheses are decisive:

1. a fixed nonarchimedean local field;
2. a specified division tower;
3. a norm-coherent sequence of local units;
4. interpolation at p-adic division points.

An arbitrary complex number `alpha=exp(t)` need not be algebraic, need not
define an element of any finite extension of `Q_p`, and does not canonically
produce a norm-compatible local-unit sequence.  Choosing an abstract
embedding of the finitely generated relation field into `C_p` supplies a
different p-adic realization; it gives no comparison between p-adic size and
the original complex size.

Likewise, p-adic logarithmic-form and regulator theorems concern logarithms
of algebraic p-adic numbers under explicit local hypotheses.  Yu's
[*Report on p-adic Logarithmic Forms*](https://doi.org/10.1017/CBO9780511542961.003)
records this algebraic-number scope.  A product formula can compare their
p-adic and complex places because they belong to one global algebraic number.
The Roy determinant section evaluated at a transcendental function-field
point is not such a number.

At the branch level the mismatch is exact.  A Kummer tower attached to
`alpha=exp(t)` is unchanged under

\[
 t\longmapsto t+2\pi i k.                            \tag{3.1}
\]

The additive Roy jets generally change.  Hence unframed Kummer, Coleman and
p-adic logarithmic data cannot recover the required complex logarithm lift.

## 4. Exact embedding-invisibility theorem

> **Tower embedding-invisibility theorem.**  Let `I` be any invariant
> functorially determined by an abstract algebraic tower `(K_n/K)`, a nonzero
> model section `delta in K`, its pulled-back divisors, norm and transfer
> maps, optional compatible Kummer units, and any Iwasawa modules, Fitting
> ideals or characteristic elements built from those data, but not by a
> chosen complex embedding.  There is no function of `I` alone giving a
> positive lower bound for `|sigma(delta)|` simultaneously for every complex
> embedding `sigma:K->C`.

**Proof.**  Use the genuine cyclotomic tower `K F_infinity/K` above.  It, the
section `delta=1-T`, and every pulled-back divisor are defined before choosing
`sigma_tau`.  Thus all functorial tower invariants are identical for all
`tau`.  Choosing transcendental `tau=1+epsilon`, with nonzero `epsilon`
arbitrarily small, gives `|sigma_tau(delta)|=|epsilon|`.  No positive lower
bound depending only on the tower invariant can hold.

The independent Kummer prototype is governed by the polynomial identity

\[
 \prod_{\zeta^p=1}(1-\zeta X)=1-X^p               \tag{4.1}
\]

and proves (1.3) at every radical step.  It confirms that adding explicit
norm-coherent Kummer elements does not insert the missing complex embedding.
QED.

The theorem remains true if one uses all primes, multivariable radical
towers or noncommutative characteristic elements: the abstract algebraic
data remain independent of the selected complex embedding.  It also remains
true after recording the fact that `u_0` is nonzero.  Nonvanishing is not a
quantitative Green-potential bound.

This no-go is deliberately scoped.  It does not exclude a theory whose input
already contains `sigma`, a branch framing and an independently controlled
archimedean metric.  It proves that those data cannot be recovered from the
classical tower.

## 5. Finite control prototype

The same counterexample has a small exact prototype.  Put `p=3` and let
`x_{n+1}^3=x_n`.  Then

\[
 \operatorname{Res}_X(X^3-x_n,1-X)=1-x_n,          \tag{5.1}
\]

so the element `1-x_{n+1}` has norm `1-x_n`.  In the finite group ring, if
`gamma` has order `3`,

\[
 (\gamma-1)(1+\gamma+\gamma^2)=\gamma^3-1=0.       \tag{5.2}
\]

More generally, for the Iwasawa finite-level polynomials

\[
 \omega_n(S)=(1+S)^{p^n}-1,                         \tag{5.3}
\]

one has the exact control factorization

\[
 \omega_{n+1}(S)=\omega_n(S)
   \sum_{j=0}^{p-1}(1+S)^{jp^n}.                    \tag{5.4}
\]

Equations (5.1)--(5.4) exhibit genuine norm, trace and level-control data.
None contains `tau`.  Specializing the base function `1-T` at
`T=1+epsilon` changes only the complex value to `-epsilon`; all finite
identities remain unchanged.  The checker verifies these statements exactly
without constructing large number fields.

## 6. Why Ax--Schanuel does not add the missing control

Ax's theorem proves Schanuel-type transcendence-degree inequalities in a
differential field.  See Ax,
[*On Schanuel's Conjectures*](https://annals.math.princeton.edu/1971/93-2/p03).
When an arbitrary complex tuple is treated as constant, all derivations
vanish and the functional rank mechanism disappears.

The pure and mixed period-map theorems similarly control atypical algebraic
intersections of varying period maps.  Gao--Klingler prove the mixed theorem
for admissible graded-polarized integral variations; see the
[*Math. Annalen article*](https://link.springer.com/article/10.1007/s00208-023-02614-w).
These theorems do not provide:

* an effective lower bound for one fixed determinant value;
* a characteristic ideal for that value;
* a comparison of p-adic and complex sizes at a transcendental point;
* a branch-sensitive archimedean regulator.

Ax--Schanuel can prove that a functional determinant is not identically zero
or classify an exceptional locus.  `ActualRoyJetDivisorSeparation` asks how
close the actual fixed point is to that divisor, on the
`exp(-N^(54/15+o(1)))` scale.  Dimension theory does not supply this metric
separation.

The fact that a "p-adic Schanuel conjecture" is still an additional
assumption is also explicit in Mariaule,
[*p-adic exponential ring, p-adic Schanuel's conjecture and decidability*](https://arxiv.org/abs/1408.0900),
whose decidability conclusion is conditional on that conjecture.

## 7. A precise genuinely new tool

The minimum extension of Iwasawa theory that would address the Roy divisor
is the following interface.  It is a definition/target, not a proved result.

```text
ArchimedeanAnchoredIwasawaControl(N,p,sigma):
  data:
    K                 relation function field;
    sigma: K -> C     actual branch-framed Roy embedding;
    delta_N           actual primitive jet-determinant section;
    K_infinity/K      labelled Kummer or p-adic Lie tower;
    C_Iw,N            perfect Iwasawa control complex over Lambda;
    xi_N              characteristic element/determinant trivialization;

  same-object clause:
    the augmentation/boundary of xi_N is the divisor class of delta_N,
    with its primitive model coordinate, not only up to an unowned unit;

  finite control clause:
    all local cohomology, conductor, discriminant, saturation and
    specialization terms have total cost <=N^(52/15+o(1));

  archimedean regulator clause:
    a branch-sensitive map Reg_sigma on the same determinant line satisfies
      Reg_sigma(xi_N)
        =g_sigma(div(delta_N))+O(N^(52/15+o(1)));

  reciprocity clause:
    Reg_sigma(xi_N) plus the normalized finite/p-adic regulators is zero,
    with the finite terms bounded above by N^(52/15+o(1));

  conclusion:
    g_sigma(div(delta_N))<=N^(52/15+o(1)), hence
    ActualRoyJetDivisorSeparation and the 54/15 versus 52/15 contradiction.
```

The same-object and finite-control clauses resemble established determinant
and Iwasawa-control formalisms.  The archimedean regulator and reciprocity
clauses are new.  The embedding-invisibility theorem proves they cannot be
constructed functorially from the unframed tower alone.

Adding `Reg_sigma` as an arbitrary real functional would be vacuous: one can
set it equal to the desired Green defect.  A valid construction must derive
it from a metrized global object and prove the reciprocity/cost bound
independently.  This is precisely the anchored point-to-model burden, now
stated in Iwasawa language.

## 8. Candidate research direction and exact gate

There is one non-vacuous direction worth retaining.  Construct a perfect
complex on an arithmetic model of the relation variety whose finite
realizations recover the Kummer/Iwasawa complexes and whose complex
realization is the branch-framed principal-parts determinant line.  Then seek
an arithmetic determinant-of-cohomology identity

\[
 \widehat{\deg}\det C_{global}
 =g_\sigma(\operatorname{div}\delta_N)
  +\sum_{v<\infty}\operatorname{Reg}_v(\xi_N)       \tag{8.1}
\]

with the distinguished point carrying effective weight and with all anomaly
terms bounded on the `52/15` scale.

Equation (8.1) is not classical Iwasawa theory: standard arithmetic-model
metrics integrate over the archimedean parameter space and assign the single
transcendental point mass zero.  A construction of (8.1) would be the new
tool.  Until it is proved, characteristic ideals and Coleman series provide
finite-place organization only.

The exact research gate is therefore:

```text
FramedIwasawaGreenReciprocity:
  construct (8.1) for the actual delta_N and sigma,
  without defining the archimedean term by the desired equality,
  and prove total non-archimedean/anomaly exponent <=52/15.
```

## 9. Status

```text
CLASSICAL_ONE_VARIABLE_LITERATURE_AUDITED             YES
MULTIVARIABLE_CONTROL_LITERATURE_AUDITED               YES
NONCOMMUTATIVE_CHARACTERISTIC_ELEMENT_AUDITED          YES
COLEMAN_NORM_COHERENT_UNIT_SCOPE_AUDITED               YES
P_ADIC_LOG_REGULATOR_SCOPE_AUDITED                     YES
AX_SCHANUEL_SCOPE_AUDITED                              YES
FINITE_KUMMER_IWASAWA_PROTOTYPE                        VERIFIED
UNFRAMED_TOWER_TO_COMPLEX_GREEN_BOUND                  IMPOSSIBLE
FRAMED_IWASAWA_GREEN_RECIPROCITY                       OPEN
ARCHIMEDEAN_ANCHORED_IWASAWA_CONTROL                   OPEN
ACTUAL_ROY_JET_DIVISOR_SEPARATION                      OPEN
SCHANUEL_PROVED                                        FALSE
```

## 10. Reproducibility

Run

```text
python computations/check_schanuel_iwasawa_tower_actualroy_divisor_separation.py
```

The low-memory checker verifies Kummer norm coherence by resultants, the
finite Iwasawa control factorization, branch invariance and exact
embedding-invisibility at the finite prototype level.

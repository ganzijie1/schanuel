# T4-R2 anchored jet determinant: arithmetic-model metric audit

Date: 2026-11-27

## 1. Verdict

None of the currently available arithmetic-model metrics anchors the
distinguished Roy embedding on the R2, `H=3` relation-conditioned determinant
line while retaining the formal `2/15` determinant margin.

The obstruction is now metric rather than algebraic.  The principal-parts
complex already supplies the correct function-field line, primitive model
section, factorial coordinate `4`, and tangent character `(det J)^4`.
Arakelov/Deligne, Wronskian, Chow/resultant and model-lattice constructions
can all record that algebraic section.  They do not provide a lower bound at
one prescribed transcendental complex point.

There is a precise sufficient replacement.  Let `delta_N` be the nonzero
primitive determinant section, let `r_N=N^(37/15+o(1))`, and let
`V_N=N^(17/15+o(1))`, `H_N=N^(15/15+o(1))`.  If an arithmetic model metric
satisfies

\[
 h_{model}(\delta_N)\le r_NH_N+o(r_NV_N)             \tag{1.1}
\]

and its Green/divisor defect at the actual Roy embedding satisfies

\[
 g_{\sigma}(\operatorname{div}\delta_N)
       =o(r_NV_N),                                   \tag{1.2}
\]

then the point-to-model identity gives

\[
 -\log\|\delta_N(\sigma)\|
 \le r_NH_N+o(r_NV_N),                              \tag{1.3}
\]

contradicting a nonzero Roy wedge of size
`exp(-r_NV_N+o(r_NV_N))`.  This is the exact
`AnchoredGreenDefectLemma`.

No audited standard theorem proves (1.2).  Moreover, there is a strict
universal no-go: for arbitrary transcendental embeddings, primitive
polynomials of bounded Mahler/coefficient complexity can take values smaller
than the exponential of every polynomial in their complexity.  Consequently
no Arakelov, Deligne, Chow, resultant or lattice metric depending only on the
ordinary model complexity can imply (1.2) uniformly.  A proof for the actual
Schanuel/Roy embedding must use its relation-conditioned structure and is a
new quantitative transcendence theorem.

```text
H3_RELATION_FIELD_LINE_AND_SECTION                    CONSTRUCTED
H3_FACTORIAL_AND_TANGENT_CHARACTER                    4_DELTA_TO_4
FULL_DETERMINANT_ROY_GAIN_EXPONENT                    54/15
FULL_DETERMINANT_MODEL_HEIGHT_EXPONENT                52/15
AVAILABLE_MARGIN_EXPONENT                             2/15
STANDARD_MODEL_MEASURE_AT_ROY_POINT                   ZERO
MINIMUM_ATOM_WEIGHT_DECAY_EXPONENT                    GAMMA_LESS_THAN_2/15
MODEL_COMPLEXITY_UNIFORMLY_BOUNDS_POINT_DEFECT         FALSE
WRONSKIAN_NONVANISHING_BOUNDS_POINT_VALUE              FALSE
CHOW_RESULTANT_PRIMITIVITY_BOUNDS_POINT_VALUE          FALSE
MODEL_LATTICE_PRIMITIVITY_BOUNDS_POINT_VALUE           FALSE
DECLARED_ROY_METRIC_ANOMALY_EXPONENT                  54/15
ANCHORED_GREEN_DEFECT_LEMMA_PROVED                    CONDITIONAL_EXACT
ANCHORED_GREEN_DEFECT_BOUND_FOR_ACTUAL_ROY_SECTION    OPEN
ANCHORED_JET_DETERMINANT_DESCENT                      OPEN
SCHANUEL_PROVED                                       FALSE
```

## 2. The exact sufficient lemma

Let `B` be a normal projective arithmetic model of the relation field and
let `(L_N,||.||_model)` be the integral model of the jet determinant line.
Let `delta_N` be a nonzero rational section.  At the distinguished complex
point `sigma`, define the normalized point defect by the point-to-model
decomposition

\[
 -\log\|\delta_N(\sigma)\|_{model}
 =h_{model}(\delta_N)
  +g_\sigma(\operatorname{div}\delta_N)+O(s_N),      \tag{2.1}
\]

where `s_N` contains fixed-model, boundary and normalization terms.  On a
curve this is Jensen/Green decomposition; in higher dimension it is the
corresponding Green-current potential after choosing the fixed polarization.

> **AnchoredGreenDefectLemma.**  Suppose the same nonzero section
> `delta_N` satisfies the Roy upper bound
> \[
> -\log\|\delta_N(\sigma)\|\ge r_NV_N-o(r_NV_N),
> \]
> the global model-height bound (1.1),
> `s_N=o(r_NV_N)`, and the divisor-potential bound (1.2).  If
> `H_N/V_N->0`, then these inequalities are inconsistent for all sufficiently
> large `N`.

The proof is immediate but not circular: substitute (1.1)--(1.2) in (2.1)
to get an upper bound `o(r_NV_N)`, while the Roy wedge gives a lower bound
`r_NV_N-o(r_NV_N)`.  The content of the missing theorem is exactly a bound
for the divisor potential, not another determinant identity.

For a curve and a factorization into local zeros, (1.2) has the concrete
form

\[
 \sum_\xi m_\xi\,g_B(\sigma,\xi)=o(r_NV_N).         \tag{2.2}
\]

Thus a sufficient geometric statement is quantitative separation of the
actual determinant divisor from the Roy point.  Nonvanishing only says the
sum is finite; it gives no useful upper bound.

At the active exponents,

\[
 r_NV_N=N^{54/15+o(1)},\qquad
 r_NH_N=N^{52/15+o(1)}.                              \tag{2.3}
\]

Hence any independently proved defect of exponent at most `52/15`, or more
generally `o(N^(54/15))`, closes the metric budget.  A comparison anomaly of
the full `54/15` scale does not.

## 3. Atomic adelic weight budget

An equivalent way to ask for pointwise leverage is to place the Roy absolute
value in a proper adelic structure with positive mass `w_N`.  Applied to the
rank-`r_N` determinant, its useful contribution is

\[
 w_Nr_NV_N.                                         \tag{3.1}
\]

Write `w_N=N^{-\gamma+o(1)}`.  To dominate the ordinary determinant height
`r_NH_N`, one needs

\[
 {54\over15}-\gamma>{52\over15},
 \qquad\text{equivalently}\qquad
 \gamma<{2\over15}.                                 \tag{3.2}
\]

The standard smooth arithmetic-model measure is non-atomic, so
`w_N=0`; it fails (3.2).  Adding an atom by hand changes the product formula.
The compensating modification at the other places contains the same point
evaluation data.  Proving its positivity and total cost at most
`N^(52/15+o(1))` is equivalent to the Green-defect bound in Section 2.

Shrinking the atom does not evade this.  If its mass decays with exponent at
least `2/15`, it erases the entire formal determinant margin.  If it decays
more slowly, the construction still needs a non-circular properness and
height-comparison theorem for that atom.

## 4. Arakelov and Deligne-pairing metrics

An arithmetic model and semipositive Hermitian bundles give a legitimate
adelic/model metric on the determinant line.  Determinant of cohomology,
Deligne pairing and arithmetic Riemann--Roch then provide exact line and
degree identities.  Their standard archimedean term is an integral over
`B(C)`; changing a section value at one point does not change that integral.

The change-of-metric and Quillen anomaly formulas are exact accounting
tools.  If one modifies the model metric so that a primitive generator has
Roy norm `exp(-r_NV_N)`, the anomaly formula records a change of precisely
that scale unless a separate curvature/Green cancellation is proved.  It
does not bound the change by the model height `r_NH_N`.

This is already exact in the finite acyclic complex

\[
 0\longrightarrow\mathbf C^m
 \mathop{\longrightarrow}^{\exp(-V)I_m}\mathbf C^m
 \longrightarrow0.                                  \tag{4.1}
\]

Its algebraic determinant line is trivial, while its metric anomaly is
`mV`.  Taking `m=r_N` gives exponent `54/15`.  Algebraic acyclicity and
bulk cancellation do not reduce this sum of logarithmic singular values.

Therefore the standard Arakelov/Deligne formalism supplies the correct
container for (1.2), but no bound for it.

## 5. Wronskian and jet determinants

The order-two Wronskian is the most faithful algebraic candidate because it
already has the correct local character

\[
 4(\det J)^4.                                        \tag{5.1}
\]

For six rational/integral sections it gives a rational section of the jet
determinant line.  Fixed-order differentiation changes degree and coefficient
height only by controlled polynomial/factorial terms, so the algebraic model
budget can remain on the `52/15` scale.

But Wronskian nonvanishing is qualitative.  At a specified transcendental
point a nonzero rational Wronskian can be arbitrarily small because its
divisor can approach that point.  Lower-bounding it is precisely (2.2).
Extended-Chebyshev or total-positivity arguments may prove a real Wronskian
has fixed sign on an interval; without a quantitative distance from zero and
an arithmetic comparison, they do not give the required Roy-scale lower
bound.

Thus the Wronskian is the best same-object section, but not a supplier of its
anchored metric estimate.

## 6. Chow forms and resultants

A primitive Chow form or resultant has an honest integral coefficient
owner.  Its global Mahler/Fubini--Study height is controlled by coefficient,
degree and model data.  Evaluation at a transcendental hyperplane or point,
however, is a function-field/complex value, not a nonzero integer.

Eliminating the parameter against a minimal polynomial produces an integer
or number-field norm only when the point is algebraic.  The Roy point has no
such minimal polynomial.  Eliminating only the finite relation extension
leaves a rational function in the Noether parameters.

The obstruction is not repaired by primitivity.  There exist a fixed
transcendental `tau` and primitive polynomials

\[
 P_q(T)=T^q-1                                      \tag{6.1}
\]

with Mahler measure one and coefficient `l1` norm two, but along an infinite
sequence

\[
 0<|P_q(\tau)|<\exp(-q^q).                          \tag{6.2}
\]

The Baire construction in the point-to-model audit can choose `tau` outside
the countable exponential algebraic closure.  Equation (6.2) defeats every
bound polynomial in degree, Mahler measure and coefficient height.  Since
Chow and resultant metrics are built from those global complexities, no
universal form of (1.2) follows from them.

This is a strict no-go for arbitrary embeddings, not for a specially
structured Roy embedding.  Proving that the actual determinant sections
avoid (6.2)-type divisor concentration is exactly the new relation-
conditioned theorem required.

## 7. Model lattices and primitive coordinates

Let the model section have primitive coefficient vector `x in Z^M`.  Then
`||x||>=1`, but evaluation at the Roy point is a complex covector

\[
 \ell_\sigma(x)=\sum_jx_jm_j(\sigma).               \tag{7.1}

Primitivity does not lower-bound (7.1).  Already `x=(p,-q)` is primitive
when `gcd(p,q)=1`, while at `tau=p/q+epsilon`,

\[
 \ell_\tau(x)=p-q\tau=-q\epsilon.                   \tag{7.2}

Choosing a transcendental `epsilon` arbitrarily small leaves the lattice
coordinate primitive and makes the evaluation arbitrarily small.

Minkowski, Smith normal form and primitive Pluecker normalization control the
coefficient lattice and finite indices.  They do not control the angle of
the transcendental evaluation covector with that lattice.  Recovering the
primitive coordinate from a Roy-small exterior requires an inverse whose
determinant norm is `exp(r_NV_N-o(r_NV_N))`; this is the full `54/15`
anomaly already audited.

## 8. Strict boundary and surviving route

The following implication is invalid for every audited standard model
metric:

```text
primitive model section + bounded global height
  => subcritical lower bound at every transcendental embedding.
```

The counterexample in Section 6 is uniform enough to exclude any repair
whose loss is polynomial in the ordinary degree/height data.  The following
relation-conditioned implication remains possible and is exactly sufficient:

```text
ActualRoyJetDivisorSeparation(N,p):
  for the actual primitive determinant section delta_N,
  g_sigma(div delta_N)=o(N^(54/15)).
```

Useful stronger forms would bound the defect by `N^(52/15+o(1))`, construct
an adelic atom with decay exponent `<2/15` and the same total height, or give
a based metrized elementary modification whose Bott--Chern/Quillen anomaly
has exponent at most `52/15`.

None follows from the formal determinant line, its Wronskian character, Chow
primitivity, or a model lattice alone.  The research bottleneck is therefore
one explicit divisor-separation/metric-anomaly theorem on the actual
relation-conditioned jet section.

## 9. Status

```text
ARITHMETIC_MODEL_LINE                                  CLOSED
PRIMITIVE_RELATION_FIELD_SECTION                       CLOSED
CORRECT_H3_WRONSKIAN_CHARACTER                         CLOSED
STANDARD_MODEL_METRIC_POINTWISE_ANCHOR                 NO
STANDARD_CHOW_RESULTANT_POINTWISE_ANCHOR               NO
STANDARD_MODEL_LATTICE_POINTWISE_ANCHOR                NO
UNIVERSAL_POLYNOMIAL_POINT_TO_MODEL_BOUND              IMPOSSIBLE
ACTUAL_ROY_DIVISOR_SEPARATION                          OPEN
SUBCRITICAL_QUILLEN_BOTT_CHERN_ANOMALY                 OPEN
ANCHORED_JET_DETERMINANT_DESCENT                       OPEN
SHARED_OWNER_DETERMINANT_FRAME                         OPEN
SCHANUEL_PROVED                                        FALSE
```

## 10. Reproducibility

Run

```text
python computations/check_t4_r2_anchored_jet_determinant_model_metric.py
```

The low-memory checker verifies the H3 determinant character, determinant
and atom-weight exponent ledgers, the exact acyclic metric anomaly, and the
primitive-lattice/evaluation separation.


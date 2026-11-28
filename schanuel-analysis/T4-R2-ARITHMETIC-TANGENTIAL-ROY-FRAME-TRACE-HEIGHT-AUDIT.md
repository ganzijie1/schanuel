# T4-R2 arithmetic tangential Roy frame: trace, norm and height audit

Date: 2026-11-27

## 1. Verdict

The currently available residue-field trace/norm, Noether-normalization,
Kummer-height and multipoint-evaluation tools do not construct
`ArithmeticTangentialRoyFrame(N,p)`.

There are two separate obstructions.

First, for a relation prime of positive transcendence degree, Noether
normalization gives a finite extension

\[
 F=\operatorname{Frac}(S/p)\quad/\quad
 E=\mathbf Q(T_1,\ldots,T_d),\qquad d>0,             \tag{1.1}
\]

not a number field.  Relative trace and norm land in `E`, not in `Q`.  For a
fixed prime their degree is `O_p(1)`, so they can pay a fixed algebraic layer
once, but cannot manufacture a growing family of rational scalar rows.

Second, passing from `E` to `Qbar` by specialization changes the comparison
point.  Algebraic good-specialization theorems can preserve a chosen unit
group, but they do not put the new algebraic point exponentially close to the
distinguished Roy point, control its logarithm branches, or transfer the Roy
halo.  A theorem doing all three with subcritical degree and height would be
new anchored transcendence-measure input, not a consequence of trace,
Noether normalization or finitely generated-field height theory.

At the active exponents,

```text
B3_ALL_NODE_ROW_EXPONENT                              16/15
SHORT_FIBRE_CODIMENSION_EXPONENT                     36/15
MISSING_ROW_EXPONENT                                 20/15
ROY_GAIN_EXPONENT                                    17/15
FIXED_NOETHER_RELATIVE_DEGREE_EXPONENT                0
FIXED_RELATIVE_TRACE_TARGET                          Q(T_1,...,T_d)
FIXED_RELATIVE_TRACE_IS_Q_VALUED                     FALSE
CONJUGATE_DEGREE_TO_AMPLIFY_B3_PAST_C                >20/15
CONJUGATE_DEGREE_WITHOUT_B3_SEED                     >36/15
SHARED_PER_CONJUGATE_COST_EXPONENT                   >20/15
FULL_SCALAR_ROW_CHARGE_EXPONENT                      >36/15
PER_CONJUGATE_COST_BELOW_ROY_GAIN                    FALSE
KUMMER_HEIGHT_DETECTS_LOG_BRANCH                     FALSE
STANDARD_FG_FIELD_HEIGHT_CONTROLS_CHOSEN_EMBEDDING    FALSE
FINITE_ALGEBRAIC_MULTIPOINT_ROWS_TRANSFER_ROY_HALO    FALSE_IN_GENERAL
ARITHMETIC_TANGENTIAL_ROY_FRAME_CONSTRUCTED           FALSE
SCHANUEL_PROVED                                       FALSE
```

Thus even the more economical growing-conjugate amplification is immediately
over budget under any ordinary per-conjugate constant or polylogarithmic
charge:

\[
 {20\over15}>{17\over15}.                            \tag{1.2}
\]

The fixed-degree version is affordable but has no growing rank and has the
wrong codomain.  This is a strict dichotomy, not an optimization gap.

## 2. What fixed relative trace does prove

Assume a favorable Noether chart for the fixed relation prime, and after one
fixed localization suppose that the integral coordinate ring is finite free
of rank `e_p` over

\[
 A=\mathbf Q[T_1,\ldots,T_d].                        \tag{2.1}
\]

Multiplication by an integral element is then an `e_p` by `e_p` matrix over
`A`.  Its trace and determinant give

\[
 \operatorname{Tr}_{F/E}:F\to E,
 \qquad \operatorname{N}_{F/E}:F^\times\to E^\times. \tag{2.2}
\]

Because `p` is fixed, `e_p`, the multiplication tables and the chart
denominators have structural height `O_p(1)`.  This yields a useful positive
statement:

> **Fixed relative-trace lemma.**  A fixed finite algebraic layer above a
> favorable Noether base can be eliminated with `O_p(1)` structural cost.
> Trace-pairing against a fixed dual basis detects every nonzero element
> using at most `e_p` relative rows.

This lemma can prevent repeated payment for the same algebraic conjugates.
It does not scalarize the parameters `T_i`; every detected value still lies
in `Q(T_1,...,T_d)`.  Moreover, trace alone is not injective.  In

\[
 F=\mathbf Q(T)(w),\qquad w^2=T+1,                  \tag{2.3}
\]

one has

\[
 \operatorname{Tr}(w)=0,
 \quad \operatorname{Tr}(T)=2T,
 \quad \operatorname N(w)=-(T+1).                  \tag{2.4}
\]

The last two outputs are nonconstant rational functions, not rational
numbers.  The trace pairing repairs the kernel with two `Q(T)`-valued rows;
it does not repair the codomain.

## 3. Why fixed Noether degree cannot close the row deficit

The relation-specialized triple-ideal audit gives, even after generously
stacking one B3 packet at every current Roy node,

\[
 R_{B3}=N^{16/15+o(1)},\qquad
 C_N=N^{36/15+o(1)}.                                \tag{3.1}
\]

For a fixed relation prime, `e_p=O_p(1)`.  Applying every dual trace row to
every B3 row changes only the leading constant:

\[
 e_pR_{B3}=N^{16/15+o(1)}.                          \tag{3.2}
\]

It leaves the exponent deficit

\[
 {36-16\over15}={20\over15}.                        \tag{3.3}
\]

The rank `37/15` of the formal quotient comes from its growing tangential
coefficient module, not from the fixed algebraic degree of `F/E`.  Relative
trace cannot identify those coefficient functionals with Roy evaluation
functionals.

Noether normalization also has a reachability condition: an unconstrained
normalization need not preserve the selected Roy direction.  Even when the
favorable chart exists, however, (3.2) already proves that it does not solve
the arithmetic tangential-frame problem.

## 4. Growing conjugate degree is immediately over budget

One could try to replace the fixed field by an `N`-dependent finite
extension and use its embeddings as scalar rows.  If the existing B3 packet
of exponent `16/15` is amplified by all conjugates, crossing `C_N` requires

\[
 D_N=[L_N:E]>N^{20/15+o(1)}.                        \tag{4.1}
\]

Without the B3 seed, conjugates alone would require degree exponent
`36/15`.  Every standard determinant, integral-basis, discriminant,
denominator or all-conjugate estimate that pays even `O(1)` or `polylog(N)`
per embedding already has shared logarithmic cost

\[
 N^{20/15+o(1)},                                    \tag{4.2}
\]

while the analytic gain is only

\[
 V_N=N^{17/15+o(1)}.                                \tag{4.3}
\]

Hence this ordinary implementation is supercritical before any
specialization cost is included.  Charging each scalar output rather than
sharing the extension data gives the still larger total-row exponent
`16/15+20/15=36/15`.  Escaping both charges would require a new shared owner
theorem that controls more than `N^(36/15)` scalar rows using an extension of
degree more than `N^(20/15)` at total cost `o(N^(17/15))`; no existing trace,
norm, Kummer or adelic-height result supplies such a theorem.

There is also an analytic type failure.  The Roy halo controls one chosen
complex embedding.  A trace is a sum over all conjugates, for which there is
no halo bound.  A norm is nonlinear and multiplies the one small factor by
all uncontrolled conjugates.  Neither operation converts one-place
smallness into an arithmetic small scalar merely from finite extension
data.

The exponent statement in this section is conditional only on the ordinary
per-conjugate charging model.  It is not claimed that field degree by itself
forces a universal lower bound of (4.2).  Rather, avoiding that charge is
exactly an additional theorem the current toolchain does not contain.

## 5. Specialization does not preserve the halo

After relative trace one still has functions in `Q(T_1,...,T_d)`.  There are
only two standard ways to get rational scalars.

### 5.1 Coefficient extraction

Taking coefficients in the `T_i` is rational and integral.  It returns the
large formal tangential rank, but it has no Roy halo.  This is the previously
identified coefficient/evaluation mismatch.

### 5.2 Algebraic or rational specialization

Evaluating `T` at an algebraic point gives number-field values, and a further
number-field trace can give rational values.  But it evaluates a different
point.  For the smallest model `E=Q(T)` and distinguished embedding
`T -> tau`,

```text
relative trace of g(T) = g(T),
Roy value              = g(tau),
specialized value      = g(alpha).
```

There is no implication from small `|g(tau)|` to small `|g(alpha)|` without
a quantitative closeness and derivative estimate.  To retain an
`exp(-V_N)` halo under the known subcritical basis-growth bounds, the required
scale is of the form

\[
 |\alpha-\tau|\le \exp(-V_N+o(V_N)).                \tag{5.1}
\]

A naive rational rounding construction achieves this only with denominator
and logarithmic height `Theta(V_N)`, already critical.  Existing good
specialization theorems do not assert (5.1), do not select the required
complex embedding of the residue field, and do not uniformly compare that
height with the Roy endpoint.  It would be incorrect to infer a universal
lower bound from (5.1) for every special `tau`; instead, a subcritical
construction for the actual Schanuel point is precisely the missing
anchored specialization theorem.

Low-degree specialization also has an injectivity problem.  At any `s`
chosen scalar points `a_1,...,a_s`,

\[
 Q_s(T)=\prod_{j=1}^s(T-a_j)                        \tag{5.2}
\]

is a nonzero polynomial annihilated by all `s` evaluations.  Thus a degree
`D` univariate tangential module needs at least `D+1` evaluation rows for
injectivity; multivariate modules require their full interpolation rank.
Increasing the number of algebraic points fixes algebraic injectivity, not
the absence of a Roy halo at those points.

## 6. Why Kummer and adelic heights do not scalarize the frame

Kummer data attached to the torus point depend on the exponential
coordinates and their multiplicative relations.  They are invariant under
logarithm-branch shifts

\[
 t_i\longmapsto t_i+2\pi i k_i.                    \tag{6.1}
\]

The tangential Roy rows are branch-sensitive additive evaluations.  Hence
no construction using only the Kummer class, division tower or torus
characters can recover those rows.  A separate branch selector would need
Roy-scale approximation; the known selector analysis charges the same
critical exponent as the desired gain.

Moriwaki/Chen heights on a positive-transcendence-degree field integrate
over a measured family of archimedean places.  The prescribed complex
embedding has mass zero in the standard model.  Therefore a global height
bound does not control the pointwise value at that embedding.  Adding it as
a positive atom while retaining a controlled product formula is already a
point-to-model transcendence estimate.

Accordingly, these tools remain useful for owning divisor loss, denominators
and fixed algebraic layers.  They do not supply the missing branch-sensitive,
`Q`-valued normalized returns.

## 7. Multipoint evaluation audit

Multipoint evaluation has two distinct versions.

1. Evaluations at actual Roy nodes retain the halo, but take values in the
   transcendental residue field.  The only universally descended B3 rows at
   all current nodes have exponent `16/15`, below `C_N`.
2. Evaluations at rational or algebraic interpolation nodes can be converted
   to arithmetic scalars, but they are not evaluations at the Roy nodes and
   have no inherited halo.

Interpolation between the two packets requires an inverse sampling matrix.
If it is full rank, a winning recovery row that maps an `exp(-V_N)` packet to
a nonzero integer must have logarithmic norm at least `V_N`; if it is not
full rank, recovery is undefined.  Trace before interpolation changes the
coefficient field but does not change this norm lower bound.

Thus multipoint evaluation can choose arithmetic returns or distinguished
analytic smallness.  The present theory does not provide both on the same
greater-than-`C_N` packet.

## 8. Exact admissible interface

The desired new input can now be stated without hiding the cost:

```text
ArithmeticTangentialRoyFrame(N,p):
  input:
    the actual relation-prime quotient and actual Roy halo packet;
  output:
    more than N^(36/15+o(1)) independent Q-valued normalized rows;
  same-object clauses:
    rows factor through the relation-side endpoint,
    nonzero endpoint classes are detected,
    the selected complex Roy values retain exp(-N^(17/15+o(1))) smallness;
  budget clauses:
    total denominator, conjugate, interpolation, branch-selector and
    comparison-height losses are o(N^(17/15)).
```

No audited theorem currently satisfies this interface.  The safe reusable
replacement is only:

```text
FixedNoetherRelativeTrace(p):
  removes a fixed finite algebraic layer at O_p(1) structural cost;
  returns Q(T_1,...,T_d)-valued rows;
  gives O_p(1), not growing, row amplification;
  supplies neither Q-scalarization nor distinguished-point halo transfer.
```

The research route is therefore not closed, but the next missing theorem is
sharply isolated.  Reapplying trace/norm, generic Noether normalization,
Kummer theory or standard finitely generated-field heights cannot by itself
cross the arithmetic tangential-frame boundary.

## 9. Reproducibility

Run

```text
python computations/check_t4_r2_arithmetic_tangential_roy_frame_trace_height.py
```

The checker verifies the quadratic relative trace/norm model, the trace
kernel, the finite multipoint kernel and all active exponent comparisons.

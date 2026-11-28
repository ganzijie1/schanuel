# T4-R2 H=3 relation-conditioned determinant/cohomology-line audit

Date: 2026-11-27

## 1. Verdict

The R2, `H=3` finite template admits an exact relation-conditioned
determinant line before complex evaluation.  Its arithmetic and analytic
realizations have the same jet-homogeneity character:

\[
 \det(1\oplus J\oplus\operatorname{Sym}^2J)
       =(\det J)^4,                                 \tag{1.1}
\]

and ordinary derivatives contribute the factorial coordinate `4`.  Thus a
principal-parts/determinant-of-cohomology formulation correctly packages the
local normal-symbol owner `4 Delta^4` and the analytic B3 wedge as sections
of one line over the **relation function field**.

This is a genuine improvement in object identity, but it does not yet give
`SharedOwnerDeterminantFrame`.  The line lives over
`E=Q(T_1,...,T_d)` or over an arithmetic model of that field.  Its value at
the distinguished Roy embedding is not an integer coordinate and is not a
positive-mass place in the standard arithmetic-model height.  There are two
ways to continue, and both recover the previous obstruction:

1. retain the algebraic model metric and push/intersect over the parameter
   model: the result is an integrated determinant/Deligne/Chow height and
   does not control the single Roy embedding;
2. declare the norm of a primitive integral generator to equal the Roy
   wedge norm: this produces the desired pointwise value, but it is a freely
   chosen Hermitian metric whose anomaly is exactly the missing comparison
   cost.

A naive Chow form does not even have the correct local representation.  For
the length-six fat point it has hyperplane-scaling degree six, while the B3
jet determinant has tangent-coordinate character `(det J)^4`.  Twisting the
Chow construction by the order-two principal-parts determinant can repair
the character, but identifying the resulting line and section with the jet
determinant still requires the actual jet complex.  That returns to the
determinant-of-jets problem above.

```text
R2_H3_LOCAL_JET_RANK                                  SIX
R2_H3_ORDINARY_FACTORIAL_COORDINATE                   4
R2_H3_JET_CHANGE_OF_COORDINATES                       DET_J_TO_4
RELATION_FUNCTION_FIELD_DETERMINANT_LINE_EXISTS       TRUE
ROY_WEDGE_IS_SECTION_OF_SAME_FUNCTION_FIELD_LINE      TRUE_CONDITIONALLY
SAME_FUNCTION_FIELD_LINE_IS_INTEGER_OWNER             FALSE
NAIVE_LENGTH6_CHOW_TANGENT_CHARACTER                  TRIVIAL
NAIVE_LENGTH6_CHOW_HYPERPLANE_DEGREE                  SIX
NAIVE_CHOW_LINE_EQUALS_B3_JET_LINE                    FALSE
DELIGNE_PAIRING_CONTROLS_SINGLE_ROY_EMBEDDING          FALSE
DECLARED_ROY_NORM_ON_INTEGER_LINE_IS_CANONICAL         FALSE
DECLARED_ROY_NORM_ANOMALY_IS_MISSING_COST              TRUE
FINITE_H3_TEMPLATE_CROSSES_RANK_THRESHOLD              FALSE
SHARED_OWNER_DETERMINANT_FRAME_CONSTRUCTED             FALSE
SCHANUEL_PROVED                                        FALSE
```

Therefore primitive arithmetic coordinate and analytic wedge can coexist
canonically over the positive-transcendence-degree relation field.  They do
not coexist as an integer owner with a canonically forced pointwise metric.
The missing step remains an anchored point-to-model comparison, now isolated
as the metric descent of one explicit determinant line.

## 2. Exact R2 H=3 finite template

Let `U` be a rank-two tangent/normal space with coordinates `(f,t)`, and set

\[
 Q_3=\operatorname{Sym}^{<3}U
    =\langle1,f,t,f^2,ft,t^2\rangle.                \tag{2.1}
\]

The B3 ordinary-derivative rows are

\[
 (1,\partial_f,\partial_t,
   \partial_f^2,\partial_f\partial_t,\partial_t^2)|_0. \tag{2.2}
\]

On the displayed monomial basis their matrix is diagonal:

\[
 \operatorname{diag}(1,1,1,2,1,2),                 \tag{2.3}
\]

so its determinant is `4`.  Under a change of first-order coordinates with
Jacobian `J`, the graded jet target transforms as

\[
 1\oplus J\oplus\operatorname{Sym}^2J.              \tag{2.4}
\]

For rank two,

\[
 \det(\operatorname{Sym}^2J)=(\det J)^3,            \tag{2.5}
\]

and (1.1) follows.  In the transverse relation chart this is exactly the
previously certified coordinate

\[
                         4\Delta^4.                 \tag{2.6}
\]

This calculation identifies the algebraic line, not merely its dimension.
Writing `P^2` for order-two principal parts, the determinant section belongs
to

\[
 \mathcal L_{jet}
   =\det(P^2)\otimes\det(Q_3)^{-1}.                 \tag{2.7}
\]

Any six labelled sections whose order-two jets are independent give another
coordinate of this same line after base change to their coefficient field.

## 3. What determinant of cohomology genuinely supplies

The six-term finite evaluation complex can be written

\[
 C^\bullet=[W\mathop{\longrightarrow}^{j^2}P^2],    \tag{3.1}
\]

where `W` is the selected rank-six coefficient submodule.  Its determinant
line is

\[
 \det C^\bullet=(\det W)^{-1}\otimes\det P^2.       \tag{3.2}
\]

The determinant functor gives three exact positive facts.

1. Integral bases give a primitive arithmetic coordinate before evaluation.
2. The complex determinant `det(j^2)` is the analytic B3 wedge after applying
   the distinguished embedding.
3. Basis changes act on both realizations with the same determinant
   character, including the `(det J)^4` tangent weight.

If the relation point is generic, however, (3.1)--(3.2) are defined over
the residue/function field `F`, not over a number field.  A nonzero section

\[
 \delta_W\in\mathcal L_{jet}(F)                    \tag{3.3}
\]

can have both a primitive model coordinate and a Roy value
`sigma(delta_W)`.  The primitive coordinate is a polynomial/rational
function record; it is not the scalar `sigma(delta_W)` and is not a nonzero
integer lower bound for that scalar.

This is already visible over `Q(T)`: the section `delta=T` has primitive
coefficient vector `(0,1)`, while its distinguished value is an arbitrary
transcendental `tau`.  Coefficient primitivity gives no pointwise lower bound
for `|tau|`.

Thus determinant of cohomology closes **line identity over the relation
field**, but not the passage from a model section to a selected arithmetic
place.  Knudsen--Mumford functoriality accounts for the line once the complex
is specified; it does not manufacture the missing place.

## 4. Why the Hermitian metric is otherwise free

On a one-dimensional complex line with generator `e`, every positive number
can be declared to be `||e||`.  Replacing

\[
 ||e||_0\quad\hbox{by}\quad ||e||_1=e^{-\lambda}||e||_0 \tag{4.1}
\]

does not alter the integral line or its primitive generator.  It changes its
Arakelov degree/anomaly by `lambda`.

Consequently, taking an integral determinant line and defining

\[
 ||e||_{Roy}=|\det Y_{Roy}|                          \tag{4.2}
\]

is always formally possible.  It is not a theorem.  If all six entries per
column are `exp(-V)`-small, then

\[
 -\log||e||_{Roy}\ge6V-3\log6.                     \tag{4.3}
\]

The comparison between (4.2) and a model/Quillen metric therefore contains
the full Roy precision unless an independent geometric anomaly estimate is
proved.

The two-term acyclic complex `C --a--> C` is the minimal warning: its
algebraic determinant line is canonically trivial, but the induced torsion
metric contains `log|a|`.  Acyclicity, determinant functoriality and
cohomological cancellation do not bound that metric.  Bismut--Gillet--Soule
anomaly formulas provide an exact ledger for it, not a subcritical estimate
without additional curvature and spectral input.

For a direct sum of `m` independent H3 blocks, determinant metrics multiply
and anomalies add.  Sharing the line notation does not replace `m` metric
directions by one; an exact relation or metrized cancellation must first
identify them.

## 5. Deligne pairing and the selected point

Let `pi:X->B` be a proper model and let a Deligne pairing or determinant of
cohomology produce a line `L` on `B`.  Its algebraic class and curvature are
canonical after the geometric bundles and metrics have been specified.  The
arithmetic height obtained by pushing to `Spec Z` integrates/intersects over
the arithmetic model.

For a relation field of positive transcendence degree, the distinguished
complex embedding is one transcendental complex point of `B(C)`.  It has
zero mass for the standard smooth model measure.  Hence the integrated
Deligne metric does not recover the value of a section at that point.

One can modify a Hermitian metric by a Green potential concentrated near the
Roy point.  The Deligne change-of-metric formula then faithfully records the
new local term, but positivity, boundary growth and comparison with the
model height become precisely the anchored point-to-model theorem.  The
pairing does not make those estimates automatic.

In the finite H3 template there is no proper family whose canonical metric
singles out the actual Roy embedding.  Introducing a skyscraper at that
embedding is not an algebraic elementary modification because the point is
not a closed algebraic point of the arithmetic model.  Treating it as an
analytic modification again yields (4.1), a free metric anomaly.

## 6. Chow-form comparison

Consider the length-six Artin algebra

\[
 A=\mathbf Q[f,t]/(f,t)^3.                          \tag{6.1}
\]

For a linear form `L=a+bf+ct`, multiplication by `L` is upper triangular in
the degree filtration, with diagonal entry `a` six times.  Therefore

\[
 \operatorname N_A(L)=\det(m_L)=a^6.               \tag{6.2}
\]

This is the local Chow/norm character of the length-six fat point.  It has
hyperplane-scaling degree six, but under a tangent-coordinate change `J` it
does not acquire `(det J)^4`; the support value `a` is unchanged.  The B3
jet determinant instead measures the full principal-parts frame and has the
character (1.1).

Thus a primitive Chow form can provide an integral polynomial owner, but its
ordinary evaluation is not the Roy jet wedge.  Adding the determinant of the
principal-parts frame supplies the missing `(det J)^4` twist.  Equality with
the jet section then requires a based isomorphism furnished by the actual jet
complex; matching the character alone does not furnish it.  Once that based
isomorphism is supplied, the object is of jet/determinant-of-cohomology type,
and the function-field/selected-metric obstruction of Sections 3--5 returns.

This also explains why matching only total scalar degree is insufficient.
The Chow degree six and the rank-six determinant agree under simultaneous
rescaling of all hyperplane coefficients, while their `GL(U)` characters
differ.  A same-owner theorem must match the full representation character,
not just one numerical degree.

## 7. Rank limitation of the finite template

The exact H3 construction gives six rows at one relation-specialized node.
Even if repeated at every current Roy node, its descended arithmetic rank has
exponent

\[
 2k={16\over15}<{36\over15}=3u-d.                  \tag{7.1}
\]

The determinant line packages whatever independent rows already exist; it
does not increase the rank of the underlying evaluation map.  Therefore the
finite template cannot by itself force a nonzero determinant on the Roy-short
space.

The useful positive outcome is narrower: if a future construction produces
more than `C_N` relation-compatible jet rows, (2.7) specifies the correct
local determinant character and prevents a false Chow normalization.  It
does not produce those rows.

## 8. Exact next interface

The surviving theorem can now be strengthened from an abstract shared line
to a metrized descent statement:

```text
AnchoredJetDeterminantDescent(N,p):
  starts with the relation-field principal-parts line L_jet;
  supplies a saturated integral model and a primitive nonzero section delta_N;
  supplies more than C_N actual relation-compatible Roy rows before selection;
  proves that the Roy wedge is sigma(delta_N), not a separately declared norm;
  descends/pushes L_jet to an arithmetic line whose metric gives positive
      controlled weight to sigma;
  bounds the Bott-Chern/Quillen/Green, boundary, discriminant and finite
      anomalies by r_N H_N+o(r_N V_N), without an r_N V_N comparison term.
```

Neither determinant of cohomology, Deligne pairing nor Chow-form
functoriality proves the fifth and sixth clauses.  They give the correct
containers and homogeneity bookkeeping.  The actual anchored metric descent
remains new transcendence input.

## 9. Status

```text
H3_PRINCIPAL_PARTS_LINE_HAS_CORRECT_LOCAL_OWNER       TRUE
H3_ARITHMETIC_AND_ANALYTIC_SECTIONS_SHARE_F_LINE      TRUE
H3_LINE_DESCENDS_WITH_POINTWISE_ROY_METRIC_TO_Z       NOT_PROVED
QUILLEN_ANOMALY_FORMULA_BOUNDS_THE_ANOMALY            FALSE
DELIGNE_PAIRING_CREATES_POSITIVE_MASS_AT_ROY_POINT     FALSE
CHOW_TOTAL_DEGREE_MATCH_IMPLIES_JET_CHARACTER_MATCH    FALSE
PRINCIPAL_PARTS_TWIST_REPAIRS_CHOW_CHARACTER           TRUE
PRINCIPAL_PARTS_TWIST_SOLVES_ANCHORED_METRIC_DESCENT   FALSE
ANCHORED_JET_DETERMINANT_DESCENT                       OPEN
SHARED_OWNER_DETERMINANT_FRAME                         OPEN
SCHANUEL_PROVED                                        FALSE
```

## 10. Reproducibility

Run

```text
python computations/check_t4_r2_h3_relation_conditioned_determinant_line.py
```

The checker verifies the six-dimensional jet template, factorial coordinate,
`(det J)^4` character, length-six Chow norm, metric-rescaling freedom and the
active rank inequality.

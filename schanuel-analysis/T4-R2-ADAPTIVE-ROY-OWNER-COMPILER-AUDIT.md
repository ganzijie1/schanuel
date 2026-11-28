# T4-R2 adaptive Roy-owner compiler audit

Date: 2026-11-27

## 1. Verdict

Let `Lambda_N` be the actual coefficient lattice, let `z_N` be a primitive
homogeneous Roy-short vector, and let

```text
ev_N:Lambda_N -> Z
```

be the literal integral functional which an actual DROC/evaluation square is
supposed to realize.  An adaptive owner package asks for a free target
`T_z`, an integral map `M_z`, a primitive `E_z`, a normalized row `epsilon_z`
and a nonzero integer `a_z` such that

\[
 M_zz=a_zE_z,\qquad \epsilon_z(E_z)=1,
 \qquad ev_N=\epsilon_zM_z.                         \tag{1.1}
\]

There is an exact and unavoidable identity:

\[
                         a_z=ev_N(z).               \tag{1.2}
\]

Consequently an algebraic package (1.1) with `a_z != 0` exists if and only if
the selected short vector already satisfies `ev_N(z) != 0`.  The converse is
the tautological rank-one package

\[
 T_z=\mathbf ZE_z,\quad M_z(x)=ev_N(x)E_z,
 \quad\epsilon_z(E_z)=1,
 \quad a_z=ev_N(z).                                 \tag{1.3}
\]

Formula (1.3) is a useful minimal equivalence, but it is not a non-circular
actual endpoint construction: it imports the evaluation row as the endpoint
map and its nonzero-owner clause is precisely the missing short-body escape
statement.

The analytic budget makes the obstruction sharper.  If

\[
 ev_N=h_NY_N,\qquad \|Y_Nz_N\|_\infty\le e^{-V_N},  \tag{1.4}
\]

then every nonzero output of (1.1) obeys

\[
 1\le |a_z|=|h_NY_Nz_N|
 \le\|h_N\|_1e^{-V_N}.                              \tag{1.5}
\]

Thus `log ||h_N||_1 >= V_N`.  A subcritical DROC row
`log(1+||h_N||_1)=o(V_N)` cannot compile a nonzero owner from a Roy-short
vector.  Allowing a denominator `D_N` only changes the lower bound to
`log(D_N||h_N||_1)>=V_N`; one of the two costs must be critical.

```text
ADAPTIVE_OWNER_PACKAGE_IMPLIES                         a=ev(z)
ALGEBRAIC_PACKAGE_WITH_NONZERO_a_EXISTS_IFF            ev(z)!=0
PRIMITIVITY_OF_z_IMPLIES_EVALUATION_NONVANISHING        FALSE
HOMOGENEOUS_ROY_SHORTNESS_IMPLIES_NONVANISHING          FALSE
SUBCRITICAL_ADAPTIVE_DROC_FOR_ROY_SHORT_z               IMPOSSIBLE
MINIMUM_ADAPTIVE_ROW_LOG_HEIGHT                         AT_LEAST_V_N
RANK_ONE_CONDITIONAL_PACKAGING                          AVAILABLE
RANK_ONE_PACKAGING_IS_NONCIRCULAR_ACTUAL_OWNER          FALSE
EXISTING_EXACT_KERNEL_SHORT_FAMILY_BLOCKS_TOTAL_COMPILER TRUE
ADAPTIVE_ROY_OWNER_COMPILER                             EQUIVALENT_TO_ESCAPE
SCHANUEL_PROVED                                         FALSE
```

The correct remaining gate is therefore not an endpoint compiler.  It is a
selection theorem producing a Roy-short primitive `z_N` outside the kernel
of one independently constructed, subcritical, actual-labelled evaluation
functional.  Only after that independent nonvanishing theorem is available
does (1.3), or a genuine endpoint refinement of it, become harmless.

## 2. The algebraic equivalence

Assume (1.1).  Applying `epsilon_z` to its first equation gives

\[
 ev_N(z)=\epsilon_zM_zz
        =a_z\epsilon_z(E_z)=a_z.                    \tag{2.1}
\]

This uses no metric, determinant, Smith form or category-specific input.
It remains true if `T_z` is enlarged, if `M_z` depends arbitrarily on `z`,
or if one adds contractible source-target pairs.  Therefore no adaptive
linear-algebra operation can turn a vector in `ker ev_N` into a nonzero
owner while retaining the commuting square.

Conversely, suppose `b=ev_N(z)` is a nonzero integer.  The rank-one package
(1.3) satisfies all equations and `E_z` is primitive.  Its matrix height is
exactly the height of `ev_N`; primitivity of `z` is not used.  This proves
the iff assertion and also isolates what a more elaborate construction has
to add: actual label/endpoint meaning, not further abstract lattice algebra.

If `ev_N` is only rational with denominator `D_N`, an integral `M_z` and an
integral normalized `epsilon_z` cannot realize it on all of `Lambda_N`.
One must either clear the denominator in the square or declare a rational
row.  In either convention, evaluating the square on `z` still identifies
the owner scalar with the same rational evaluation; clearing denominators
does not create nonvanishing.

## 3. Why a Bezout coordinate of the primitive vector does not help

Because `z` is primitive, one can choose an integral row `q_z` with

\[
 q_z(z)=1.                                          \tag{3.1}
\]

It is tempting to set `M_z(x)=q_z(x)E_z`, obtaining owner scalar one.
But the evaluation square then says

\[
 ev_N=\epsilon_zM_z=q_z                             \tag{3.2}
\]

as functionals on the entire source.  Primitivity supplies (3.1), not
(3.2).  If the square is required only at the single vector `z`, declaring
its value to be one is exactly the prohibited pre-setting of `ev_N(z)=a`;
it is not a same-object commuting identity.

An enlarged target does not change this.  Projecting any candidate endpoint
to the normalized line by

\[
 P(t)=\epsilon_z(t)E_z                              \tag{3.3}
\]

turns it back into the rank-one package
`PM_z(x)=ev_N(x)E_z`.  All transverse coordinates are invisible to the
scalar consumer and cannot repair zero evaluation.

## 4. Exact analytic height barrier

Suppose the Roy halo has coordinates `Y_Nz` satisfying

\[
 |(Y_Nz)_j|\le\eta_{j,N}.                            \tag{4.1}
\]

For `ev_N=h_NY_N`, (2.1) gives the exact dual estimate

\[
 1\le |a_z|
 \le\sum_j|h_{j,N}|\eta_{j,N}.                      \tag{4.2}
\]

With a common radius `eta_N=e^{-V_N}`, this yields

\[
 \|h_N\|_1\ge e^{V_N}.                              \tag{4.3}
\]

At the active optimized scale `u=17/15`, `V_N=N^{17/15+o(1)}`.  Hence an
adaptive row that succeeds after seeing `z_N` pays the whole Roy exponent.
The desired budget was

\[
 \log(1+\|h_N\|_1)=o(N^{17/15}),                    \tag{4.4}
\]

which is incompatible with (4.3).

For the fixed six-term row

```text
h=(1,2,-3,0,-2,2),   ||h||_1=10,
```

and owner scalar `a=3`, the square would give

\[
 3\le10e^{-V_N}.                                    \tag{4.5}
\]

This is already the final scalar contradiction.  Calling the operation
which produces (4.5) a compiler does not turn it into a preliminary
algebraic lemma.

More generally, with a nonzero rational owner `a/D` in lowest terms,

\[
 {1\over D}\le\|h_N\|_1e^{-V_N},
 \qquad \log D+\log\|h_N\|_1\ge V_N.               \tag{4.6}
\]

Thus a denominator trade cannot make both costs subcritical.

## 5. Concrete no-go and the actual kernel family

The minimal finite model is

```text
Lambda=Z^2,
ev(x1,x2)=x1,
z=(0,1),
K_eta={|x1|<=eta, |x2|<=1},  0<eta<1.
```

The vector `z` is primitive and Roy-short, but `ev(z)=0`.  By (2.1), no
adaptive target of any rank can satisfy (1.1) with nonzero `a`.
There may be arbitrarily many primitive short vectors in the same kernel by
adding unused coordinates; abundance does not change the conclusion.

This is not merely an abstract orientation model.  The existing actual-body
audit exhibits the large family

\[
 P(Z,W)=(W-3)Q(Z,W),                                \tag{5.1}
\]

which remains in the genuine Roy short body while its return and every
declared top-conormal read vanish exactly.  Its rank exponent is `9/5`, while
the known uncontrolled short-space codimension exponent is `17/10` in that
parameterization.  Therefore a total compiler accepting an arbitrary actual
homogeneous Roy-short primitive vector is directly blocked by an actual
exact-kernel family.  One must select outside that family, not relabel a
member after selection.

## 6. Actual-label meaning versus tautological packaging

The abstract construction (1.3) makes the endpoint row equal to the
Archimedean evaluation functional.  The present production/conormal/four-face
grammar does not contain a rule saying that an arbitrary `z`-dependent
analytic row is a finite SKI endpoint.  The previously audited
`RoyAdaptedRankOneReturn` extension can make a prescribed row into a cocycle,
but it does not prove that a selected short vector has nonzero value under
that row.  Indeed its literal restriction gives precisely (1.4)--(1.5).

A genuine `AdaptiveRoyOwnerCompiler` would therefore have to prove all of:

1. an independently meaningful actual-labelled endpoint, rather than
   `M_z=ev_N tensor E_z` by definition;
2. the functional square on the whole coefficient source, not only on `z`;
3. a subcritical coefficient/denominator ledger;
4. nonvanishing on the already selected Roy-short vector.

Item 4 is exactly `StableTopConormalShortBodySurvival` (or its DROC analogue).
Items 1--3 do not imply it.  If all four are proved, the scalar inequality
closes the argument immediately; there is no additional compiler stage.

## 7. Correct proof routing

There are only three logically distinct routes.

```text
Route A: construct an actual subcritical ev_N independently,
         then prove a Roy-short primitive z_N with ev_N(z_N)!=0.

Route B: select z_N first and allow an adaptive h_N,
         but prove log ||h_N||=o(V_N) and h_NY_Nz_N!=0.
         This is impossible under exact integrality and Roy smallness by (4.3).

Route C: use an uncontrolled row or denominator of log height >=V_N.
         This is algebraically possible but loses the product-formula budget.
```

Thus Route A is the only viable form of the proposed new ordering.  Its new
theorem is a transverse nonvanishing/escape theorem, not a universal adaptive
owner compiler.

## 8. Reproduction

Run:

```powershell
python computations/check_t4_r2_adaptive_roy_owner_compiler.py
```

The checker verifies the algebraic iff, the primitive-kernel counterexample,
the failure of the primitive Bezout substitution, the exact row-height and
denominator lower bounds, the active exponent ledger, and the report
contract.

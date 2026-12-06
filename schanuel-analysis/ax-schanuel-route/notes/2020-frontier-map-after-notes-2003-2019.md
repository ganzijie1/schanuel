# Note 2020. Frontier map after Notes 2003--2019

## 1. Scope and the residue being studied

This note is a bookkeeping theorem, not a new proof of Schanuel's
conjecture.  It records exactly which mechanisms have been ruled out, which
conditional implications have been proved, and which additional hypotheses
are still missing after Notes 2003--2019.

The residual case is the algebraic-logarithm case.  Let

\[
 a=(a_1,\ldots,a_n),\qquad \beta_i=e^{a_i}\in\overline{\mathbf Q}^{*},
\]

where the \(a_i\) are \(\mathbf Q\)-linearly independent.  A defect-one
counterexample has

\[
 \operatorname {trdeg}_{\mathbf Q}\mathbf Q(a)=n-1.       \tag{1.1}
\]

If \(F\in\overline{\mathbf Q}[X_1,\ldots,X_n]\) is the irreducible
hypersurface equation through the generic point \(a\), then

\[
 B=Z(F),\qquad \dim B=n-1,qquad F(a)=0.                  \tag{1.2}
\]

Write **ALS** for Schanuel restricted to logarithms of algebraic numbers:
every such \(\mathbf Q\)-linearly independent tuple has transcendence degree
\(n\).  ALS is strictly the restricted statement considered here; it is not
the full Schanuel conjecture.

## 2. Unconditional closures: no-go results for mechanisms

The following entries are unconditional conclusions of the cited notes.
They rule out the stated mechanism with its stated inputs.  They do not rule
out every possible refinement of the surrounding subject.

### 2.1 Positive-growth compression does not reach the residue

1. **Fixed finite-type power-map compression (Notes 2003 and 2005).**  If a
   subvariety has toric projection dimension \(t\) and vertical stabilizer
   dimension \(s\), then

   \[
    \deg[m]V=\Theta(m^{t-s}).                             \tag{2.1}
   \]

   For \(t>s\), a fixed finite-type bounded-degree carrier is impossible.
   For \(t=s\), the carrier is a proper torus coset and the argument has
   already entered the algebraic-character exception (ACE).

2. **Fixed Chow recurrences (Note 2004).**  The free-line test produces
   central-binomial growth and a nonrational generating function.  No fixed
   recurrence, even after scalar normalization, controls the moving Chow
   data except in the torus-coset/ACE case.

3. **Marked envelopes and moving jets (Notes 2005--2006).**  The normalized
   formal germ can be constant while the marked point still has orbit closure
   of dimension \(n+1+\rho\).  A dimension-\(n\) marked envelope is therefore
   impossible on every infinite nonperiodic subsequence.  A surviving marked
   envelope forces a period character, hence ACE.

4. **Ideal powers and ECD (Note 2007).**  The exact packet criterion requires
   \(\delta\leq1\) and fibre dimension at most \(n-1\), whereas the
   no-period exponential orbit has closure dimension \(n+1+\rho>n\).
   Consequently ECD implies the already excluded marked-envelope/period-
   character branch.

Thus these four devices close only the ACE branch.  They do not create the
missing relation in the pure-log branch (1.1).

### 2.2 Pure-log operations that do not spread one selected zero

The remaining unconditional no-go ledger is:

| mechanism | exact obstruction |
|---|---|
| one-period theorems and Baker alone (Note 2008) | they see algebraic linear relations, not the nonlinear equation \(F(a)=0\) |
| raw complex-to-\(p\)-adic comparison (Note 2009) | there is no canonical coefficient-ring map carrying the selected nonlinear complex equality to an unexpected \(p\)-adic linear relation |
| unsupported branch translations (Note 2010) | rank \(r<n-1\) leaves at least a two-dimensional space before selecting a conormal; rank \(n-1\) is the first forcing threshold |
| ordinary/confluent Hermite determinants (Note 2011) | translation determinants ignore \(F(a)\); multiplication determinants factor into an \(a\)-monomial and an algebraic generalized Vandermonde |
| monodromy sums and differential saturation (Note 2012) | the full closure of a nonzero \(F\) is the unit ideal, while the ideal of the entire branch orbit is zero |
| currently known logarithm measures (Note 2013) | \(TLM_1\) is Baker; no general \(TLM_r\), \(r\ge2\), is known, and the criteria do not construct their required auxiliary family |
| finite jets, a smooth singularity type, one Gauss value, and weak CIT (Note 2014) | none creates a positive-dimensional deck-equivariant zero family or an integral period lattice |
| vanishing cycles, holonomicity, and \(p\)-curvature (Note 2015) | the selected point is regular, characteristic variety controls singular support rather than zeros, and the principal ideal \((f)\) is not connection-stable |
| Roy--Waldschmidt (Note 2016) | it closes the rational homogeneous quadratic, transcendence-degree-one case, not general inhomogeneous defect one |
| completing the square (Note 2017) | it translates logarithms by algebraic constants and makes the new exponential anchors transcendental; the jet translation is determinant one |
| integer images, tangent cones, and minimal degree (Note 2018) | \(a\in B\) and \(ma\in mB\) do not give \(ma\in B\); the latter is precisely the missing conicality |
| radial homogenization (Note 2019) | the full polynomial-exponential closure has dimension \(2n\), exactly the Ax--Schanuel equality count, not a deficit |

This table is a list of mechanism-specific no-go theorems.  In particular,
it is not evidence that the residue is false, nor a numerical indication
that ALS is nearly proved.

## 3. The two shortest conditional contradiction chains

### 3.1 Deck-branch propagation

The proved implication chain is

\[
 \boxed{\mathrm {DBP}_{n-1}}
 \Longrightarrow
 \boxed{\mathrm {RBP}_{n-1}}
 \Longrightarrow
 \boxed{\mathrm {DLL}}
 \Longrightarrow
 \boxed{\text{inhomogeneous Baker contradiction}}.       \tag{3.1}
\]

Here:

- DBP\(_{n-1}\) supplies a connected positive-dimensional lifted zero family
  whose deck-monodromy image in \(\mathbf Z^n\) has rank \(n-1\);
- analytic continuation proves RBP\(_{n-1}\), namely
  \(F(a+2\pi i\ell)=0\) on a rank-\(n-1\) lattice;
- the lattice gives \(n-1\) rational tangent directions, forcing a rational
  constant conormal and hence the nonzero algebraic affine-linear relation
  required by DLL;
- inhomogeneous Baker excludes that relation for \(\mathbf Q\)-linearly
  independent logarithms of algebraic numbers.

Only the arrows after DBP are proved.  DBP itself has not been constructed
from (1.1).  Rank below \(n-1\) does not suffice, while rank \(n\) would force
\(F=0\).

### 3.2 Cross-realization specialization

The independent arithmetic chain is

\[
 \boxed{\mathrm {CRDS}}
 \Longrightarrow
 \boxed{\text{unexpected good-place }p\text{-adic linear relation}}
 \Longrightarrow
 \boxed{\text{Brumer contradiction}}.                   \tag{3.2}
\]

Brumer's theorem identifies the good-place \(p\)-adic linear kernel with the
scalar extension of the expected torsion-character lattice.  CRDS is exactly
the missing assertion that a complex defect-one nonlinear relation creates a
strictly larger kernel at some good place.  Brumer is unconditional; CRDS is
not known.

The product formula and comparison isomorphisms do not prove the first arrow:
they either see real absolute-value logarithms or live over coefficient rings
that do not canonically transport the selected complex equality.

## 4. What RHQP and HNFP still need

RHQP and HNFP are promotions, not complete spreading theorems.

RHQP would put the numerical equality into a rank-one horizontal quotient,
so a zero of its horizontal scalar section propagates on a connected germ.
HNFP would place the equality in global admissible horizontal tensor or
normal-function data.  Neither assertion alone supplies the lattice in
(3.1).  A complete route must additionally provide all of:

1. an algebraic/global admissible family through \(\beta\), not merely a
   formal horizontal germ;
2. a nonconstant positive-dimensional zero component through \(\beta\), since
   normal-function zero loci may be isolated;
3. a lift of that component whose deck-monodromy image has rank \(n-1\).

Consequently the honest conditional arrows are

\[
 \begin{aligned}
  &\mathrm {HNFP}+\text{positive-dimensional global zero component}
    +\text{rank-}(n-1)\text{ deck spread}\\
  &\hspace{35mm}\Longrightarrow \mathrm {DBP}_{n-1},       \tag{4.1}\\
  &\mathrm {RHQP}+\text{global algebraic realization}
    +\text{nonconstant zero family}
    +\text{rank-}(n-1)\text{ deck spread}\\
  &\hspace{35mm}\Longrightarrow \mathrm {DBP}_{n-1}.       \tag{4.2}
 \end{aligned}
\]

The standard Gauss--Manin, normal-function, D-module, singularity, and
\(p\)-curvature packages do not supply these extra three rows from one
isolated value.

## 5. What the TLM route still needs

A tensor-logarithm measure is a lower bound for nonzero values

\[
 0\ne P(a),\qquad \deg P\le r.                            \tag{5.1}
\]

It cannot contradict the exact equality \(F(a)=0\) by itself.  The
Philippon--Nesterenko style route first needs a scale-indexed **small
auxiliary family** \(P_N\) satisfying:

1. controlled degree and coefficient height \(h(P_N)\le\mathcal H_N\);
2. local zero-dimensionality or isolation, with the required multiplicity
   and independence hypotheses of the chosen criterion;
3. proved nonvanishing \(P_N(a)\ne0\);
4. an analytic upper bound \(0<|P_N(a)|\le e^{-S_N}\);
5. a lower bound, from \(TLM_r\) or a criterion-specific substitute, for
   which the selected gain beats the arithmetic cost:

   \[
    S_N>C_{a,K,r}(\mathcal H_N+1).                        \tag{5.2}
   \]

For the Note 2011 multiplication grid,

\[
 \mathcal H_N=N(Q\log M+MUh(\beta))+\log(N!),             \tag{5.3}
\]

but the certified selected gain is \(S_N=0\).  Hence the raw Hermite family
cannot trigger any such criterion.  Even a conjectural \(TLM_{d-1}\) would
still require a new auxiliary construction producing nonzero small values;
conversely a small family without a strong enough lower-bound/criterion slope
also does not close the argument.

Thus the correct conditional route is the conjunction

\[
 \boxed{\text{small auxiliary family}}
 +\boxed{\text{applicable }TLM_r\text{ or independence criterion}}
 \Longrightarrow
 \boxed{\text{arithmetic contradiction}}.                \tag{5.4}
\]

It is not ``Hermite determinant \(\Rightarrow\) TLM \(\Rightarrow\) proof.''

## 6. Uniform formulations and their true logical strength

The defect-one subset reduction is elementary.  If a \(\mathbf Q\)-linearly
independent algebraic-log tuple of length \(m\) has transcendence degree
\(r<m\), choose \(r\) coordinates forming a transcendence basis among the
coordinate generators and add one remaining coordinate.  The resulting
\((r+1)\)-subtuple is still \(\mathbf Q\)-linearly independent and has
transcendence degree exactly \(r\), hence defect exactly one.

It follows that, with the already known terminal theorem named in each row,
the following **all-arity counterexample-elimination versions are equivalent
to ALS**:

| uniform statement for every hypothetical defect-one tuple | terminal input |
|---|---|
| DLL | inhomogeneous Baker |
| CRDS | Brumer |
| RBP\(_{n-1}\) | RBP \(\Rightarrow\) DLL and Baker |
| DBP\(_{n-1}\) | DBP \(\Rightarrow\) RBP \(\Rightarrow\) DLL and Baker |
| HNFP plus all three global/rank-spread conditions in Section 4 | reduction to DBP |
| RHQP plus all three global/rank-spread conditions in Section 4 | reduction to DBP |
| a sufficient small auxiliary family plus an applicable criterion for every counterexample | the chosen independence criterion |

The reverse implication in this table is vacuous but logically valid: ALS
says that no hypothetical defect-one tuple exists.  Therefore these rows
are reformulations of the missing algebraic-logarithm Schanuel case, not
independent evidence that it is close to completion.

Three cautions are essential:

1. bare RHQP and bare HNFP are not in the equivalence table;
2. a quantitative uniform \(TLM_r\) is stronger data than qualitative
   algebraic independence and is not implied by ALS;
3. all these equivalences concern ALS, not unrestricted Schanuel.

## 7. Acyclic frontier graph and verdict

Removing the vacuous reverse implications used only for the equivalence
ledger, the active research graph is the following directed acyclic graph:

\[
\begin{array}{ccccc}
\mathrm {DBP}_{n-1}&\to&\mathrm {RBP}_{n-1}&\to&\mathrm {DLL}
 \to\text{Baker contradiction},\\
\mathrm {CRDS}&\to&\text{unexpected }p\text{-adic relation}&\to&
 \text{Brumer contradiction},\\
\mathrm {RHQP/HNFP}+\text{global family}+\text{rank-}(n-1)\text{ spread}
 &\to&\mathrm {DBP}_{n-1},\\
\text{small auxiliary family}+\text{adequate lower criterion}
 &\to&\text{arithmetic contradiction}.
\end{array}                                                  \tag{7.1}
\]

The frontier therefore consists of four genuinely missing constructions:
DBP/RBP rank spread, CRDS, global horizontal promotion with rank spread, or
a small isolating auxiliary family with a winning arithmetic slope.  None
is currently unconditional.  Notes 2003--2019 sharply identify the missing
inputs; they do not establish that ALS, \(\pi+e\), or
\(\log 2\,\log 3\) is close to being proved.

Run

    python tools/check-note2020-frontier-map.py

to audit the dimension thresholds, defect-one subset reduction, implication
DAG, and the separation between bare and strengthened promotion hypotheses.

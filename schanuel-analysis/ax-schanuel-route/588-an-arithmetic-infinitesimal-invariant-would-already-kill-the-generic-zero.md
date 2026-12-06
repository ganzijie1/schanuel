# An arithmetic infinitesimal invariant would already kill the generic zero

## Status

`CONDITIONAL EXIT / WEIGHT AND CONSTRUCTIBILITY AUDIT / GAUGE OBSTRUCTION`.
The normal-function value target of Notes 579--583 is stronger than
necessary. On the cofactor curve it would suffice to realize the primitive
wedge residual as a strict arithmetic algebraic image of the infinitesimal
invariant of an admissible normal function. Vanishing at the
number-field-generic point would then force generic vanishing and contradict
the exact simple zero.

There is also a prior weight issue. Pearlstein--Schnell assume that the
coefficient variation is polarizable and pure of weight `-1`. The Leray
coefficient proposed in Note 587 is instead

\[
                    R^1\pi_*\mathbf Q(2),                 \tag{0.1}
\]

which is pure of weight `1-4=-3` for a smooth projective family; the base
mixed-`K_2` realization has both weight `-3` and weight `-2` pieces. Thus
their theorem cannot be cited directly for that target.

Even in weight `-1`, Pearlstein--Schnell do not produce a canonical scalar
component on the base. Their natural object is a constructible zero locus in
the tangent bundle, realized as the zero locus of a section of a coherent
sheaf on that tangent bundle. To obtain a section `q_N` on the base one must
additionally choose an arithmetic tangent-vector section, pull back their
coherent sheaf and section, and explicitly supply any desired coherent
quotient. None of those component choices follows from their theorem.

The mixed `K_2` identity of Note 577 does not yet give this realization. Its
one-form is written in logarithmic branches and after a Cech--de Rham gauge
correction. The branch-dependent coefficient `R` must descend through the
actual infinitesimal-invariant quotient before the generic-point argument
applies.

## 1. What Pearlstein--Schnell actually prove, including the weight

Let `B` be a smooth complex algebraic curve, let `H` be a polarizable
integral variation of pure Hodge structure of weight `-1`, and let

\[
 0\longrightarrow\mathcal H\longrightarrow\mathcal V
  \longrightarrow\mathbb Z(0)\longrightarrow0             \tag{1.1}
\]

be the admissible variation corresponding to a normal function `N`. For a
local Hodge lift `s` of `1`, and a tangent vector `xi in T_bB`, the
infinitesimal invariant vanishes in direction `xi` if

\[
       \nabla_\xi(s-h)(b)=0
       \quad\text{for some local }h\in F^0\mathcal H.      \tag{1.2}
\]

This defines a subset

\[
 I(N)\subset TB.                                           \tag{1.3}
\]

Pearlstein--Schnell prove that `I(N)` is Zariski constructible under precisely
this normal-function hypothesis. On a smooth
projective compactification they construct an algebraic coherent sheaf
`F_PS` on the tangent bundle and an algebraic section `s_PS` whose zero locus
restricts to (1.3). The construction uses the tautological tangent vector and
the filtered regular holonomic `D`-modules underlying the Hodge-module
extensions. Because `F_PS` need not be locally free, its section-zero locus
is constructible and need not be closed.

There is no canonical decomposition of `s_PS` into scalar or line-bundle
components in this theorem. In particular, the phrase "a chosen component of
the infinitesimal invariant" has no algebraic meaning until a morphism of
coherent sheaves has been specified.

The weight is not cosmetic. For a smooth projective morphism, `R^b pi_*Q` is
pure of weight `b`, while a Tate twist by `Q(p)` lowers weight by `2p`.
Consequently

\[
             \operatorname {wt}(R^1\pi_*\mathbf Q(2))=-3. \tag{1.4}
\]

Twisting this coefficient by `Q(-1)` would make its weight `-1`, but it also
twists the quotient and the extension; it does not turn an extension of
`Q(0)` by (1.4) into the normal function considered in the paper. Likewise a
mixed coefficient with graded pieces of weights `-3,-2` is not a pure
weight-`-1` variation. A weight-`-1` subquotient, together with a compatible
pushout of the extension, would be a legitimate Pearlstein--Schnell input;
the existence of such a subquotient is extra geometry, not a formal Tate
renormalization.

## 2. The exact arithmetic descent hypotheses

Complex admissibility alone gives only a complex constructible subset. There
are two distinct arithmetic statements one may add.

### 2.1 Constructibility on the open curve

The following limited mixed-weight generalization can be proved directly; it
is not being attributed to the statement of Pearlstein--Schnell.

### Proposition 2.1

Let `H` be an admissible graded-polarizable VMHS whose weights are negative,
and suppose

\[
 0\longrightarrow H\longrightarrow V\longrightarrow\mathbf Q(0)
 \longrightarrow0                                         \tag{2.1}
\]

is an admissible VMHS extension on `B`. Assume on the open curve that the
filtered algebraic bundles with regular connection, the strict exact sequence

\[
 0\longrightarrow F^0H\longrightarrow F^0V
 \longrightarrow\mathcal O_B\longrightarrow0,            \tag{2.2}
\]

and `F^{-1}H` are all defined over a number field `F`. Define `I(V)` by the
same directional lifting condition (1.2). Then `I(V) subset TB` is
`F`-constructible.

### Proof

On an `F`-affine chart trivialize `F^0H` and `F^{-1}H`, and choose an
algebraic lift of `1` through (2.2). Griffiths transversality puts its
derivative in `Omega_B^1 tensor F^{-1}H`. A change by a local section of
`F^0H` introduces only its value and first derivatives. Evaluation in the
tautological tangent direction therefore gives a finite linear system whose
unknowns are those values and first derivatives and whose coefficients are
regular functions over `F`. Solvability is a finite rank/minor stratification,
and hence is `F`-constructible. `QED`

Thus the Section 3 calculation does not use purity at the final
linear-algebra step. It does require every hypothesis displayed above;
"graded-polarizable negative-weight VMHS" by itself is not a substitute for
the strict algebraic filtered extension. Under those hypotheses, the matrices
have coefficients in `F`, so the rank/minor stratification shows directly that

\[
                         I(V)\subset TB                    \tag{2.3}
\]

is `F`-constructible.

This conclusion needs the complete filtered extension data over `F`, not
only the underlying local system or an unfiltered connection.

### 2.2 The coherent section on a compactification

The compactified argument does not automatically generalize from a pure
weight-`-1` coefficient to an arbitrary mixed negative-weight coefficient.
Pearlstein--Schnell use the polarizable pure Hodge module with strict support,
its unique minimal extension, and the admissible normal-function extension.
For a mixed kernel, intermediate extension is not automatically an exact
replacement for this argument. No general mixed-weight theorem is being
invoked here.

To obtain the same specific coherent-sheaf construction in a mixed case, one
must instead supply the stronger hypothesis that filtered regular holonomic
`D`-modules `M,N`, their good filtrations, and the strict exact sequence

\[
              0\to F_0M\to F_0N\to\mathcal O\to0          \tag{2.4}
\]

all exist and have compatible `F`-models. Under that explicit hypothesis, the
tautological-vector construction, coherent cokernel, and section are formed
over `F`; the commutative-algebra argument of Proposition 5.3 of
Pearlstein--Schnell then makes their zero locus `F`-constructible. This is a
conditional formal reuse of their construction, not a theorem that
admissibility of every negative-weight VMHS automatically supplies (2.4).

An `F`-model of the variation on the open curve does not automatically imply
descent of its filtered minimal extension or of (2.4). Conversely, the paper's
complex Hodge-module construction does not itself prove arithmetic descent.

## 3. A valid chosen quotient component

Choose a nonempty `F`-open subset `B^o subset B` on which the tangent bundle
has an `F`-algebraic nowhere-zero section

\[
                   \delta:B^o\longrightarrow TB^o.        \tag{3.1}
\]

The `F`-generic complex point `b_0` lies in every nonempty `F`-open subset,
so this loses no information at `b_0`. Pull back the Pearlstein--Schnell
object along (3.1):

\[
 \mathcal F_\delta:=\delta^*\mathcal F_{PS},
 \qquad s_\delta:=\delta^*s_{PS}.                           \tag{3.2}
\]

Now explicitly choose an `F`-algebraic coherent quotient

\[
 \phi:\mathcal F_\delta\twoheadrightarrow\mathcal Q,
 \qquad q_N:=\phi(s_\delta).                               \tag{3.3}
\]

Only after (3.1)--(3.3) is `q_N` an algebraic coherent-sheaf section on the
base. It is additional structure, not an output of the infinitesimal-zero
theorem. Its zero locus is nevertheless `F`-constructible by the same
commutative-algebra argument.

After shrinking `B^o`, every coherent sheaf is locally free at its generic
point. Thus the strict coefficient condition can be stated without ambiguity:
on a simply connected analytic neighbourhood of `b_0`, require

\[
                       q_N=R_{ij}\,u,                      \tag{3.4}
\]

where `u` is a local section of the locally free part of `Q` and
`u(b_0) != 0`. Equality (3.4) is an equality of sections, not merely equality
of their zero sets or of one arbitrarily chosen coordinate.

There is also a quotient-free formulation: it is enough to prove, for the
`F`-defined direction `delta`, that

\[
          (b,\delta(b))\in I(N)\quad\Longleftrightarrow\quad R_{ij}(b)=0
                                                                  \tag{3.5}
\]

near `b_0`. Then one applies constructibility directly to
`delta^{-1}I(N)`.

## 4. Generic infinitesimal-zero contradiction

### Theorem 4.1

Assume first that the coefficient passes Gate 0 below. Assume either (3.4),
with all data in (3.1)--(3.3) defined over `F`, or the direct incidence
equivalence (3.5) with `I(N)` `F`-constructible by the original weight-`-1`
theorem or Proposition 2.1. Then the
ternary non-big branch is impossible.

### Proof under (3.4)

Since `R_ij(b_0)=0`, equation (3.4) gives `q_N(b_0)=0`. The zero locus of
`q_N` is `F`-constructible.

Here the generic-point step must be read on the base, not on all of `TB`.
An `F`-constructible subset of the irreducible `F`-curve `B^o` that contains
the `F`-generic complex point contains the scheme-theoretic generic point,
and hence contains a nonempty `F`-Zariski open subset. Every such open subset
also contains `b_0`.

Consequently `q_N` restricts to the zero section on an `F`-open
neighbourhood of the generic point. Shrink analytically around `b_0` so that
`Q` is locally free and `u` remains nonzero. Equation (3.4) then forces
`R_ij` to vanish on that neighbourhood. This contradicts

\[
                         R_{ij}(b_0)=0,
                         \qquad R'_{ij}(b_0)\ne0.           \tag{4.1}
\]

The proof under (3.5) is identical, applied to the `F`-constructible subset
`delta^{-1}I(N)`. `QED`

The analogous assertion would be false if one merely knew that
`(b_0,xi_0)` belonged to an `F`-constructible subset of the two-dimensional
tangent bundle: such a subset may dominate `B` without containing an open
subset of `TB`. Pullback along the `F`-section (3.1) is essential.

## 5. Why the mixed regulator form is not automatically q_N

Under logarithmic integrability, Note 577 obtains in chosen branches

\[
                         D_{ij}+C_{ij}=-R_{ij}\nu.          \tag{5.1}
\]

This is an equality of one-form representatives. To use Theorem 4.1, its
left side must be the pullback in direction `delta` of the actual
Pearlstein--Schnell section, followed by the declared quotient (3.3), or it
must establish the direct incidence (3.5). Three facts prevent that
inference at present.

First, `Xi_ij` is an absolute `K_2` class on the base curve, not an
admissible relative extension (1.1) over that curve. Its global Deligne
class has no nonzero pointwise realization by Note 583.

Second, adding `dF_ij/2` changes a Cech--de Rham representative. The
infinitesimal invariant permits changes coming from local sections of
`F^0 H` and their first jets as encoded by (1.2); a locally exact form is not
automatically in that image. Note 581 shows that the complete branch law
contains variable logarithms and a half-integral central period.

Third, the rational de Rham depth-two product on the affine curve is zero by
Note 575. A Heisenberg top coordinate is therefore a chosen null-homotopy.
Its one-form coefficient is not automatically a canonical quotient of a
filtered algebraic extension.

## 6. The branch test

Write `ell_k=log Y_k`. A branch change

\[
                         \ell_k\longmapsto\ell_k+2\pi i m_k
\]

changes the wedge coefficient by

\[
 \Delta R_{ij}=2\pi i\,(V_i m_j-V_j m_i).                  \tag{6.1}
\]

This formula is exact. It shows that the scalar functions `R_ij` in two
logarithmic frames differ additively. Therefore they are not, by themselves,
the local representatives of a line-bundle section, whose frames would be
related multiplicatively.

For (3.4) to hold, one must exhibit the transition law of `u` and prove that
the additive term (6.1), together with the Cech correction, maps to zero in
the explicitly chosen quotient `Q`. If `u` spans a line subbundle near the
generic point, this killing is necessary. More generally, a larger affine
bundle could absorb the translation, but then its distinguished zero
incidence and the morphism to `Q` must also be defined over `F`.

It is too strong to say that (6.1) alone proves that no coherent quotient can
exist; a quotient may kill it. It does prove that checking (5.1) in one
branch does not construct such a quotient.

## 7. Sharpened target INF-W

The infinitesimal route has one prerequisite and five further exact gates.

0. **Weight/theorem gate:** either produce a polarizable pure weight-`-1`
   quotient variation and the induced extension to which
   Pearlstein--Schnell applies, or prove the required mixed-weight
   constructibility statement. Proposition 2.1 supplies only the open
   linear-system version under its explicit strict algebraic hypotheses; a
   compactified coherent section still requires the separately supplied
   filtered-`D`-module model and strict sequence.
1. **Relative extension:** construct an admissible VMHS or filtered mixed
   Hodge module over `B`, not merely an absolute Deligne class on `B`.
2. **Arithmetic model:** either give all open filtered extension data needed
   for the `F`-linear-system construction, or give the stronger filtered
   `D`-module and strict exact-sequence descent required for `F_PS,s_PS`.
3. **Direction and quotient:** choose an `F`-defined nonzero tangent section
   `delta` and explicitly construct (3.3), or prove the direct incidence
   (3.5).
4. **Gauge descent:** prove that every branch change and the correction
   `dF_ij/2+C_ij` dies in the actual infinitesimal-invariant quotient, with
   the correct integral structure.
5. **Strict coefficient:** prove (3.4) with `u` nonzero in a locally free
   generic quotient; divisibility by `R`, an integral of `R`, or a Rees power
   is not enough.

If these gates are met, Theorem 4.1 closes the branch immediately. If Gate 0
is not met, neither the Pearlstein--Schnell theorem nor its coherent section
is available for the `K_2` coefficient. If Gate 4
fails for every mixed-symbol realization, the value route of Note 579 or a
genuinely different geometric coefficient object is still required.

## 8. Relation to theta and interpolation

The infinitesimal route explains the limited positive result of Note 584.
Theta--Hermite interpolation detects the order-two critical contact because
it acts on a chosen lift. Theorem 4.1 would instead make the critical
coefficient an arithmetic algebraic quotient section; genericity would then
give a contradiction before any multiplicity amplification.

Thus theta and interpolation are secondary amplifiers. They are unnecessary
if INF-W exists and cannot substitute for its arithmetic direction, coherent
quotient, or gauge descent if it does not.

## 9. Verdict

`PROVED CONDITIONALLY`: an explicitly constructed `F`-algebraic quotient
section equal to `R_ij` times a generically nonzero vector rules out the
ternary non-big branch without a normal-function value zero.

`CORRECTED`: Pearlstein--Schnell construct a coherent section on `TB` whose
zero locus is the full directional infinitesimal-zero set. They do not
construct a canonical algebraic component `q_N` on `B`.

`WEIGHT BOUNDARY`: their theorem assumes a polarizable pure weight-`-1`
coefficient. The Leray coefficient `R^1 pi_*Q(2)` has weight `-3`, and the
base mixed-`K_2` coefficient has weights `-3,-2`. Proposition 2.1 proves an
open-chart constructibility extension under explicit strict algebraic
filtered hypotheses, but no automatic compactified mixed-weight theorem is
claimed.

`ARITHMETIC BOUNDARY`: an `F`-filtered connection on the open curve supports
the elementary `F`-constructibility proof; descent of the compactified
coherent section requires the stronger filtered `D`-module and strict
extension data over `F`.

`NOT YET TYPED`: the mixed `K_2` regulator identity is a branch-framed
one-form identity, not yet a pullback or quotient of the canonical coherent
section.

`NEXT TEST`: first pass Gate 0 for the proposed relative coefficient; then
construct the `F`-tangent section and quotient (3.1)--(3.3) and perform the
overlap test (6.1) in that exact quotient.

# Eisenstein--Iwasawa gives a coherent packet complex but not the integral comparison

## Status

`THEOREM / CONSTRUCTION / TYPE GAP`.  At `Q=7`, `p=59`, the selected
two-sheet packet consists of exact-order `14` torsion points, not arbitrary
points of a division torsor.  Hence the torsion specializations in Kings's
Eisenstein--Iwasawa theory and the ordinary Katz measure of Bannai--Kings do
apply.  The Katz side gives a direct `Lambda`-valued `48 x 48` evaluation
complex after choosing the ordinary unit-root/Igusa evaluation functional;
Kings gives the parallel cohomological Iwasawa class and its moment maps.
The sheet, sign, and primitive projections are integral because all relevant
group orders are `59`-adic units.  The matrix's kernel and cokernel are
coherent `Lambda`-modules.

`NORMALIZATION CORRECTION (Note 523)`.  The matrix in Section 3 is a valid
conditional Katz target, but the cited bounded two-variable measure directly
interpolates the regularized moments `(1-[a,b])E`, not an undeclared
unregularized measure `mu_t` for each column.  Moreover the syntomic
holomorphic term contains `1-phi^*`, whose fixed-`lambda` evaluation is not
closed.  Thus Sections 3--4 must be read after adjoining the regularization
and Frobenius cones described in Note 523; their coherence assertions remain
valid for that enlarged finite complex.

What is not supplied by those theorems is an integral realization morphism
from Kings's etale class to the scalar syntomic/Katz matrix, nor an integral
comparison from that matrix to the derivative-polynomial/Hasse--Bockstein
lattice used in Rounds 27--29.  In particular, they do not identify the
latter's multiplier `H^3=(-4)^3`, its divided rows, or its exceptional Smith
block with the moments of one declared Katz measure.  Thus Note 520's
obstruction is not removed, but the correct analytic replacement object can
now be stated without a type error.

## 1. The packet points are legitimate torsion specializations

Let `T` be one of the three nonzero rational two-torsion points and let

\[
 [7]P=T.                                                        \tag{1.1}
\]

Writing `P=T+R` identifies this fibre with the `E[7]`-torsor based at `T`.
The point `R=0` is `P=T`; every other point has exact order `14`, since its
two- and seven-primary components are both nonzero.  The factorization

\[
 \phi _7(X)-T\psi _7(X)^2=c(X-T)F_{7,T}(X)^2,
 \qquad \deg F_{7,T}=24                                      \tag{1.2}
\]

therefore parametrizes, modulo `P -> -P`, the exact-order `14` points in
that sheet.  Two sheets give `48` sign-orbits.  This corrects the possible
misdiagnosis that (1.1) is a nontorsion division torsor: Kings's Definition
5.4.1 may be used with `N=14`.

For a `14`-torsion section `t`, Kings constructs

\[
 {}_\alpha\mathrm{EI}(t)_{14}
 \in H^1\bigl(S,\Lambda(\mathscr H)(1)\bigr)                  \tag{1.3}
\]

in the elliptic case.  His moment morphism gives integral divided-power
coefficients, and Theorem 6.3.3 identifies its rational moments with the
weight-`k` etale Eisenstein classes, including the declared `14^k`
normalization.  The dependence on `N` in Remark 5.4.2 matters: one must use
the same `N=14` convention for every column, rather than treating the class
as depending only on the geometric point.

## 2. Every finite packet projection is integral at `p=59`

There are three distinct projections in the computation.

First, even weights pass from oriented points to sign-orbits.  If `iota`
denotes `P -> -P`, then

\[
 e_+=(1+\iota)/2\in\mathbf Z_{59}[\langle\iota\rangle]        \tag{2.1}
\]

is an integral idempotent.

Second, in the finite etale fibre `[7]^{-1}(T)`, the rational point `P=T`
is an open-and-closed component.  If `e_T` is its component idempotent, the
exact-order projector is

\[
 e_{\rm prim}=1-e_T.                                           \tag{2.2}
\]

For prime `7` this is exactly the operation represented by deleting the
factor `X-T` in (1.2).  It needs no division by `7`.

Third, because the full rational two-torsion is split on the chosen
Legendre curve, the four fibres of `[7]P\in E[2]` are open-and-closed.
For sheets `1,2`, let `e_{12}=e_{T_1}+e_{T_2}`.  It is an integral
idempotent in the finite etale coordinate algebra.  Equivalently one may
Fourier-decompose the `E[2]`-action; all denominators divide `4`.  Character
idempotents for `(Z/7Z)^x` have denominator `6`, and averaging over the
nonzero `7`-torsion/sign packet has denominators dividing `48`.  Since

\[
 2,4,6,7,14,48\in\mathbf Z_{59}^{\times},                     \tag{2.3}
\]

all these projectors remain integral after extension to the Iwasawa
algebra.  If individual character values are desired, one makes the finite
unramified coefficient extension `O/Z_59` containing them.  Projection
integrality is therefore not the missing step at `(Q,p)=(7,59)`.

## 3. A direct analytic `48 x 48` matrix

Let `O` contain the coordinates of the selected torsion sections and the
values of any finite characters used above.  Put

\[
 \Gamma=1+59\mathbf Z_{59},\qquad
 \Lambda=O[[\Gamma]].                                          \tag{3.1}
\]

Let `V_{7}^{12}` be the `48` exact-order-`14` sign-orbits in sheets `1,2`.
On the ordinary locus, Bannai--Kings Theorem 5.11 expresses the syntomic
Eisenstein class at a torsion section through p-adic
Eisenstein--Kronecker functions obtained from Katz's two-variable measure.
For each `t in V_7^{12}`, a choice of Katz regularizer gives the indicated
one-variable pushforward; denote the regularized measure by `mu_t^(a,b)`.
The pushforward, regularizer, Frobenius cone, Euler factor, and unit-root
coordinate are part of the normalization and must be fixed once for all
columns.  This is a construction on the regularized Katz/syntomic side.  It
is not obtained by
applying a syntomic functor to the etale class (1.3): the cited papers do not
supply such an integral realization morphism.

For `K_0=4` (and similarly for `K_0=32`), let `[x^58]` denote the group-like
element of `Lambda` attached to `x^58 in Gamma`.  Define

\[
 \mathcal A_{i,t}
   =\int_{\mathbf Z_{59}^{\times}}
      x^{K_0+6i}[x^{58}]\,d\mu_t^{(a,b)}(x),
 \quad 0\le i<48,\quad t\in V_7^{12}.                           \tag{3.2}
\]

This notation means the universal Amice transform: at the arithmetic
character `ev_s([u])=u^s`,

\[
 ev_s(\mathcal A_{i,t})
   =\int x^{K_0+6i+58s}\,d\mu_t^{(a,b)}(x).                     \tag{3.3}
\]

Boundedness of the Katz measure makes every entry an element of `Lambda`;
Kummer congruences and same-disc continuity are automatic.  Thus

\[
 C_{\rm EI}:\quad \Lambda^{48}
   \xrightarrow{\ \mathcal A=(\mathcal A_{i,t})\ }
   \Lambda^{48}                                                 \tag{3.4}
\]

is the direct Katz--Iwasawa coefficient evaluation complex requested by
Note 520.  Applying `e_+e_prim e_12` before evaluation gives the same
selected matrix and makes the finite packet projection functorial.  Calling
(3.4) the scalar evaluation of Kings's class requires the additional
realization comparison isolated below.

There is also an intrinsic Bockstein presentation.  Since
`gcd(6,58)=2`, put `t_59=29`, `e_59=3`, and

\[
 q_{59,3}(x)=\frac{x^{174}-1}{59}\in
 \operatorname{Int}(\mathbf Z_{59}^{\times},\mathbf Z_{59}).   \tag{3.5}
\]

Replacing rows by

\[
 \mathcal B_{(c,h),t}
 =\int x^{k_c}[x^{58}]q_{59,3}(x)^h\,d\mu_t^{(a,b)}(x)         \tag{3.6}
\]

gives the integral Katz--Mahler higher-Bockstein coordinates of Note 487.
Equation (3.6), rather than division of raw recurrence rows after
specialization, is the canonical analytic construction.

## 4. Coherence is formal; the primitive line is not

The ring `Lambda` is Noetherian.  Therefore the cokernel of (3.4) is finite
presented, and its kernel, being a submodule of a finite free module, is
finite.  Both define coherent `Lambda`-modules.  Their Fitting ideals are
generated by the minors of `mathcal A` and commute with arbitrary base
change.

This does not prove that either module is a line.  Near a point `w_0`, the
rank-one normal form of Note 519 follows only after checking

\[
 \text{a `47 x 47` minor is a unit},\qquad
 \det\mathcal A=59D(w),\qquad D'(w_0)\in O^\times.              \tag{4.1}
\]

Under (4.1), row and column elimination gives

\[
 \operatorname{coker}(\mathcal A)
   \simeq \Lambda/(59D),                                      \tag{4.2}
\]

locally, and the primitive residual direction is coherent.  None of the
three conditions in (4.1) follows from the existence or interpolation
theorem for the Eisenstein--Iwasawa class.

## 5. The exact remaining type gap

Kings's object (1.3) is an etale cohomology class with Iwasawa-sheaf
coefficients, not a scalar evaluation matrix.  Bannai--Kings supplies a
scalar formula for the syntomic Eisenstein class only after unit-root
splitting and a chosen Katz-measure coordinate.  The fact that both are
realizations of Eisenstein classes gives the expected rational relation,
but the cited theorems do not furnish an integral coefficient morphism
between these two displayed objects.  The Katz theorem is enough to define
(3.2); it does not identify that lattice either with Kings's integral
Iwasawa lattice or with the lattice used by the existing checker.

The missing comparison must simultaneously prove:

1. Kings's `N=14` etale Iwasawa class and the Bannai--Kings syntomic/Katz
   family are related by a declared integral comparison, not only by
   rational agreement of their motivic moments;
2. the chosen unit-root coefficient equals the exact
   algebraically normalized value `P_k(X(t))`, including `14^k`, factorial,
   p-depletion, sign, and p-adic-period factors;
3. the weight shift by `174` corresponds, in that normalization, to the
   fixed-fibre Hasse multiplier `H^3=(-4)^3`, so that (3.6) maps to the
   divided rows of Rounds 27--29;
4. the map on integral lattices is either unimodular or an explicit
   noninvertible elementary modification whose torsion cone is retained;
5. the exceptional raw Smith profile `(0^47,1)` maps to the same Fitting
   divisor as (3.4), rather than being created or cancelled by that cone.

Point 4 cannot be replaced by an invertible analytic gauge: Note 520 proves
that every such gauge would preserve the failed congruence
`B(s+59)=B(s) mod 59`.  Thus the gap is no longer "does an analytic
Iwasawa matrix exist?"; (3.2) answers that affirmatively.  It is the
integral comparison type between the cohomological/unit-root Katz lattice
and the derivative-polynomial/Hasse lattice.

## 6. Concrete next computation

The shortest decisive computation is now finite and local.

1. Fix the ordinary Igusa trivialization at `lambda=-1/2` and record its
   unit-root period through precision at least `59^3`.
2. For the `48` roots of `F_{7,T_1}F_{7,T_2}`, compute the normalized Katz
   moments in (3.2) at `s=0,1` and the divided moments (3.6), using one
   declared `N=14` and Euler-factor convention.
3. Compute the Smith form of `mathcal A(0)`, a complementary `47 x 47`
   minor, `det(mathcal A)/59`, and its first genuine Amice/Mahler
   coefficient.  This replaces the invalid finite-field derivatives
   `11,39` and the raw digits `15,14`.
4. Compute the comparison matrix to the saturated recurrence basis.  If its
   determinant is not a unit, compute the kernel and cokernel and include
   their Fitting factors before comparing the residual line.

A unit comparison would complete Target 6.1 of Note 520.  A nonunit
comparison with explicitly controlled cone would complete Target 6.2.
Until one of these calculations is done, (3.4) is a rigorous coherent
analytic packet complex, but it is not yet a proof that the previously
observed `p^2` block lies on an analytic Hensel branch.

## 7. Source audit

- Guido Kings, *On p-adic interpolation of motivic Eisenstein classes*,
  Definition 5.4.1, Remark 5.4.2, Definition 5.4.3, Proposition 6.3.2, and
  Theorem 6.3.3: construction of the torsion Eisenstein--Iwasawa class,
  integral moment maps, and rational interpolation with the `N^k` factor.
- Kenichi Bannai and Guido Kings, *p-adic elliptic polylogarithm, p-adic
  Eisenstein series and Katz measure*, especially Theorem 5.11: on the
  ordinary locus, the syntomic Eisenstein class is represented by
  p-adic Eisenstein--Kronecker functions coming from Katz's two-variable
  measure; the Gauss--Manin equation becomes character twist in measure
  coordinates.
- Nicholas M. Katz, *The Eisenstein Measure and p-adic Interpolation*:
  construction of bounded Eisenstein measures and their moment
  interpolation.  This supplies the analytic entries, not the packet rank
  or the comparison with the recurrence lattice.

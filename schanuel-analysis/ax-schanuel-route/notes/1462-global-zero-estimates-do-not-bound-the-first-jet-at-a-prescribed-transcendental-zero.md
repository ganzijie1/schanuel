# Global zero estimates do not bound the first jet at a prescribed transcendental zero

## 1. Exact question after Note 1460

Let `K` be a number field and

\[
 F(X,Y)=\sum_{j=0}^{d_Y}P_j(X)Y^j\in K[X,Y],\qquad
 f_F(t)=F(t,e^t)=\sum_jP_j(t)e^{jt}.                    \tag{1.1}
\]

The standard exponential germ at `t=0` is arithmetic, but a nontrivial
contact with the algebraic variety `F=0` occurs at a transcendental zero
`a` of `f_F`.  Put

\[
 p=(a,e^a),\qquad \delta=\partial_X+Y\partial_Y,
\qquad
 m_a(F)=\min\{m:(\delta^mF)(p)\ne0\}.                 \tag{1.2}
\]

Then

\[
 f_F(t)=\frac{(\delta^{m_a(F)}F)(p)}{m_a(F)!}(t-a)^{m_a(F)}
       +O((t-a)^{m_a(F)+1}).                          \tag{1.3}
\]

The desired object is not merely the finite integer `m_a(F)`.  It is the
size, at the selected embedding and in a finite-place lattice, of the first
nonzero coefficient

\[
                 c_a(F)=\frac{(\delta^{m_a(F)}F)(p)}{m_a(F)!}.     \tag{1.4}
\]

This note audits zero estimates, interpolation determinants,
Nevanlinna--Jensen theory, Nesterenko's method, Binyamini--Salant, and the
recent work of Fischler--Rivoal.  The three outputs that must not be
confused are:

1. an upper bound for the number or multiplicity of zeros;
2. a lower bound for `|f_F|` away from small exceptional disks; and
3. a lower bound for `|c_a(F)|` at one prescribed zero.

The literature supplies strong versions of the first two.  No located
theorem supplies the third with the arithmetic and multivariable
functoriality required by Notes 1455, 1458 and 1460.

## 2. Classical exponential-polynomial zero counts

The function (1.1) is an exponential polynomial of order one and an
`E`-function.  Classical theorems of Polya, Dickson, Tijdeman and their
refinements control its zero distribution.  A representative disk estimate
for

\[
 E(z)=\sum_{j=1}^{L}\sum_{k=0}^{K-1}a_{k,j}z^ke^{\omega_jz}        \tag{2.1}
\]

has the shape

\[
 \#\{z\in\overline D(z_0,R):E(z)=0\}
       \ll KL+R\max_j|\omega_j|,                       \tag{2.2}
\]

with multiplicity.  For (1.1), this is a degree/radius zero count.  Modern
Nevanlinna theory gives the asymptotic density and the critical directions
of the zeros, while Cartan-type minimum-modulus lemmas give lower bounds
outside disks surrounding those zeros.

None of (2.2) controls (1.4).  A zero count is unchanged if two simple
zeros approach one another, while the derivatives at the two zeros tend to
zero.  A derivative lower bound requires quantitative zero separation or an
arithmetic norm at the zero, not just a multiplicity bound.

Primary references:

- R. Tijdeman, *On the number of zeros of general exponential
  polynomials*, Indag. Math. 33 (1971), 1--7, and the explicit forms used in
  transcendence theory.
- J. Heittokangas and Z.-T. Wen,
  [*Generalization of Polya's zero distribution theory for exponential
  polynomials*](https://arxiv.org/abs/1905.08919).
- J. Heittokangas et al.,
  [*Value distribution of exponential polynomials and their role in complex
  differential equations*](https://doi.org/10.1112/blms.12719).

## 3. Jensen and Nevanlinna lose the arithmetic anchor at the zero

Jensen's formula at an algebraic center `z_0` begins with the arithmetic
quantity `f_F(z_0)`, provided `z_0` and `e^(z_0)` are algebraic or the
Taylor coefficients are taken at the standard origin.  At the required
center `a`, however, `f_F(a)=0`.  Factoring the zero gives

\[
                    f_F(t)=(t-a)^m g(t),\qquad g(a)=c_a(F).        \tag{3.1}
\]

Applying Jensen to `g` simply inserts the unknown `g(a)` on the left.  Its
Taylor coefficients belong to `K(a,e^a)`, not a number field.  Thus the
factorization has removed the zero analytically but has not created a
product-formula lower bound.

Minimum-modulus theorems have exactly the same boundary.  They delete
small disks around the zeros.  The prescribed point `a` lies in one of
those disks for every choice of the total exceptional radius.  Shrinking
the total radius does not give a fixed lower bound for `c_a(F)`: the
particular component containing `a` may shrink at an uncontrolled rate,
and converting a nearby lower bound into the leading Taylor coefficient
requires the zero-separation estimate that is missing.

Consequently Nevanlinna characteristic, Jensen counting, and Cartan
minimum modulus prove statements of types 1 and 2 above, not type 3.

## 4. Nesterenko and polynomial-vector-field multiplicity estimates

The restriction (1.1) is the trajectory of the algebraic vector field

\[
                     \delta=\partial_X+Y\partial_Y.               \tag{4.1}
\]

Nesterenko's `D`-property and the geometric refinements of Binyamini imply,
under the relevant non-invariance hypothesis, an essentially optimal upper
bound

\[
                         m_a(F)\leq C(\deg F)^2                  \tag{4.2}
\]

in this two-dimensional ambient example.  More general versions use the
ambient dimension or Newton polytope.  Importantly, the constant in the
local theorem depends on the trajectory germ at its center.

Equation (4.2) says that some member of

\[
 F(p),\delta F(p),\ldots,\delta^M F(p)                         \tag{4.3}
\]

is nonzero.  It gives no lower bound for the first nonzero member.  The
proof is intersection-theoretic and remains valid over `C`; it therefore
cannot by itself produce a finite-place lattice or a product-formula
estimate.

Primary references:

- Y. Nesterenko, *Introduction to Algebraic Independence Theory*, Chapter
  3, Theorem 2.3.
- G. Binyamini,
  [*Multiplicity estimates, analytic cycles and Newton polytopes*](https://arxiv.org/abs/1407.1183).

## 5. Exact output of Binyamini--Salant 2026

Binyamini--Salant replace the local order by an arithmetic global order for
a fixed compact trajectory `gamma` of a polynomial vector field.  Write

\[
                 \operatorname t(F)=\deg F+h(F).                  \tag{5.1}
\]

Under their arithmetic `D`-property, their Theorem 6.2.1 and Corollaries
6.3.2--6.3.4 imply, in an affine ambient space of dimension `N`, estimates
of the form

\[
 \#\operatorname {Zeros}(F\circ\gamma;\overline D_{1/e})
          \leq C\operatorname t(F)^N,                            \tag{5.2}
\]

and, for every `0<h<1/e`, disks `D_i` with total diameter less than `h`
and number at most `C t(F)^N`, such that

\[
 \log|F(\gamma(z))|
 \geq \log|F|-C\log(1/h)\operatorname t(F)^N                    \tag{5.3}
\]

outside their union.  Their ideal-valued Theorem 6.2.1 retains more
algebraic data than a single scalar equation:

\[
 \operatorname {ord}_{\Gamma}I
 \leq C\operatorname t(I)^{N/\operatorname {codim}I}.             \tag{5.4}
\]

These are genuine and highly relevant advances, but they stop exactly one
step before (1.4):

- the zero `a` is necessarily in the exceptional union in (5.3);
- (5.2) bounds its multiplicity but not its leading coefficient;
- the constants depend on the fixed compact trajectory;
- recentering a distant zero replaces the fixed arithmetic trajectory by
  `z mapsto (a+z,e^a e^z)`, so the center data are in `K(a,e^a)`, as in
  Note 1460; and
- their ideal norm is a maximum somewhere on the compact trajectory, not a
  norm of the conormal jet at the prescribed zero.

The separate counting theorem of Binyamini--Hirata-Kohno--Kawashima--Salant
covers algebraic relations by polynomially many `e^(-T)` balls under related
hypotheses.  It too localizes the exceptional intersections; it does not
give a derivative lower bound inside a selected ball.

Primary references:

- G. Binyamini and Y. Salant,
  [*Sharp zero estimates for trajectories of polynomial vector fields*](https://arxiv.org/abs/2609.24148),
  Theorem 6.2.1 and Corollaries 6.3.2--6.3.4.
- G. Binyamini, N. Hirata-Kohno, M. Kawashima and Y. Salant,
  [*Counting theorems for algebraic relations*](https://arxiv.org/abs/2604.15189).

## 6. Interpolation determinants are arithmetic only before translation

Laurent's interpolation determinant method forms determinants of values or
derivatives of entire functions at interpolation nodes.  Its two halves
are:

1. an analytic upper bound from generalized Schwarz lemmas; and
2. an arithmetic lower bound from Liouville applied to a nonzero algebraic
   determinant.

At `t=0`, derivatives of (1.1) lie in `K` after the familiar factorial and
denominator clearing.  At an algebraic interpolation node, the classical
Hermite--Lindemann setup arranges that all relevant values lie in a fixed
number field under the contradiction hypothesis.  At the required node
`a`, however, the determinant entries contain

\[
                  a,\quad e^a,\quad (\delta^jF)(a,e^a).            \tag{6.1}
\]

They lie in `K(a,e^a)`, which is not a number field.  The determinant still
has an analytic upper bound but no Liouville lower bound.  Translating the
node to zero changes `F(X,Y)` into `F(a+X,e^aY)` and gives precisely the
coefficient-field failure of Note 1460.

Interpolation determinants can prove nonvanishing or transcendence when
the nodes and values have an independently supplied arithmetic model.  They
do not manufacture that model from the equation `F(a,e^a)=0`.  Nor does a
one-function determinant retain the full coefficient ideal or conormal
wedge of a multivariable `V`.

References:

- M. Laurent, [*Interpolation determinants of exponential
  polynomials*](https://doi.org/10.5486/PMD.2000.2310).
- M. Waldschmidt, *Linear Independence of Logarithms of Algebraic Numbers*,
  Chapters 4 and 9, for the interpolation-determinant/Liouville interface.
- S. Fischler and T. Rivoal,
  [*A new transcendence measure for values of the exponential function at
  algebraic arguments*](https://arxiv.org/abs/2502.17992), which explicitly
  remains in the algebraic-argument setting.

## 7. A positive substitute: one derivative in a finite window is large

There is an elementary global-ODE statement that is weaker than (1.4) but
should not be lost.  Put

\[
 r=\sum_{j:P_j\ne0}(\deg P_j+1)\leq(d_X+1)(d_Y+1).       \tag{7.1}
\]

The function `f_F` lies in the `r`-dimensional solution space spanned by
`t^k e^(jt)`.  Translation by `a` acts blockwise on its coefficient vector:

\[
 c'_{j,\ell}(a)=e^{ja}
   \sum_{k\geq\ell}{k\choose\ell}c_{j,k}a^{k-\ell}.      \tag{7.2}
\]

The inverse triangular translation has analytic norm at most
`exp(O(d_Y|Re(a)|+d_X log(2+|a|)))`.  The first `r` derivatives at `a` are
obtained from `c'(a)` by an invertible confluent Vandermonde matrix on the
integer frequencies `j`.  If `v_q=f_F^(q)(a)/q!`, this gives the exact,
scale-invariant condition-number inequality

\[
 \|v\|_\infty\geq
 {\|c\|_\infty\over\|C^{-1}\|_\infty\|T_a^{-1}\|_\infty}.
                                                               \tag{7.3}
\]

Here `C` is the normalized confluent matrix and `T_a` is coefficient
translation.  No algebraicity of `a`, no Liouville inequality at `a`, and no
coefficient height are used in (7.3).  After projective normalization
`||c||_infty=1`, Note 1465 and the elementary inverse-translation bound give,
on the balanced scale,

\[
 \log\|v\|_\infty\geq
 -2D^2\log D-O(D^2+D|\Re a|+D\log(2+|a|)).             \tag{7.3a}
\]

Arithmetic height re-enters only when one tries to construct a globally
defined auxiliary section whose derivative window has a projectively
meaningful upper bound.  If `a` has multiplicity `m`, all terms with `q<m`
vanish, so the maximum in (7.3) may be restricted to

\[
                         m\leq q<r.                     \tag{7.4}
\]

This gives a lower bound for **some** surviving derivative in a finite
window.  It does not bound the first one `q=m`: the initial-data subspace of
an order-`r` ODE still has `r-m` free coordinates, and the `m`-th coordinate
can be arbitrarily ill-conditioned relative to later ones.  An arithmetic
coefficient vector and analytic transport control the norm of the whole
state vector, not its first nonzero coordinate at the transcendental center.

The distinction matters for the present project.  If an auxiliary
construction makes every derivative through order `r-1` small, (7.3) is a
possible contradiction.  This is not yet a direct input to Massold's
theorem: the window in (7.3) consists of derivatives along the exponential
curve, whereas Massold differentiates scalar sections in tangent directions
of the arithmetic variety.  A comparison theorem between those two packets
is still required.  If the construction supplies only an exact conormal
order and a small first symbol, (7.3) is insufficient.  It also applies to
one scalar contraction and is not automatically invariant under changing
generators of `I(V)`.

Finally, for the balanced bidegree scale `d_X,d_Y asy D`, one has
`r asy D^2`.  Estimating (7.3) by the full confluent determinant and its
adjugate gives the crude charge `O(D^4 log D)`, but this is a severe
overcount for the operator problem actually needed here.  Note 1465
constructs the Hermite cardinal inverse explicitly and proves

\[
             \log\|C^{-1}\|_\infty=\Theta(D^2\log D). \tag{7.5}
\]

Thus finite-window recovery is genuinely lower order than the
`(1/24)D^4 log D` gate.  Note 1464's quartic cost remains correct only for
the determinant line/top exterior power, not for recovering one coefficient
from the maximum of the derivative window.  The unresolved issue has moved:
one must construct a generator-invariant scalar contraction for which the
**entire** window `m<=q<r` is uniformly small at the prescribed point, while
also charging coefficient height and analytic translation.  A conormal
symbol or a small first nonzero derivative alone still does not provide that
window.

## 8. Recent E-function zero results are structural, not metric

Fischler--Rivoal study zeros, factorization and common factors of
`E`-functions and exponential polynomials over `Qbar`.  Their unconditional
theorems concern entire quotients and special equal-multiplicity
factorizations.  Their strongest common-zero/minimal-polynomial analogues
for general exponential polynomials are conditional on Schanuel's
conjecture.  They do not give a height lower bound for the derivative at a
specified transcendental zero.

This paper is especially diagnostic for the present route.  Even the
qualitative principle that common transcendental zeros come from a common
`E`-function factor is conjectural in general.  A uniform metric version
for the leading coefficient at one such zero is strictly stronger than
the unconditional factorization statements currently available.

Reference: S. Fischler and T. Rivoal,
[*Zeros of E-functions and of exponential polynomials defined over
`Qbar`*](https://arxiv.org/abs/2503.20345), especially Conjectures 1.1 and
1.4 and Theorem 1.9.

## 9. Why a scalar `F` does not retain the minimal locus

For a higher-dimensional minimal locus `V`, choosing one equation
`F in I(V)` loses three pieces of information:

1. the coefficient ideal of the conormal class;
2. invariance under changing generators of `I(V)`; and
3. the Ferrers/multigraded order of the first surviving principal-parts
   wedge.

The ideal version (5.4) retains the algebraic zero scheme but still takes a
maximum away from the prescribed point.  The correct local object is the
first nonzero graded map

\[
 I(V)\longrightarrow
 \mathfrak m_a^m/\mathfrak m_a^{m+1},qquad
 F\longmapsto \frac{(\delta^mF)(p)}{m!},                \tag{9.1}
\]

or its multivariable horizontal-jet analogue, together with its coefficient
ideal/Fitting wedge and adelic norms.  This is the remote-zero version of
the conormal packet of Note 1454.  A theorem only for one selected `F` can
vanish under a change of generator even when the invariant packet survives.

## 10. The minimum new theorem

A result directly usable in the existing chain can be stated as follows.

> **Prescribed transcendental zero jet inequality.**  Let `V/K` be an
> integral subvariety of `G_a^n x G_m^n`, let
> `p=(a,e^a)` be a `K`-generic smooth point of `V`, and equip the conormal
> and principal-parts bundles with the integral boundary lattice of Notes
> 1453--1454.  For a bounded-degree/height packet `mathcal F` of equations,
> let `m` be the first horizontal Ferrers order at which its invariant
> coefficient ideal is nonzero.  Then there is a bounded-height
> `K`-linear contraction of that ideal whose value `c_p(mathcal F)` satisfies
> \[
>  0<|c_p(\mathcal F)|_\sigma,qquad
>  -\log|c_p(\mathcal F)|_\sigma
>       \leq\Lambda(D,H,m,V),                            \tag{10.1}
> \]
> with all finite-place denominators included in the same `Lambda`, and the
> statement is invariant under changing generators and Ferrers charts.

It must additionally have one of the following two properties:

- `Lambda` is uniform in the remote transcendental center `a` on the
  relevant minimal locus; or
- its dependence on the analytic size of `a` is charged by an already
  available global height of `V`, not by a nonexistent height of `p`.

The theorem must be ideal/conormal-valued before contraction to preserve the
multivariable data.  Merely bounding `m`, counting nearby zeros, or bounding
`f_F` outside a disk does not imply (10.1).

## 11. Exact loss threshold for Massold and for the `1/24` gate

Use the notation of Note 1454.  Before the new remote-zero comparison, the
scalar packet has useful smallness

\[
 V_k=W_k-B_{T_k,c}-A_{T_k},qquad
 H'_k=H_k+B_{T_k,c}+A_{T_k}.                            \tag{11.1}
\]

If (9.1) costs `Lambda_k` in smallness and adds `Delta H_k` to the global
height, the exact Massold threshold is

\[
 \boxed{
 \limsup_k
 \frac{S_k^s\,(V_k-\Lambda_k)}
 {D_k^s\,(D_k+H'_k+\Delta H_k)}=+\infty.}              \tag{11.2}
\]

This threshold includes Massold's mandatory \(S_k\leq D_k\); for the
regular Theorem 1.7 one has \(S_k\leq D_k/3\) and \(D_k/S_k\to\infty\).
Consequently (11.2) is bounded above by
\[
 {V_k-\Lambda_k\over D_k+H'_k+\Delta H_k},             \tag{11.2a}
\]
so an unbounded strict smallness-over-degree-and-height surplus is already
necessary before tangent multiplicity is credited.

Thus `Lambda_k=o(V_k)` and `Delta H_k=o(D_k+H'_k)` are convenient
sufficient conditions, but the sharp requirement is (11.2).  A continuity
or specialization estimate of the form found in Note 1458,
`Lambda_k asy D_kV_k`, is unusable.

For the factorial--Schur branch, let `Lambda_D+Delta H_D` denote all new
remote-zero and comparison costs.  Note 1452 requires

\[
 \boxed{
 L_D-H_D-\Lambda_D-\Delta H_D
 \geq\frac1{24}D^4\log D-O(D^4).}                      \tag{11.3}
\]

In particular, if the new theorem is only a bridge and creates no new
finite-place gain, its total loss must be `o(D^4 log D)` and must leave the
full positive `1/24` coefficient untouched; a loss
`cD^4 log D` with `c>=1/24` closes that route.

## 12. Verdict

The available hierarchy is now exact:

| Result | Available? | Quantitative output |
|---|---:|---|
| multiplicity of one zero | yes | `m_a(F)<=poly(deg F)` |
| number of zeros in a fixed disk | yes | `#Z<=poly(deg F+h(F))` |
| minimum modulus away from exceptional disks | yes | (5.3) |
| first nonzero derivative at a prescribed transcendental zero | no | would be (10.1) |
| generator-invariant adelic conormal jet preserving `V` | no | (10.1) plus its ideal/Fitting form |

The global zero-estimate route is therefore not empty: Binyamini--Salant
provides the correct arithmetic degree/height scale and even an
ideal-valued global theorem.  Its exceptional disks, however, are not a
minor technicality; the desired point is forced to lie in them.  Crossing
from their complement to the center requires precisely a quantitative
zero-separation/leading-jet theorem at a transcendental point.  No audited
Nevanlinna, interpolation-determinant, Nesterenko, or `E`-function theorem
currently supplies it.

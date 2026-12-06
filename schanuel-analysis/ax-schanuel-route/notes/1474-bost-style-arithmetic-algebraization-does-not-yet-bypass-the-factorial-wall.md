# Bost-style arithmetic algebraization does not yet bypass the factorial wall

## 1. Question and verdict

Let

\[
 G=\mathbf G_a^n\times\mathbf G_m^n,
 \qquad
 \delta_i=\partial_{x_i}+y_i\partial_{y_i},
 \qquad
 \mathcal D=\langle\delta_1,\ldots,\delta_n\rangle .       \tag{1.1}
\]

Note 1470 constructs, along a smooth Schanuel-defect locus
`V` of dimension `n-1` transverse to `D`, the formal invariant
hypersurface

\[
 \widehat W:\quad
 H(c_1,\ldots,c_n)=0,
 \qquad c_i=y_i e^{-x_i}.                                  \tag{1.2}
\]

Could an arithmetic algebraization theorem of Bost,
Bost--Chambert-Loir, Gasbarri, or Herblot turn the finite restricted-power
lifts into an algebraic hypersurface, which the exponential distribution
cannot possess?

The strict answer is:

* **the proposed last implication would be valid if the required adelic
  hypothesis were proved;** algebraization would produce a proper
  algebraic `D`-invariant hypersurface, and Section 7 below proves directly
  that none exists;
* **none of the cited theorems supplies that adelic hypothesis for the
  exponential distribution;** in characteristic `p` the distribution is
  not `p`-closed at any good prime;
* the ordinary exponential formal leaf has arithmetic/Gevrey type
  `alpha=1` and analytic growth order `rho=1`.  Herblot's slope inequality
  is then exactly non-contradictory, not algebraizing;
* a single leaf and the formal saturation (1.2) are different objects.
  Bost's foliation theorem concerns the former.  Applying his general
  formal-germ theorem to the latter requires separately proving its
  Bombieri product-of-sizes condition and a global Liouville
  uniformization;
* low-degree elements of `J_T` give finite contact.  They do not by
  themselves prove either condition, nor the positive canonical
  Arakelov degree in the Bost--Chambert-Loir criterion.

Thus this is a precise possible bypass of Massold, but at present it
repackages the missing strict arithmetic surplus rather than creating it.

## 2. The exact Bost criteria

### 2.1 Algebraic leaves

Bost's Theorem 2.1 starts with a smooth algebraic variety `X/K`, a
`K`-rational point `P`, and an involutive **algebraic subbundle**
`F subset T_X`.  It assumes:

1. for almost every prime `p`, the reduction of `F` is stable under the
   restricted `p`-th power of derivations (equivalently, its foliation
   `p`-curvature vanishes);
2. at one complex embedding, the analytic leaf through `P` contains a
   neighbourhood having the Liouville property.

It then concludes that the leaf is algebraic.  The source is
[Bost, Theorem 2.1](https://numdam.org/item/PMIHES_2001__93__161_0/).
The Liouville condition is satisfied, for example, by an entire
uniformization from `C^d`.

### 2.2 General smooth formal germs

The more basic Theorem 3.4 applies to a smooth formal germ
`Vhat subset Xhat_P` of any dimension.  If `R_p` denotes its size at the
finite place `p`, its three hypotheses are

\[
 R_{\mathfrak p}>0\quad\hbox{for every }\mathfrak p,
 \qquad
 \sum_{\mathfrak p}\log R_{\mathfrak p}^{-1}<\infty,       \tag{2.1}
\]

analyticity at every complex embedding, and a global holomorphic
uniformization of one complex germ from a Liouville manifold.  The
conclusion is that the formal germ is a branch of an algebraic subvariety
of the same dimension.  See
[Bost, Theorem 3.4](https://numdam.org/item/PMIHES_2001__93__161_0/).

The summability in (2.1), often called the Bombieri condition, is the
important point.  Mere positive `p`-adic convergence radius at every
prime is not enough.  For a general algebraic foliation Bost obtains only

\[
 \log R_{\mathfrak p}^{-1}
 \ \ll\ [K_{\mathfrak p}:\mathbf Q_p]\frac{\log p}{p-1}, \tag{2.2}
\]

whose sum diverges.  Vanishing `p`-curvature improves this to

\[
 \log R_{\mathfrak p}^{-1}
 \ \ll\ [K_{\mathfrak p}:\mathbf Q_p]\frac{\log p}{p^2}, \tag{2.3}
\]

which is summable.  Bost explicitly identifies the graph of the ordinary
exponential as the essentially optimal example for (2.2).

## 3. Exact characteristic-`p` calculation

Work in

\[
 R_p=\mathbf F_p[x_1,\ldots,x_n,y_1^{\pm1},\ldots,y_n^{\pm1}].
\]

Put `D_i=partial_{x_i}` and `E_i=y_i partial_{y_i}`.  The two derivations
commute.  On a monomial `x_i^a y_i^b`,

\[
 D_i^p=0,
 \qquad
 E_i^p(x_i^a y_i^b)=b^p x_i^a y_i^b
                  =b x_i^a y_i^b=E_i(x_i^a y_i^b). \tag{3.1}
\]

Since commuting operators satisfy the characteristic-`p` binomial
identity,

\[
 \boxed{\delta_i^{[p]}=\delta_i^p
       =(D_i+E_i)^p=E_i=y_i\partial_{y_i}.}          \tag{3.2}
\]

This is not an `R_p`-linear combination of the `delta_j`.  Indeed, from

\[
 y_i\partial_{y_i}=\sum_j a_j
 (\partial_{x_j}+y_j\partial_{y_j})                 \tag{3.3}
\]

comparison of the `partial_{x_j}` coefficients gives every `a_j=0`, a
contradiction.  Equivalently, the `p`-curvature class is

\[
 \psi_p(\delta_i)=y_i\partial_{y_i}\bmod\mathcal D
                 =-\partial_{x_i}\bmod\mathcal D\ne0.       \tag{3.4}
\]

Consequently the exponential distribution is not `p`-closed for **any**
good prime.  Its density of vanishing `p`-curvatures in Herblot's sense is
`beta=0`, not merely an unknown density.

This also explains why reduction of `e^t=sum t^k/k!` is not a formal flow
over `F_p`: the coefficients cease to be integral at order `p`, exactly
when (3.2) exits the distribution.

## 4. The `alpha`-arithmetic/Gevrey threshold

Herblot calls a smooth formal germ `alpha`-analytic (Gasbarri's
`LG`-germ of type `alpha`) when, outside finitely many places, a formal
straightening has coefficients satisfying

\[
 |a_I|_{\mathfrak p}
 \le C_{\mathfrak p}^{|I|}|I!|_{\mathfrak p}^{-\alpha},
 \qquad
 \prod_{\mathfrak p}C_{\mathfrak p}<\infty .        \tag{4.1}
\]

This implies `alpha`-arithmeticity, formulated as the global evaluation
map height bound

\[
 \frac1{[K:\mathbf Q]}
 \sum_{v\notin S}h_v(\varphi^k_D)
 \le (\alpha+o(1))k\log k+O_S(k+D).                 \tag{4.2}
\]

The precise definitions and implication are in
[Herblot, Sections 1--2](https://webusers.imj-prg.fr/~mathilde.herblot/publi/SL.pdf).
For a leaf of a regular algebraic foliation one always obtains type `1`.
If `beta` is Herblot's weighted density of primes with vanishing
`p`-curvature, Proposition 3.6 improves this only to

\[
                         \alpha=1-\beta.             \tag{4.3}
\]

By (3.4), our distribution yields only

\[
                         \boxed{\alpha=1}.           \tag{4.4}
\]

For a one-dimensional exponential leaf

\[
 t\longmapsto(a+t,be^t),                             \tag{4.5}
\]

the natural complex uniformization has order `rho=1`.  Herblot's Theorem
6.1 says that for one formal curve based at a rational point (`m=d_1=1`),
if its Zariski closure has dimension `r>1`, then

\[
                  \frac1\alpha\le\frac r{r-1}\rho. \tag{4.6}
\]

At `alpha=rho=1` this is

\[
                         1\le\frac r{r-1},           \tag{4.7}
\]

which is true for every `r>1`.  Therefore the theorem gives no
algebraicity.  To force algebraicity without knowing `r`, this
one-germ version would need the strict inequality

\[
                         \alpha<\frac1{2\rho};       \tag{4.8}
\]

or a genuinely stronger multi-centre input on one and the same analytic
curve.  The restricted-power construction has not established either.
See [Herblot, Theorem 6.1](https://webusers.imj-prg.fr/~mathilde.herblot/publi/SL.pdf).

## 5. Capacities and canonical slopes do not remove the hypothesis

Bost--Chambert-Loir define an `A`-analytic formal curve by analyticity at
all places together with the positive product of its finite-place sizes,
the same summability phenomenon as (2.1).  Their Theorem 6.1 states

\[
 \widehat{\deg}
 (T_P\widehat C,\|\cdot\|^{\rm can})>0
 \quad\Longrightarrow\quad
 \widehat C\ \hbox{is algebraic}.                   \tag{5.1}
\]

See
[Bost--Chambert-Loir, Theorem 6.1](https://arxiv.org/abs/math/0702593).
The capacitary metric is a way to prove the positivity in (5.1); it is not
automatic from high finite contact.  In particular, their discussion
shows that even `log(1+X)` is not `A`-analytic: its local sizes contribute
the divergent series `sum_p log(p)/(p-1)`.

Thus an element `F_{D,T} in J_T` of small degree and height controls a
finite evaluation map.  To invoke (5.1), one still needs a **uniform
asymptotic negative slope at all places** strong enough to prove both
`A`-analyticity and positive canonical degree.  This is the same strict
surplus that disappeared in the Massold ledger; the word "capacity" does
not make the factorial term vanish.

## 6. A leaf is not the formal saturation hypersurface

There are two distinct formal objects.

### 6.1 One leaf

Fix constants `c_i`.  The leaf

\[
 x_i=a_i+t_i,
 \qquad y_i=b_i e^{t_i}                              \tag{6.1}
\]

has dimension `n`.  It is the object to which Bost's foliation theorem
applies.  It has an entire Liouville uniformization, but fails the
`p`-closed hypothesis by (3.2).

### 6.2 The saturation of `V`

The formal hypersurface

\[
 H(y_1e^{-x_1},\ldots,y_ne^{-x_n})=0                \tag{6.2}
\]

has dimension `2n-1`.  It is a union of leaves, parameterized formally by
`n` leaf variables and `n-1` variables on the quotient hypersurface
`H(c)=0`.  It is **not** a leaf of the rank-`n` algebraic distribution.
Nor may one apply the foliation theorem to `T_{\widehat W}`: that is a
formal tangent bundle, not an algebraic subbundle of the tangent bundle
of `G`.

Bost's general Theorem 3.4 could apply to (6.2), but only after proving:

1. that the germ is defined over a number field at an algebraic centre;
2. the adelic size product (2.1);
3. analyticity at every complex embedding;
4. a global Liouville uniformization of the quotient germ `H(c)=0`.

The local formal Frobenius theorem in Note 1470 proves none of items
2 or 4.  Even item 1 requires choosing an algebraic smooth transverse
point and descending the compatible formal first integral; a construction
only over the function field of the generic point is not enough for an
arithmetic theorem over a number field.

Gasbarri's higher-dimensional result also does not algebraize one such
germ.  It bounds the locus of algebraic preimages of a finite-order map
from a conformally parabolic variety, by producing a positive current
with controlled mass.  In the natural parameter space of (6.2), of
dimension `2n-1`, the visible algebraic locus coming from `V` has dimension
only `n-1`; its failure to be Zariski dense is compatible with Gasbarri's
conclusion.  See
[Gasbarri, *Analytic subvarieties with many rational points*](https://arxiv.org/abs/0811.3195).

## 7. What algebraization would buy: algebraic differential simplicity

For completeness, the desired final contradiction is elementary once
algebraization preserves `D`-invariance.

Let

\[
 R=K[x_1,\ldots,x_n,y_1^{\pm1},\ldots,y_n^{\pm1}]. \tag{7.1}
\]

Suppose an irreducible nonunit `f in R` defines a hypersurface invariant
under every `delta_i`.  Then

\[
                         \delta_i f=h_i f            \tag{7.2}
\]

for some `h_i in R`.  Comparing `x`-degrees and then Laurent Newton
polytopes shows that `h_i` is a scalar: multiplication by a nonconstant
Laurent polynomial would strictly enlarge or translate the finite Newton
polytope of `f`, whereas `delta_i` does not enlarge it.

Write

\[
                         f=\sum_{m\in\mathbf Z^n}p_m(x)y^m. \tag{7.3}
\]

Equation (7.2) becomes

\[
                 \partial_{x_i}p_m=(h_i-m_i)p_m.     \tag{7.4}
\]

A nonzero polynomial cannot be an eigenvector of `partial_{x_i}` with a
nonzero eigenvalue.  Hence every nonzero term has `m_i=h_i` and is
independent of `x_i`, for every `i`.  Thus `f` is a scalar times one
Laurent monomial `y^m`, which is a unit in `R`, a contradiction.

Therefore

\[
 \boxed{\text{there is no proper algebraic hypersurface of }G
        \text{ invariant under all }\delta_i.}       \tag{7.5}
\]

If (6.2) algebraized to an irreducible hypersurface `Y`, formal tangency
along its branch through `V` would imply tangency on a nonempty Zariski
open subset of `Y`: completion at the generic point of `V` is faithfully
flat, so the class of `delta_i(f)` in `O_Y` already vanishes locally.
Tangency is closed and therefore holds on all of `Y`, contradicting
(7.5).  This is even sharper than invoking Ax--Schanuel at the final step.

## 8. The geometric-along-`V` alternative also needs positivity

Bost's geometric Theorem 3.5 algebraizes a smooth formal subscheme along
a positive-dimensional projective centre `V_0` when its normal bundle is
big.  In the transverse normal form of Note 1470,

\[
 T_{\widehat W}|_V=T_V\oplus\mathcal D|_V,
 \qquad
 N_{V/\widehat W}\simeq\mathcal D|_V.               \tag{8.1}
\]

On the affine group the `delta_i` globally frame `D`, so this normal
bundle is trivial there.  A trivial rank-`n` bundle on a projective
compactification is not big: the top power of
`O_{P(D)}(1)` vanishes beyond the fibre dimension.  Boundary extensions
can twist (8.1), but no positive/big extension has been constructed.
Hence the geometric theorem does not currently bypass the arithmetic
problem either.

## 9. Minimal new theorem target

The smallest useful target is not another finite-order lifting lemma.
It is the following strict adelic statement.

> **Formal-saturation strict-surplus target.**  Under a minimal Schanuel
> defect and `T_V cap D=0`, construct the compatible formal saturation
> `What` along a number-field algebraic open subset of `V`, and prove one
> of:
>
> 1. an adelic size estimate
>    `sum_p log R_p(What)^(-1)<infinity` together with a Liouville
>    uniformization; or
> 2. on a one-dimensional slice, `alpha`-arithmeticity with
>    `alpha<1/(2 rho)` (in particular `alpha<1/2` for exponential order
>    `rho=1`); or
> 3. a big extension of `N_{V/What}` on a projective compactification.

Any one of these would invoke an existing algebraization theorem; formal
`D`-invariance would then contradict (7.5).  For option 1, the quantitative
content is exactly an improvement from the nonsummable exponential cost

\[
                  \frac{\log p}{p-1}                \tag{9.1}
\]

to a summable cost such as

\[
                  O\!\left(\frac{\log p}{p^{1+\varepsilon}}\right). \tag{9.2}
\]

Equivalently, an integral divided-power/theta construction must cancel a
strict positive fraction of the factorial denominators **uniformly over
the primes**, not merely produce additional complex contact at finitely
many orders.  This is the exact arithmetic theorem that a computational
Smith/gcd experiment should now test.

No statement above proves Schanuel's conjecture.  It gives a rigorous
usable/non-usable decision for the formal-leaf algebraization bypass and
isolates its minimal missing estimate.

`tools/check-bost-exponential-p-curvature.py` checks (3.2) exactly on
Laurent monomials for `p=2,3,5,7,11`, the coefficient obstruction (3.3),
and the critical Herblot inequality (4.7).

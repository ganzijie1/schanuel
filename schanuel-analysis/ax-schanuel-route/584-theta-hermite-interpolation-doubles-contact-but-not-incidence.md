# Theta-Hermite interpolation doubles contact but not incidence

## Status

`EXACT COMBINED EFFECT / NO ARITHMETIC CLOSURE`.
This note combines the multilevel-theta proposal with the interpolation
determinant, rather than testing them separately. The regulator critical
point genuinely doubles the first local interpolation contact. Theta
coordinates preserve that first doubling. A multi-node Vandermonde in the
squared local parameter requires an additional even-jet symmetry; a simple
critical point alone does not provide it. Moreover every translation-
invariant determinant eliminates the unknown endpoint value. A theta
section chosen to vanish at that value restores absolute incidence only by
depending on the `Qbar`-generic endpoint.

## 1. Critical normal form in theta coordinates

Use the local normal form of Note 582,

\[
                 s(t)=c+a t^2+O(t^3),\qquad a\ne0,          \tag{1.1}
\]

in a horizontal analytic frame. Let `theta_alpha` be any local theta
coordinate at any fixed level. Taylor expansion gives

\[
 \theta_\alpha(s(t))
 =\theta_\alpha(c)+d\theta_\alpha|_c(a)t^2+O(t^3).          \tag{1.2}
\]

Thus

\[
                 \frac d{dt}\theta_\alpha(s(t))\big|_{t=0}=0. \tag{1.3}
\]

This is a real gain: every fixed theta coordinate has contact at least two
with its endpoint value. It is not theta-divisor membership, because
`theta_alpha(c)` is unrestricted.

## 2. The Hermite determinant sees the square parameter

For two nodes `0,t`, the basic determinant is

\[
 \det\begin{pmatrix}
  1&\theta_\alpha(s(0))\\
  1&\theta_\alpha(s(t))
 \end{pmatrix}
 =d\theta_\alpha|_c(a)t^2+O(t^3).                           \tag{2.1}
\]

More generally, take analytic functions `f_j(s)` and nodes `t_1,...,t_m`.
If their coefficient matrix through the even orders
`1,t^2,...,t^(2m-2)` is nonsingular and the intervening odd terms are absent
to the required order, their leading evaluation determinant is a
Vandermonde in `q_i=t_i^2`:

\[
 \det\bigl(f_j(s(t_i))\bigr)_{i,j=0}^{m-1}
   =C(c,a)\prod_{1\le i<k\le m}(t_k^2-t_i^2)
     +\text{higher terms}.                                 \tag{2.2}
\]

When `C(c,a)\ne0`, the total collision order is `m(m-1)`, twice the
ordinary Vandermonde order `m(m-1)/2`. Multilevel theta supplies more
coordinates `f_j`, but does not change the source of the gain: it is the
single critical equation `s'(0)=0`.

The simple critical equation does not remove the `t^3,t^5,...` jets. If they
are present, the ordinary multi-node evaluation determinant need not have
the squared-parameter leading term (2.2). One can isolate an even-jet block
with confluent/Hermite rows only by supplying and eliminating the odd jets
at the center. At `b_0` those are additional transcendental endpoint data;
at algebraic proxy centers the exact critical normal form is lost.

Thus the unconditional gain is the order-two statement (2.1). The full
doubled Vandermonde is conditional on an endpoint-independent even symmetry
or an arithmetic construction of the required jet projector. Even then it
is multiplicity of the same critical incidence, not a second independent
incidence in the local DVR.

## 3. Why the determinant loses the desired value

The affine two-node determinant for `s`, and every determinant formed only
from its pairwise differences or derivative rows, is unchanged under a flat
translation. After theta embedding the numerical coefficient can depend on
`c`, because theta is nonlinear, but the determinant still only compares:

\[
             \theta_\alpha(s(t))-\theta_\alpha(c).          \tag{3.1}
\]

It does not determine whether `c` is the zero of the normal-function target.

Using a projective theta embedding does not repair this. Its coordinate
vector at the endpoint,

\[
       [\theta_0(c):\cdots:\theta_N(c)],                    \tag{3.2}
\]

is generally nonzero. Interpolation reconstructs or cancels (3.2); it does
not prove that `c` is the distinguished origin. An embedding can separate
the origin from `c` only after both values are available in the same
arithmetic fiber. The selected endpoint fiber is exactly what lacks a
number-field norm.

## 4. Choosing a vanishing characteristic is endpoint framing

For a principally polarized abelian target one can translate a theta
divisor so that it passes through a prescribed point `c`. The translated
section then satisfies

\[
                           \theta_c(c)=0.                   \tag{4.1}
\]

But the translation parameter is `c=s(b_0)`. Unless it is independently
proved to be algebraic/torsion over the fixed field, the divisor in (4.1)
is defined using the `Qbar`-generic endpoint. This is the theta version of
choosing the integration constant at `b_0`.

Fixed level structures and all fixed theta characteristics avoid that
circularity, but none is forced to vanish at `c`. Taking all
characteristics only gives a projective coordinate system; base-point
freeness says that some coordinate is nonzero, not that a prescribed
arithmetic coordinate vanishes.

## 5. Arithmetic ledger

There are two possible interpolation centers.

1. Center at `b_0`. Then (2.1)--(2.2) give exact doubled contact, but the
   determinant contains theta values or jets at a transcendental endpoint
   and has no product-formula norm over the coefficient field.
2. Center at algebraic proxies approaching `b_0`. Then the determinant is
   arithmetic, but the exact critical equation is no longer centered there.
   Transporting the Hermite jets back to `b_0` introduces the same
   center-distance and height payment computed in Notes 568 and 570.

Theta multiplication adds level-dependent coordinates and comparison
factors. After those factors are removed, the residual-dependent analytic
gain is still the doubled contact from (1.1). It does not provide an
independent horizontal zero or an endpoint-independent absolute value row.

## 6. Exact condition under which the combination would work

The combined method would become decisive if one first proved one of:

1. `c` is zero or fixed-order torsion in an arithmetic normal-function
   target;
2. an `F`-defined theta divisor contains `c`;
3. the endpoint theta vector (3.2) has an arithmetic comparison compatible
   with all conjugates; or
4. a second independent horizontal incidence fixes the absolute constant.

Each condition is a value theorem. Once it is available, theta-Hermite
interpolation can amplify the resulting incidence. It cannot manufacture
that theorem from the derivative-zero condition.

## 7. Verdict

`POSITIVE`: multilevel theta plus Hermite interpolation exactly doubles the
first local collision order. It yields a full squared-parameter Vandermonde
only under an additional even-jet symmetry or arithmetic jet projector.

`NEGATIVE`: the gain is the multiplicity of one critical incidence. The
determinant cancels the unknown endpoint value, while a theta translate that
vanishes there depends on that value.

`OPEN`: supply an endpoint-independent arithmetic value incidence first;
then use the doubled theta-Hermite contact as an amplifier rather than as the
source of the missing incidence.

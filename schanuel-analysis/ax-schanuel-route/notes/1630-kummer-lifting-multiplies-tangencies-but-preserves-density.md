# Note 1630. Kummer lifting multiplies tangencies but preserves complexity density

## 1. Setup

Let

\[
 C:\ P(x,y)=0\subset {\mathbb A}^1\times{\mathbb G}_m
\]

be a noncoordinate irreducible relation curve over a number field, and put

\[
 {\cal D}=\partial_x+\alpha y\partial_y,\qquad
 \omega=d\log y-\alpha\,dx .
\]

On the normalization \(\widetilde C\), the affine zeros of \(\omega\) are
exactly the tangencies \(P={\cal D}P=0\), counted with their local
intersection multiplicities.  Note 1626 shows that their total number

\[
 \tau(C)=\deg\operatorname{Zero}(\omega)
\]

is positive unless \(C\) is horizontal or vertical; those coordinate cases
are already excluded in the surviving Gel'fond problem.

## 2. The Kummer pullback

For \(m\geq1\), consider

\[
 \phi_m(X,Y)=(mX,Y^m).
\]

It is finite étale of degree \(m\) on
\({\mathbb A}^1\times{\mathbb G}_m\).  The pulled-back relation is

\[
 P_m(X,Y)=P(mX,Y^m).
\]

Writing

\[
 {\cal D}_m=\partial_X+\alpha Y\partial_Y,\qquad
 \omega_m=d\log Y-\alpha\,dX ,
\]

gives the exact identities

\[
 \phi_m^*\omega=m\omega_m,\qquad
 {\cal D}_mP_m=m({\cal D}P)(mX,Y^m).                 \tag{2.1}
\]

Thus every tangency of \(C\) has \(m\) inverse images over an algebraic
closure, with the same local contact order.  If the pullback splits into
normal irreducible components \(C_\gamma\), and
\(\widetilde C_\gamma\to\widetilde C\) has degree \(r_\gamma\), then

\[
 \tau(C_\gamma)=r_\gamma\tau(C),\qquad
 \sum_\gamma r_\gamma=m,
\]

and hence

\[
 \sum_\gamma\tau(C_\gamma)=m\tau(C).                 \tag{2.2}
\]

So Kummer lifting really does manufacture linearly many algebraic collision
centres.  It does not manufacture higher local multiplicity.

## 3. The complexity ledger

If the Laurent \(Y\)-width of \(P\) is

\[
 w_Y(P)=\max\{j:[X^iY^j]P\neq0\}
       -\min\{j:[X^iY^j]P\neq0\},
\]

then

\[
 w_Y(P_m)=m\,w_Y(P).                                  \tag{3.1}
\]

Likewise, the generic fibre degree of the Kummer cover is \(m\).  A norm
which descends values from the \(m\) inverse images multiplies polynomial
degree and coefficient-height budgets by at least the same linear scale;
Note 1627 gives the sharper arithmetic ledger, including all uncontrolled
conjugate roots.

Combining (2.2) and (3.1),

\[
 \frac{\text{number of pulled-back tangencies}}
      {\text{Laurent width / generic cover degree}}
 =
 O_C(1).                                               \tag{3.2}
\]

There is no superlinear density gain.  Even granting a bounded analytic
saving at every algebraic tangency, the total saving is \(O(m)\), while the
degree or norm cost is also \(\Omega(m)\).

## 4. Consequence for the missing factor

The Waldschmidt comparison in Note 1622 needs an additional factor of order
\(D/\log D\) beyond the \(O(D^2H)\) bivariate interpolation budget.  Merely
replacing one tangency by its Kummer orbit cannot supply it:

\[
 \text{centres}\asymp m,\qquad
 \text{degree/field/norm cost}\asymp m.
\]

The exact norm calculation of Note 1627 is stronger: for rational-orbit
centres its transcendence-measure deficit grows roughly like
\(Q'^4D/\log(Q'D)\), rather than shrinking.

Therefore algebraic tangencies remain useful local data, but Kummer
multiplication alone does not turn them into the required superquadratic
smallness.  A viable construction must add a saving per centre which grows
faster than its field and height cost, or must lower the degree exponent in
the available transcendence measure.


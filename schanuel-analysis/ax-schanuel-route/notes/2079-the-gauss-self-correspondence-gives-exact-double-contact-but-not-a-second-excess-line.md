# Note 2079. The Gauss self-correspondence gives exact double contact but not a second excess line

## 1. The closest canonical marked correspondence

Retain the smooth transverse plane curve \(C\) and its direction Gauss map
\[
 \kappa:C\longrightarrow\mathbf P^1
\]
from Note 2078.  Since
\[
 m:=\deg\kappa=d(d-1)\ge2,                            \tag{1.1}
\]
the fibre product
\[
 \mathcal G=C\times_{\mathbf P^1}C                    \tag{1.2}
\]
has, over a generic point \(P\), points \((P,Q)\) with \(Q\ne P\).  They
parameterize distinct points with parallel tangent lines:
\[
 [F_X(P):F_Y(P)]=[F_X(Q):F_Y(Q)].                    \tag{1.3}
\]
This is an algebraic correspondence defined over the coefficient field of
\(C\).  It preserves the marked logarithmic conormal direction exactly and
is therefore the first natural candidate for the second-excess target of
Note 2076.

## 2. Translation produces double contact

Work in the affine plane and put
\[
 \delta=Q-P,\qquad
 H_{P,Q}(X)=F(X+\delta).                              \tag{2.1}
\]
Then
\[
 H_{P,Q}(P)=F(Q)=0.                                  \tag{2.2}
\]
Equation (1.3) gives a nonzero scalar \(u(P,Q)\) such that
\[
 \nabla H_{P,Q}(P)=\nabla F(Q)
                  =u(P,Q)\nabla F(P).                \tag{2.3}
\]
Consequently
\[
 G_{P,Q}(X)=H_{P,Q}(X)-u(P,Q)F(X)                    \tag{2.4}
\]
has
\[
 G_{P,Q}(P)=0,\qquad dG_{P,Q}(P)=0.                  \tag{2.5}
\]
Equivalently, the translated copy \(C-\delta\) and \(C\) have intersection
multiplicity at least two at \(P\).

This construction is intrinsic on a chart of \(\mathcal G\), after clearing
the denominator used to define \(u\).

## 3. The generic selected point gives exactly order two

The ramification divisor \(R_\kappa\) is a proper divisor because
\(\kappa\) is a finite separable map in characteristic zero.  The selected
minimal-counterexample point is \(\overline{\mathbf Q}\)-generic on \(C\),
so
\[
                         P\notin R_\kappa.             \tag{3.1}
\]
Near such a point, the Gauss direction is a local parameter.  Two distinct
local sheets of the fibre product have equal first tangent direction but,
generically, unequal curvature.  Hence the contact in (2.5) is exactly two
away from the further closed locus where the second fundamental forms also
coincide.

In particular, the Gauss self-correspondence does not give an automatic
third-order collision at the selected point.  Requiring order at least
three imposes one additional algebraic equation on \(\mathcal G\); genericity
avoids it unless that equation vanishes identically, which would force a
special translation symmetry or a degenerate Gauss map.

## 4. Why this is not a second excess covector

At \(P\), both curves in Section 2 have the same conormal line.  Thus their
two conormal vectors span a one-dimensional space:
\[
 \langle dF(P),dH_{P,Q}(P)\rangle
 =\langle dF(P)\rangle.                               \tag{4.1}
\]
The difference (2.4) starts in the square of the maximal ideal and records
a second fundamental-form difference.  It does not enlarge
\[
 N^*_{V/G}\cap\operatorname {Ann}(\mathcal D).        \tag{4.2}
\]
Therefore it neither lowers the first-order distribution rank nor invokes
the Frobenius contradiction of Note 2076.

This distinction is structural.  Note 1470 proves that, for the integrable
exponential distribution, a finite second-order excess representative can
always be changed by an \(I^2\) correction.  Only a genuinely independent
first-order conormal, or compatible control through every order, gives an
exponential germ.

There is also a coefficient-field obstruction.  The translation vector
\(Q-P\) is an algebraic function on \(\mathcal G\), not a fixed
\(\overline{\mathbf Q}\)-constant after specialization at the selected
generic point.  The total correspondence is algebraic, but the translated
individual carrier at \(P\) is defined over the transcendental residue
field of \((P,Q)\).

## 5. Exact ramification and boundary ledger

Riemann--Hurwitz gives
\[
 K_C=\kappa^*K_{\mathbf P^1}+R_\kappa,
\]
and therefore
\[
 \deg R_\kappa=2g(C)-2+2m.                            \tag{5.1}
\]
For a smooth plane curve,
\[
 2g(C)-2=d(d-3),\qquad m=d(d-1),
\]
so
\[
 \boxed{\deg R_\kappa=3d^2-5d.}                      \tag{5.2}
\]
Combining Note 2078's
\(\kappa^*\mathcal O(1)=\omega_C(2D)\) with Riemann--Hurwitz yields the
line-bundle identity
\[
 \boxed{\mathcal O_C(R_\kappa+2D)
        \simeq\kappa^*\mathcal O_{\mathbf P^1}(3).}   \tag{5.3}
\]
Indeed both sides have degree \(3m\).

Thus ramification, boundary, and Gauss degree satisfy an exact equality;
ramification is not an uncharged source of higher contact.  At the generic
selected point it contributes no local multiplicity at all.

## 6. Surviving marked-correspondence target

The Gauss self-correspondence supplies:

* an algebraic family of equal marked conormal directions;
* exact order-two translated contact;
* a finite cover whose ramification is completely controlled.

It does not supply:

* a second independent logarithmic conormal;
* order-three contact at the generic selected point;
* a fixed-number-field translated carrier;
* a pole saving below Note 2078's \(T\deg\kappa\) threshold.

A successful refinement must therefore add an identity tied to the
exponential incidence, not merely to the algebraic Gauss map.  Concretely,
it must either make the translated carrier descend without the moving
vector \(Q-P\), or make the equal-conormal correspondence compatible at
unbounded order.


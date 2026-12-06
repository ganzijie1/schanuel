# Note 2116. A weight-minus-two cut in the free three-step torsor loses two weak directions

## 1. The first unexcluded nilpotent model

Note 2114 closes every two-step central realization of TAGPRE.  The first
remaining toy model is the free three-step nilpotent Lie algebra on two
horizontal generators:

\[
 \mathfrak g=\langle X,Y,Z,U,V\rangle,
 \qquad Z=[X,Y],\quad U=[X,Z],\quad V=[Y,Z],          \tag{1.1}
\]

with \(U,V\) central.  Its grading is

\[
 \mathfrak g_{-1}=\langle X,Y\rangle,\quad
 \mathfrak g_{-2}=\langle Z\rangle,\quad
 \mathfrak g_{-3}=\langle U,V\rangle.                \tag{1.2}
\]

This is the smallest model in which the weight-minus-two commutator is no
longer central and a separating twist can first be visible in weight minus
three.

## 2. Exact BCH law

Use exponential coordinates of the first kind

\[
 a=xX+yY+zZ+uU+vV,\qquad
 b=x'X+y'Y+z'Z+u'U+v'V.                             \tag{2.1}
\]

Put \(c=xy'-yx'\).  Since the algebra has class three,

\[
 \operatorname{BCH}(a,b)=a+b+\frac12[a,b]
 +\frac1{12}\bigl([a,[a,b]]+[b,[b,a]]\bigr).        \tag{2.2}
\]

The product coordinates are

\[
\begin{aligned}
 x''&=x+x',& y''&=y+y',\\
 z''&=z+z'+\frac12c,\\
 u''&=u+u'+\frac12(xz'-zx')+\frac1{12}c(x-x'),\\
 v''&=v+v'+\frac12(yz'-zy')+\frac1{12}c(y-y').
\end{aligned}                                       \tag{2.3}
\]

Thus \(z=0\) is saturated by the top center
\(\exp\langle U,V\rangle\), but not by the weight-minus-two direction or
by both horizontal directions.

## 3. The Lie-subalgebra obstruction

Let \(\mathfrak h\subset\mathfrak g\) be the Lie algebra of the connected
algebraic monodromy group remaining after restriction to an analytic locus
contained in a smooth weight-minus-two incidence.  After translating the
base point and taking the conormal, the essential condition is

\[
 \mathfrak h\subset\ker(dz).                         \tag{3.1}
\]

Let

\[
 p:\ker(dz)\longrightarrow H:=\langle X,Y\rangle    \tag{3.2}
\]

be horizontal projection.  If \(p(\mathfrak h)\) contained two independent
vectors, choose \(A,B\in\mathfrak h\) with independent horizontal parts.
The \(Z\)-coefficient of their bracket would be

\[
 dz([A,B])=\det\begin{pmatrix}x_A&y_A\\x_B&y_B\end{pmatrix}\ne0. \tag{3.3}
\]

But \([A,B]\in\mathfrak h\subset\ker(dz)\), a contradiction.  Hence

\[
 \dim p(\mathfrak h)\le1.                            \tag{3.4}
\]

Moreover

\[
 \ker(p)\cap\ker(dz)=\langle U,V\rangle,             \tag{3.5}
\]

so

\[
 \boxed{\dim\mathfrak h\le1+2=3.}                   \tag{3.6}
\]

The unrestricted orbit has dimension five.  Therefore a genuine
weight-minus-two cut costs at least two weak-orbit dimensions:

\[
 \boxed{w\ge2.}                                      \tag{3.7}
\]

This remains true although both top central coordinates are tangent to the
incidence.  Retaining the top center is not retaining the full weak orbit:
the bracket relation forces the loss of one horizontal generator together
with \(Z\).

## 4. Comparison with horizontal cuts

The bound is special to a conormal that detects \(Z\).  For example

\[
 \langle X,Z,U,V\rangle                              \tag{4.1}
\]

is a codimension-one Lie subalgebra, corresponding to a horizontal cut
such as \(y=0\).  It loses only one weak direction.  But that cut does not
use the noncentral weight-minus-two coordinate and supplies no new
commutator coupling for the selected relation.

Thus there are two relevant cases.

1. The incidence detects \(Z\).  Then (3.7) gives \(w\ge2\).
2. It does not detect \(Z\).  Then it descends, at first order, past the
   proposed weight-minus-two coupling and is only a horizontal or top-center
   condition.

The putative depth-three escape is not defect-neutral.

## 5. TAGPRE ledger

TAGPRE requires two algebraically independent equations sharing one
analytic divisor:

\[
 (a,r,w)=(2,1,0),\qquad\kappa=a-r-w=1.              \tag{5.1}
\]

If the second equation is generated internally by cutting the
weight-minus-two coordinate of the free three-step path torsor, then

\[
 \kappa\le2-1-2=-1.                                  \tag{5.2}
\]

Even the weaker statement \(w\ge1\) would give no positive defect.
Consequently neither a two-step center nor the first three-step noncentral
commutator can be the missing uncharged return.

The next construction must use an algebraic coordinate transverse to the
unipotent weak orbit: an equation may raise ambient algebraic codimension
without reducing monodromy only if its conormal lives outside the orbit
cotangent space.  In period-torsor language, the remaining target is an
**external transverse period return** rather than a deeper internal
iterated-integral coordinate.

This note does not construct that return.  It proves that increasing the
nilpotent depth from two to three, by itself, cannot realize TAGPRE.

Run: python tools/check-note2116-three-step-weak-loss.py

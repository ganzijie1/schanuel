# Note 2117. Kummer-orbit invariants cannot supply the external transverse return

## 1. Why invariants are the next exact target

Notes 2114 and 2116 show that every extra equation which genuinely cuts an
internal unipotent coordinate pays weak-orbit codimension.  TAGPRE requires

\[
 (a,r,w)=(2,1,0).                                    \tag{1.1}
\]

Consequently its two conormals must annihilate the weak-orbit tangent
space.  Locally they are functions on the weak-orbit quotient.  This note
tests the most immediate quotient: the invariant ring of the Kummer period
torsor itself.

## 2. Exact invariant ring

Work over an algebraically closed field \(K\) of characteristic zero with
affine coordinates

\[
 (X_1,\ldots,X_n;Y_1^{\pm1},\ldots,Y_n^{\pm1}).      \tag{2.1}
\]

The Zariski closure of Kummer monodromy is \(\mathbf G_a^n\), acting by

\[
 X_i\longmapsto X_i+t_i,\qquad Y_i\longmapsto Y_i.   \tag{2.2}
\]

Its infinitesimal generators are \(\partial_{X_i}\).  Therefore

\[
\boxed{
 K[X_1,\ldots,X_n,Y_1^{\pm1},\ldots,Y_n^{\pm1}]
 ^{\mathbf G_a^n}
 =K[Y_1^{\pm1},\ldots,Y_n^{\pm1}].}                 \tag{2.3}
\]

Indeed, invariance is equivalent to
\(\partial_{X_i}P=0\) for every \(i\), so no \(X_i\) occurs.  Hence every
uncharged algebraic Kummer equation is a Laurent-polynomial equation in
the exponential coordinates alone.

## 3. A divisor return would force a rational affine hyperplane

Let

\[
 V=Z(F)\subset\mathbf A^n_{\mathbf C}                \tag{3.1}
\]

be an irreducible algebraic hypersurface defined over
\(\overline{\mathbf Q}\), and suppose a nonzero Laurent polynomial \(G\)
satisfies

\[
 G(e^{X_1},\ldots,e^{X_n})=0
 \quad\hbox{identically on a dense open of }V.        \tag{3.2}
\]

At the generic point of \(V\), the coordinate functions \(X_i\) have
differential rank \(n-1\).  If their classes were
\(\mathbf Q\)-linearly independent modulo constants, differential
Ax--Schanuel for the exponential would give

\[
 \operatorname{trdeg}_{\mathbf C}
 \mathbf C(X_1,\ldots,X_n,e^{X_1},\ldots,e^{X_n})
 \ge n+(n-1)=2n-1.                                  \tag{3.3}
\]

But \(F(X)=0\) and (3.2) give two algebraic equations in the \(2n\)
coordinates, so the same transcendence degree is at most \(2n-2\).  This
contradiction shows that there are

\[
 m=(m_1,\ldots,m_n)\in\mathbf Z^n\setminus\{0\},
 \qquad c\in\mathbf C
 \quad\text{with}\quad
 m\cdot X=c\ \text{on }V.                            \tag{3.4}
\]

Since \(V\) is an irreducible hypersurface, it equals that affine
hyperplane and \(F\) is associated to \(m\cdot X-c\).  Because \(V\) is
defined over \(\overline{\mathbf Q}\), necessarily
\(c\in\overline{\mathbf Q}\).

## 4. Evaluation at the selected logarithm point

Let \(a_i\) be logarithms of nonzero algebraic numbers
\(\beta_i=e^{a_i}\), and assume \(a\in V\).  Equation (3.4) gives

\[
 e^c=e^{m\cdot a}=\beta^m\in\overline{\mathbf Q}^{\,*}. \tag{4.1}
\]

But \(c\) is algebraic.  Hermite--Lindemann implies

\[
 c=0.                                                \tag{4.2}
\]

Thus

\[
 \beta^m=1,                                         \tag{4.3}
\]

contradicting full toric rank.  We obtain:

> **Kummer invariant-return no-go.**  
> At a full-toric-rank algebraic point, no nonzero weak-orbit-invariant
> Laurent equation can vanish along the irreducible algebraic logarithm
> divisor carrying the selected relation.

This excludes not merely two invariant returns, but even one.

## 5. Consequence for TAGPRE

The missing transverse equation cannot come from

1. a deeper internal iterated-integral coordinate, by Notes 2114 and 2116;
2. a Kummer weak-orbit invariant, by Sections 2--4;
3. an independent direct-product auxiliary factor, because its equation
   is uncoupled from the selected logarithm divisor, as already noted in
   Note 2107.

The surviving architecture must therefore be a genuinely non-split
variation whose reductive or pure-period quotient is algebraically coupled
to the Kummer logarithms, while its restricted monodromy remains full.
Equivalently, it must produce two independent quotient equations whose
pullbacks acquire the same factor \(F\), without either equation being a
Laurent relation in \(e^X\).

This is a much narrower target than “add a pure variation.”  It is a
non-split transverse-period propagation theorem.  Standard Kummer
invariants cannot realize it.

Run: python tools/check-note2117-kummer-invariant-return.py

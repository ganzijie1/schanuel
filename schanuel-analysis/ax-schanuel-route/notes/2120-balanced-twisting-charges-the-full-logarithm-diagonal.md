# Note 2120. Balanced twisting charges the full logarithm diagonal

## 1. The tempting external-parameter construction

Bakker--Tsimerman Proposition 5.5 allows an algebraic parameter space
\(\mathbf P\to S\) in a balanced twisting map.  It is tempting to take

\[
 \mathbf P=S\times\mathbf A^n_p                         \tag{1.1}
\]

and place the known algebraic divisor

\[
 F(p)=0                                                \tag{1.2}
\]

in the parameter coordinates.  The actual logarithm periods, however,
are coordinates \(X\) on the Kummer period torsor.  Equation (1.2) says
nothing about them until \(p\) is matched to \(X\).

## 2. Full diagonal matching

The honest incidence is

\[
 X_1=p_1,\ldots,X_n=p_n,\qquad F(p)=0.                \tag{2.1}
\]

At a smooth point of \(F=0\), its Jacobian has rank \(n+1\): the first
\(n\) rows contain the identity block in the \(X\)-variables, while the
last row has nonzero \(p\)-gradient.  Hence

\[
 \operatorname{codim}W=n+1.                          \tag{2.2}
\]

On the analytic twisting graph, the parameters \(p\) remain free before
the incidence is imposed.  The equations \(p=X(s)\) cost \(n\) analytic
dimensions, and \(F(p)=0\) costs one more.  Thus

\[
 \operatorname{codim}_{\Delta}U=n+1                  \tag{2.3}
\]

as well.  Proposition 5.5 sees equality, not a defect.

Fixing \(p=a\) is no better.  It replaces the diagonal by \(n\) fixed-value
equations and leaves an isolated parameter point.  The coefficients may be
complex, but the analytic codimension remains \(n\).

## 3. Partial matching

Suppose only \(k\) independent algebraic combinations of \(p\) and \(X\)
are matched.  At a regular point those equations have Jacobian rank \(k\)
both in the ambient incidence and on the twisting graph.  Adding \(r\)
independent equations in the free parameter gives

\[
 (a,r_{\rm an})=(k+r,k+r).                            \tag{3.1}
\]

No positive unit appears.

Two particularly misleading variants are:

1. \(F(p)=0\) and \(F(X)=0\).  These are two independent conditions on the
   free parameter and the period coordinate, so both sides have codimension
   two.
2. \(F(p)=0\) and \(F(p)=F(X)\).  At a smooth point this is again equivalent
   to \(F(p)=F(X)=0\), with rank two.

Matching only the normal coordinate does not make the two divisors the
same analytic condition; it imposes both.

## 4. Why singular diagonal tricks do not help

Replacing \(X-p\) by powers or products can lower the displayed Jacobian
rank, but it also lowers the local height of the algebraic incidence.
For example

\[
 (X-p)^2=0                                           \tag{4.1}
\]

defines a nonreduced thickening of the same diagonal.  It does not create
a second reduced conormal.  Likewise, equations
\(F(p)h_i(X,p)=0\) share the ambient factor \(F(p)\) and have local
codimension one on that component.

Jet versions are exactly the charged prolongations of Note 2110.

## 5. Consequence

Balanced twisting is a closure theorem, not a device that identifies an
external algebraic copy of the logarithm divisor with the period
coordinate for free.  Any such identification pays its full diagonal
rank.

Together with Notes 2118--2119, the arithmetic-to-functional gap is now:

> Produce a relation on the period coordinate \(X\) from the single
> algebraic specialization \(e^a=\beta\), without introducing a free copy
> \(p\) and paying the diagonal \(X=p\).

This is precisely the missing arithmetic propagation.  Parameter
enlargement, relative Ax--Schanuel, and ordinary jet twisting do not supply
it.

Run: python tools/check-note2120-balanced-diagonal-cost.py

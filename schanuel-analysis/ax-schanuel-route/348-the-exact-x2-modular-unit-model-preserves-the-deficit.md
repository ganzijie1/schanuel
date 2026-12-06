# The exact X(2) modular-unit model preserves the deficit

## An exact modular representation of the target

Use the modular lambda coordinate on

\[
X(2)=\mathbb P^1\setminus\{0,1,\infty\}.
\]

The functions \(\lambda\) and \(1-\lambda\) are modular units.  Along the
real path from \(\lambda=-1\) to \(\lambda=-1/2\), put

\[
A=\int_{-1}^{-1/2}d\log\lambda,
\qquad
B=\int_{-1}^{-1/2}d\log(1-\lambda).
\]

There is no branch crossing on this path, and direct evaluation gives

\[
A=-\log2,
\qquad
B=\log(3/4)=\log3-2\log2.
\]

Consequently

\[
\log2\log3=-AB+2A^2.
\]

By the shuffle identity this is the exact ordered length-two modular-unit
period

\[
-I(\alpha\beta)-I(\beta\alpha)+4I(\alpha\alpha),
\]

where \(\alpha=d\log\lambda\), \(\beta=d\log(1-\lambda)\), and all
iterated integrals use the same two algebraic endpoints.

## The local series

Parametrize the path by

\[
\lambda=-1+\frac t2,
\qquad 0\leq t\leq1.
\]

The two primitive functions are

\[
A(t)=\log(1-t/2),
\qquad
B(t)=\log(1-t/4),
\]

and

\[
F(t)=A(t)(2A(t)-B(t)),
\qquad F(1)=\log2\log3.
\]

Thus the artificial-cusp construction can again be applied to

\[
J_q(t)=\int_0^t\frac{F(s)-q}{1-s}\,ds.
\]

Under the hypothesis \(q=F(1)\in\mathbb Q\), its selected branch crosses
\(t=1\), while conjugate branches retain monodromy there.

## Exact complex and 2-adic scaling

The genuine singularities of \(F\) are \(2,4,\infty\).  Multiplication by
\(-4\) identifies

\[
\mathbb P^1\setminus\{-1,-1/2,\infty\}
\quad\hbox{with}\quad
\mathbb P^1\setminus\{4,2,\infty\}.
\]

Therefore the universal-cover conformal radius at the origin is exactly

\[
R_{X(2)}=4R_{\log},
\]

and its logarithm is

\[
L_{X(2)}=\log4+L_{\max}.
\]

On the arithmetic side,

\[
A(t)=-\sum_{n\geq1}\frac{t^n}{n2^n},
\qquad
B(t)=-\sum_{n\geq1}\frac{t^n}{n4^n}.
\]

The 2-adic radii are respectively \(1/2\) and \(1/4\).  Moreover
\(A(t)/t\) is a unit on the open 2-adic disk of radius \(1/4\), while
\(2A-B\) has radius exactly \(1/4\), because the \(B\) term has that
radius and \(2A\) has the larger radius \(1/2\).  Hence

\[
R_2(F)=\frac14.
\]

The modular-unit coordinate therefore forces the exponential denominator
base \(4\), exactly matching the factor-four gain in the complex cover.

## The odd-prime layers survive

Set

\[
L_1(z)=\log(1+z),
\qquad
L_2(z)=\log(1+2z).
\]

After \(t=-4z\), the target function becomes

\[
G(z)=2L_2(z)^2-L_1(z)L_2(z).
\]

Let \(c_n=[z^n]G\).  For every prime \(p\geq5\), only the two endpoint
summands can contain \(p\) in the denominator when \(n=p+1\).  Their
residue in \(p c_{p+1}\) is

\[
16-4=12\not\equiv0\pmod p
\]

except for the already excluded prime \(p=2,3\).  Thus

\[
v_p(c_{p+1})=-1.
\]

When \(n=2p\), the unique summand with a double \(p\)-denominator is the
middle term \(k=p\).  Its residue in \(p^2c_{2p}\) is

\[
8-2=6\not\equiv0\pmod p,
\]

so

\[
v_p(c_{2p})=-2
\qquad(p\geq5).
\]

The common denominator rate therefore contains the same two Chebyshev
layers as the direct logarithm model:

\[
\vartheta(N)+\vartheta(N/2)\sim\frac32N.
\]

The artificial integration can only add further cost.

## Exact comparison

Even before integration, the optimistic arithmetic rate is at least

\[
\log4+\frac32.
\]

The maximum analytic rate is

\[
\log4+L_{\max}.
\]

Their difference is exactly

\[
\frac32-L_{\max}
=0.0236640340263814\ldots .
\]

It is the identical deficit found in Note 337.

## Consequence

**THEOREM.**  The target \(\log2\log3\) has an exact ordered
length-two modular-unit realization on \(X(2)\), but its complex
factor-four improvement is exactly cancelled by its 2-adic factor-four
denominator loss.  The two odd-prime layers also survive unchanged.

**BARRIER.**  Merely recognizing the logarithms as modular-unit periods
does not improve the adelic inequality.  It is a coordinate
reorganization of the same Kummer depth-two obstruction.

**TARGET.**  Any higher-level modular construction must use genuinely
new semisimple action on the extension class.  Pulling this \(X(2)\)
packet to a finite modular cover cannot suffice, because the two forms
remain in the deck-invariant pullback of \(H^1(X(2))\).

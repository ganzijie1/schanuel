# The half-staircase is the toric parity semigroup

Status: this note proves the exact toric algebra behind the paired Ferrers
support and its weighted half-staircase.  It also proves that Hermite
transitions have the same initial module as multiplication by the degree-two
toric generator.  The remaining global statement is that the actual
finite-wall residual kernel retains exactly one copy of this parity module.

## 1. The coefficient-support semigroup

Use the genuine variables `t,w` and define

\[
 T=t,qquad X=tw,qquad Y=tw^2.                 \tag{1}
\]

They satisfy

\[
 X^2=TY.                                       \tag{2}
\]

Consider the homomorphism

\[
 \phi:k[T,X,Y]\longrightarrow k[t,w],
 \qquad(T,X,Y)\longmapsto(t,tw,tw^2).          \tag{3}
\]

### Proposition 1

\[
 \boxed{\ker\phi=(X^2-TY).}                    \tag{4}
\]

Indeed, division by the monic polynomial `X^2-TY` reduces every polynomial
uniquely to

\[
 F(T,Y)+XG(T,Y).                               \tag{5}
\]

The monomials in the first summand map to

\[
 T^aY^b\mapsto t^{a+b}w^{2b},                 \tag{6}
\]

while those in the second map to

\[
 XT^aY^b\mapsto t^{a+b+1}w^{2b+1}.            \tag{7}
\]

All exponent pairs in (6)--(7) are distinct.  Hence a reduced element in
the kernel is zero, proving (4).

Consequently the toric ring is a free parity module

\[
 \boxed{
 k[T,X,Y]/(X^2-TY)=k[T,Y]\oplus Xk[T,Y].}       \tag{8}
\]

There are no higher parity identifications hidden in the coefficient ring.

## 2. Ferrers support is the toric normal form

A monomial `t^q w^d` belongs to the image semigroup precisely when

\[
 q\ge\left\lceil{d\over2}\right\rceil.         \tag{9}
\]

For `d=2b` its unique normal form is

\[
 t^qw^{2b}=T^{q-b}Y^b,                          \tag{10}
\]

and for `d=2b+1` it is

\[
 t^qw^{2b+1}=XT^{q-b-1}Y^b.                    \tag{11}
\]

Thus the paired Ferrers staircase
`q>=ceil(d/2)` is exactly the exponent cone of the quadric (2), not an
empirical support pattern.

## 3. The weighted half-staircase

On the parity coefficient ring

\[
 A=k[T,Y],qquad \deg T=1,quad\deg Y=2,         \tag{12}
\]

the degree-`n-1` monomials are

\[
 T^{n-1-2j}Y^j,qquad0\le2j<n.                 \tag{13}

Hence

\[
 \dim A_{n-1}=\left\lceil{n\over2}\right\rceil, \tag{14}
\]

and the cumulative standard cells through shell `n` form

\[
 \mathcal H_n={(i,j):1\le i\le n, 0\le j<\lceil i/2\rceil\}. \tag{15}
\]

Its Hilbert series is

\[
 H_{A(-1)}(z)={z\over(1-z)(1-z^2)}.             \tag{16}
\]

This proves the weighted half-staircase as an exact standard-monomial
theorem.

## 4. Hermite transitions are torically monomial

The multiplier between adjacent Hermite blocks is

\[
 e^{tw^2}-1=e^Y-1=Y\,U(Y),
 \qquad U(Y)={e^Y-1\over Y},quad U(0)=1.        \tag{17}
\]

At every finite source wall, `U(Y)` is invertible: its inverse is obtained
by truncating the formal inverse power series.  Therefore multiplication by
`e^Y-1` has the same kernel, image, and associated initial map as
multiplication by `Y`.

In particular adjacent-`v` transitions preserve the two parity summands in
(8), advance the weighted degree by two, and form straight monomial strings.
There can be no cycle in a bounded string because every edge strictly raises
the `Y` exponent.  All Schreyer overlaps internal to this toric transition
reduce by the single monic relation `X^2-TY`.

## 5. Remaining global identification

Equations (8), (13), and (17) prove the algebra and exactness of the parity
support ring itself.  To finish `CVX(s)` one must still verify that, after
the chart/Pascal spine and all lower rows are quotiented, the actual endpoint
presentation leaves exactly one free `A(-1)` parity string rather than zero,
two copies, or an additional boundary torsion class.

Equivalently, the natural map

\[
 A(-1)_{\le n}\longrightarrow K_n/\mathcal T_n \tag{18}
\]

must be proved bijective.  Surjectivity is the assertion that every
cross-`v` endpoint reduces to the toric normal forms (13); injectivity is the
assertion that neither the lower radial wall nor the upper source wall kills
one of those normal forms.  The finite ledgers through `s=5` verify the
dimensions, but (18) remains the precise all-page wall-compatibility lemma.


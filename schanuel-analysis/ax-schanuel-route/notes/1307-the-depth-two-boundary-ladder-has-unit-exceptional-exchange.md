# The depth-two boundary ladder has a unit exceptional exchange

## 1. Boundary polynomials in the exact logarithmic gauge

Write a depth-two source polynomial as

\[
                         P(X,Y)=\sum_{p\ge0}X^pP_p(Y). \tag{1.1}
\]

In the gauge of Note 1306,

\[
                         R_2(X,Y)=a(Y)^2P(X,Y).  \tag{1.2}
\]

The two unpaired coefficient rows `p=0,1` are therefore

\[
                         a(Y)^2P_0(Y),\qquad a(Y)^2P_1(Y). \tag{1.3}
\]

At depth zero the gauge is the identity, while at depth one it is
multiplication by `a(Y)`. Hence the two comparison maps from the lower
faces to (1.3) are

\[
 \boxed{
 R_0\longmapsto a(Y)^2R_0,qquad
 R_1\longmapsto a(Y)R_1.}                       \tag{1.4}
\]

This is the coefficient-level form of the rational/FACE-1 correction
support found independently in Note 1297.

## 2. Both comparison maps are unit triangular

Since

\[
                         a(Y)=1-{Y\over2}+{Y^2\over3}-\cdots, \tag{2.1}
\]

multiplication by `a(Y)` or `a(Y)^2` on coefficients of degree `<N` is a
lower-triangular Toeplitz matrix with every diagonal entry equal to one.
Consequently (1.4) is an isomorphism on every finite jet prefix, with
determinant one.

The old row wedge is a total-degree lower set. Computing an output
coefficient of degree `k` in (1.4) uses only input degrees `<=k`, so no
coefficient outside the retained predecessor wedge is required. Thus the
unit-triangular comparison is compatible with the finite old-row cap, not
only with infinite formal series.

On the source side this comparison is performed after the rational and
FACE-1 normal forms have been constructed. Notes 1304--1305 prove that
those normal forms exist uniquely, so (1.4) supplies exactly the two
boundary rows needed before folding the FACE-2 interior.

## 3. The exceptional row is the depth-one diagonal unit

For the exceptional current coordinate `k=-1`, Note 1306 gives

\[
                         l=k+2=1.                \tag{3.1}
\]

Thus only the second boundary polynomial in (1.3) occurs. Under the
FACE-1 comparison it is multiplication by `a(Y)`. Its leading coefficient
is `a(0)=1`; after the fixed reflection and column-order convention, the
exceptional pivot is therefore

\[
                         \boxed{+1\text{ or }-1}. \tag{3.2}
\]

In particular it is independent of `s,L`, of the Pade level, and of the
specialization parameter `alpha`. It contributes no denominator and no
new height.

## 4. Consequence for FACE-2

Modulo the two unit boundary maps, the ordinary rows
`k=0,...,b-2` lie entirely in the folded interior `i,l>=2`. The FACE-2
extension determinant therefore factors as

\[
 (\pm1)\times
 \det(\text{interior symmetric/skew }a(T)^2\text{ boundary transfer}). \tag{4.1}
\]

The exceptional `k=-1` part and the finite boundary comparison are now
closed. The only remaining FACE-2 task is the interior determinant for
the Ferrers candidate prefix. Its source board, rather than the boundary
exchange, is where the square of the reciprocal logarithm must be
analyzed.

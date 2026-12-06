# The collinear persistent stratum has cubic constant at most log(18)/pi^2

## Persistent collinear layers

For any prime \(p\nmid6\), let

\[
 S_{p,k}=\{(i,j)\in[1,M]^2:p^k\mid2^i3^j-1\}.
\]

Choose a maximum matching in the level graph defined by these resonance
edges, as in Note 2386.  Call the chosen matching collinear when it has at
least three edges and all its exponent points lie on one affine lattice line.
Its
primitive unoriented direction can be written uniquely as

\[
 (u,v),\qquad u>0,\quad v\ne0,\quad\gcd(u,|v|)=1.
\]

Put (d=\max(u,|v|)) and (N=M-1).  A line of this direction inside the
(M\times M) box has at most

\[
 \left\lfloor\frac{N}{d}\right\rfloor+1
\]

points.  Hence its contribution after retaining the two longest Smith bars is
at most

\[
 L_d:=\max\left\{\left\lfloor\frac{N}{d}\right\rfloor-1,0\right\}.
\tag{2384.1}
\]

In particular, a collinear excess is possible only for (d\le N/2).

## Paying all levels of one direction once

If (v>0), two consecutive resonance points give

\[
 p^k\mid 2^u3^v-1,
\]

whereas for (v<0), after clearing the unit denominator,

\[
 p^k\mid 2^u-3^{|v|}.
\]

For a fixed primitive direction, the number of levels assigned to a prime
(p) is at most the (p)-adic valuation of the corresponding integer.
Therefore summing over all primes and all persistent levels of this direction
costs at most

\[
 L_d\log|2^u3^v-1|\le L_d,d\log6\qquad(v>0),
\tag{2384.2}
\]

or

\[
 L_d\log|2^u-3^{|v|}|\le L_d,d\log3\qquad(v<0).
\tag{2384.3}
\]

This argument remains valid if the direction changes as (k) increases:
levels are grouped by their actual primitive direction, and for each group
the number of charged levels cannot exceed the valuation available in its
one defining integer.

## Summing primitive directions

For (d\ge2), the number of primitive positive pairs ((u,w)) with
(1\le u,w\le d) and \(\max(u,w)=d\) is exactly (2\varphi(d)).  The
same count applies to the same-sign and opposite-sign direction families.
The exceptional shell (d=1) contributes only (O(M)).  From
(2384.1)--(2384.3), the entire collinear matching contribution satisfies

\[
 E_{\rm coll}(M)
 \le
 2\log18\sum_{d\le N/2}
 \varphi(d)d\left(\left\lfloor\frac Nd\right\rfloor-1\right)+O(M).
\tag{2384.4}
\]

Using \(\lfloor N/d\rfloor\le N/d\),

\[
 \sum_{d\le N/2}\varphi(d)d
 \left(\left\lfloor\frac Nd\right\rfloor-1\right)
 \le N\sum_{d\le N/2}\varphi(d)
     -\sum_{d\le N/2}d\varphi(d).
\]

Möbius inversion gives the standard estimates

\[
 \sum_{d\le x}\varphi(d)=\frac{3}{\pi^2}x^2+O(x\log x),
 \qquad
 \sum_{d\le x}d\varphi(d)=\frac{2}{\pi^2}x^3+O(x^2\log x).
\]

Taking (x=N/2) in (2384.4) yields the unconditional bound

\[
 \boxed{
 E_{\rm coll}(M)
 \le\left(\frac{\log18}{\pi^2}+o(1)\right)M^3.}
\tag{2384.5}
\]

Numerically,

\[
 \frac{\log18}{\pi^2}=0.292855\ldots
 <\frac{\log6}{3}=0.597253\ldots.
\]

Thus the collinear maximum-matching stratum is completely below the
available Cauchy deficit.  The sharper direct sum using the actual values in
(2384.2)--(2384.3) has experimental limiting constant about (0.187), but
that improvement is not needed for (2384.5).

## Sharp direction-sum constant

The sharper constant can in fact be proved.  Put
\(a=\log2\), \(b=\log3\), and scale \(u=Nx,v=Ny\).  Primitive lattice
points have density \(6/\pi^2\).  The exact excess factor converges to

\[
 L(x,y)=\left\lfloor\frac1{\max(x,y)}\right\rfloor-1
\]

on \(0<\max(x,y)\le1/2\), while the two sign families have the homogeneous
weight

\[
 F(x,y)=ax+by+\max(ax,by).
\]

On the square annulus

\[
 \frac1{m+1}<\max(x,y)\le\frac1m
\]

the factor \(L\) equals \(m-1\).  Since \(F\) is homogeneous of degree one,
the annular integral is

\[
 (m-1)\left(\frac1{m^3}-\frac1{(m+1)^3}\right)
 \int_{[0,1]^2}F(x,y)\,dx\,dy.
\]

The scalar series telescopes:

\[
 \sum_{m=2}^{\infty}(m-1)
 \left(\frac1{m^3}-\frac1{(m+1)^3}\right)
 =\sum_{m=2}^{\infty}\frac1{m^3}
 =\zeta(3)-1.
\]

Because \(a<b\), splitting the unit square along \(by=ax\) gives

\[
 \int_{[0,1]^2}F(x,y)\,dx\,dy
 =\frac a2+b+\frac{a^2}{6b}.
\]

Möbius inversion (or primitive-point equidistribution, with a truncation at
the origin) therefore yields the sharper unconditional asymptotic

\[
 \boxed{
 E_{\rm coll}(M)\le
 \left(C_{\rm coll}+o(1)\right)M^3,}
\tag{2384.6}
\]

where

\[
 C_{\rm coll}
 =\frac6{\pi^2}(\zeta(3)-1)
 \left(\frac{\log2}{2}+\log3+
       \frac{(\log2)^2}{6\log3}\right)
 =0.1864739051\ldots.
\tag{2384.7}
\]

Unlike the earlier \(0.292855\ldots\) estimate, (2384.7) uses the actual
same-sign and opposite-sign heights and the exact number of points that fit
on a direction.

## Remaining arithmetic strata

Together with Note 2386 this closes the collinear part at every prime
\(p\nmid6\).  What remains is:

1. the non-collinear codimension-two torsion components, where repeated BCZ
   charging must be compressed globally.

The sharp bound (2384.6) leaves, after also paying the collision budget of
Note 2386, an asymptotic non-collinear budget of

\[
 \frac{\log6}{6}-C_{\rm coll}=0.1121526730\ldots.
\]

Thus it is enough to prove
\[
 E_{\rm nc}(M)\le(0.11215+o(1))M^3;
\]
the stronger \(o(M^3)\) statement is no longer necessary.

# Raywise Newton lifting removes equal-slope multiplicity

## 1. Scale-lower node packets

Let (mathcal N_K) be the lexicographically first (K) points of the
integer box ({0,\ldots,B-1}^2).  If

\[
                         d(a,b)\in\mathcal N_K,
\]

where (a,b\ge0), (gcd(a,b)=1), and (d\ge1), then every
(d'(a,b)), (1\le d'<d), is also in (mathcal N_K).  Indeed either its
first coordinate is smaller, or (a=0) and its second coordinate is
smaller.  Thus every rational ray meets (mathcal N_K) in an initial scale
packet.

## 2. Exact Newton transform on one ray

Put

\[
                         Z=x(ay+b/y).
\]

The node at scale (d) contributes (e^{dZ}).  On scales
(d=1,\ldots,m), the integral forward-difference transform replaces these
columns by

\[
                         e^Z(e^Z-1)^h,
 \qquad                  0\le h<m.                \tag{2.1}
\]

The transform is lower unitriangular.  Differentiating
((e^Z-1)^{h+1}), or using the exponential generating function for
Stirling numbers, gives

\[
 e^Z(e^Z-1)^h
 =\sum_{D\ge h}{h!S(D+1,h+1)\over D!}Z^D.        \tag{2.2}
\]

Every displayed coefficient is positive.  In particular the first
coefficient, at (D=h), is one, so distinct scales on one ray acquire
distinct first orders and can never cancel indefinitely.

## 3. Inclusion of the top amplitude

For the top face ((i,j)=(L,L)), multiplication by
((1+x)^{2L}) gives the exact radial coefficient

\[
 [x^q](1+x)^{2L}e^Z(e^Z-1)^h
 =\sum_{k=0}^{2L}{2L\choose k}
 {h!S(q-k+1,h+1)\over(q-k)!}
 (ay+b/y)^{q-k},                                  \tag{3.1}
\]

where terms with (q-k<h) vanish.  Expanding the binary form gives only
nonnegative coefficients:

\[
 (ay+b/y)^D
 =\sum_{p=0}^D{D\choose p}a^p b^{D-p}y^{2p-D}.  \tag{3.2}
\]

Hence equal-slope scale multiplicity is controlled by the composition of
three sign-coherent kernels: Pascal, Stirling, and the Bernstein/binomial
kernel.  This is the precise multilevel lifting mechanism requested for
repeated slopes.

## 4. Relation to the lex-Newton route

After (2.1), columns are indexed by primitive slopes and levels
(h=0,\ldots,m_{a,b}-1).  Distinct positive slopes are separated by the
confluent generalized Vandermonde of the rational normal curve; its minors
are Vandermonde factors times Schur polynomials and have a fixed sign in
slope order.  Axis slopes are limiting FACE blocks.

The ray decomposition gives a sign-controlled rational-curve route to the
terminal determinant.  Note 1338 supplies a shorter Cartesian alternative:
on the lex node prefix the tensor Newton evaluation matrix is unit
triangular, so it suffices to prove NEWTON PREFIX QUOTIENT.  Thus a separate
cross-ray Schur theorem is not logically necessary if NPQ is established.
The present lemma remains useful for understanding repeated slopes and for
any column ordering adapted to rational rays rather than Cartesian fibres.

# Resonance triangles convert two-dimensional overlap into a BCZ gcd

## Exact three-point lemma

Fix (q\ge2).  Suppose three grid points ((i_r,j_r)), (r=0,1,2),
satisfy

\[
 2^{i_r}3^{j_r}\equiv1\pmod q.
\]

Put

\[
 (u,v)=(i_1-i_0,j_1-j_0),\quad
 (s,t)=(i_2-i_0,j_2-j_0),\quad D=ut-vs.
\]

Taking ratios gives (2^u3^v\equiv2^s3^t\equiv1\pmod q).
Eliminating (3), and then (2), proves

\[
 2^D\equiv3^D\equiv1\pmod q.
\tag{2378.1}
\]

Consequently, if (D\ne0),

\[
 q\mid \gcd(2^{|D|}-1,3^{|D|}-1).
\tag{2378.2}
\]

For points in the (M\times M) exponent box, (|D|\le M^2).

## Why a triangulation is the right bookkeeping object

If a non-collinear resonance set has (r) points, a triangulation has
approximately (r-2) triangles, exactly the number of Smith directions left
after the largest two directions have been retained.  More importantly, the
sum of the normalized areas (|D|) of the triangles is the normalized area of
their convex hull, hence at most (2M^2).  This replaces the disastrous bound
``number of triples times (M^2)'' by a single (O(M^2)) area budget.

Bugeaud--Corvaja--Zannier prove that for multiplicatively independent fixed
integers (a,b>1), for every \(\varepsilon>0\),

\[
 \log\gcd(a^n-1,b^n-1)\le\varepsilon n
\]

for all sufficiently large (n).  Applied with (a=2,b=3,n=|D|), (2378.2)
therefore makes the total non-collinear cost of one *coherently charged* layer
subquadratic in the box size.  The source is Bugeaud--Corvaja--Zannier,
Math. Z. 243 (2003), 79--84, DOI
<https://doi.org/10.1007/s00209-002-0449-z>.

## The multilevel issue

The bottom Smith length is

\[
 v_p(d_1\cdots d_{M-2})
   =\sum_{k\ge1}\max\{c_{p,k}-2,0\},
\tag{2378.3}
\]

where (c_{p,k}=\#\{i:v_p(d_i)\ge k\}).  Applying an unrelated
triangulation at every (k) would repeatedly spend the same gcd valuation and
is invalid.  What is needed is a nested or persistent triangulation of the
resonance filtration.  A triangle that survives through levels
(1,\ldots,h) may then be charged once to the (p^h)-divisibility in
(2378.2).  This is the precise arithmetic version of the multilevel
theta-lift bookkeeping: persistence, rather than a level-by-level union bound,
is what passes through multiplicity.

There is also a separate zero-area stratum.  Collinear resonance points have
(D=0), so (2378.2) says nothing.  Along a primitive direction ((u,v)) they
instead satisfy

\[
 2^u3^v\equiv1\pmod {p^k}.
\]

Their multiplicity is limited by the length of that primitive direction in
the exponent box, but a global cubic estimate for all such persistent lines
still has to be proved.

## Exact remaining arithmetic proposition

To close the arithmetic side it is enough to prove a persistent decomposition
of (2378.3) into:

1. non-collinear triangle bars whose total BCZ area charge is (o(M^3)); and
2. collinear bars with total logarithmic charge (<((\log6)/3-o(1))M^3).

Together with Notes 2371--2376 this yields

\[
 \log(d_{M-1}d_M)>(\log6/6+o(1))M^3,

\]

the strict inequality required to beat the one-copy two-column Cauchy
deficit.  The three-point lemma is proved; the persistent decomposition and
the collinear estimate remain open.

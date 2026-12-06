# The boundary and collinear budgets fit with a small strict margin

## Prime-to-base Vandermonde indices

For (a\ge2), define

\[
 D_a(M)=\prod_{1\le i<j\le M}\frac{a^j-a^i}{a^i}
       =\prod_{d=1}^{M-1}(a^d-1)^{M-d}.
\tag{2385.1}
\]

This is the part of the evaluation-Vandermonde index supported away from the
base (a).  Since

\[
 \log(a^d-1)=d\log a+O(a^{-d}),
\]

one obtains

\[
 \log D_a(M)
 =\log a\sum_{d=1}^{M-1}d(M-d)+O(M)
 =\frac{\log a}{6}(M^3-M)+O(M).
\tag{2385.2}
\]

Thus the two collision-normalization budgets have total cubic constant

\[
 \frac{\log2}{6}+\frac{\log3}{6}
 =\frac{\log6}{6}=0.298626\ldots.
\tag{2385.3}
\]

## Why the boundary cannot be charged in isolation

The tempting pointwise inequality

\[
 v_p(B_M)\le v_p(D_2(M)D_3(M))
\tag{2385.4}
\]

for every small-order prime is false.  For example, exact computation at
(M=24,p=5) gives

\[
 v_5(B_{24})=148,qquad
 v_5(D_2(24)D_3(24))=128.
\]

The excess is not evidence that the normalization budget has the wrong
scale.  At a small-order prime, collision multiplicity and collinear
persistence occur simultaneously.  The latter is already paid by the
one-dimensional direction integers in Note 2384.  Charging all of
(v_p(B_M)) once to the boundary and again to the collinear stratum double
counts the same bars.

## Correct combined target

The required local comparison should be formulated after passing from the
two non-etale power-node orders to their split normalizations.  Its global
form is

\[
 \log B_M\le
 \log D_2(M)+\log D_3(M)
 +E_{\rm coll}(M)+E_{\rm nc}(M)+o(M^3),
\tag{2385.5}
\]

where (E_{\rm coll}) is the persistent collinear contribution already
bounded in Note 2384 and (E_{\rm nc}) is the remaining non-collinear
contribution on the etale normalization.

Note 2386 proves (2385.5) without a factor two by comparing the bottom Smith
length first with individual cell bars and then splitting each level graph
into collision edges and a maximum matching.  The false inequality (2385.4)
explains why the matching term must remain present during that comparison.

## Strict constant balance

Combining (2385.3) with the first, coarse bound of Note 2384 gives

\[
 \frac{\log6}{6}+\frac{\log18}{\pi^2}
 =0.591482\ldots
 <\frac{\log6}{3}=0.597253\ldots.
\tag{2385.6}
\]

The corresponding strict remaining margin is

\[
 \frac{\log6}{6}-\frac{\log18}{\pi^2}
 =0.005770\ldots.
\tag{2385.7}
\]

The sharper direction sum proved later in Note 2384 replaces the collinear
constant by \(C_{\rm coll}=0.1864739051\ldots\), and hence leaves

\[
 \frac{\log6}{6}-C_{\rm coll}
 =0.1121526730\ldots
\tag{2385.8}
\]

for the non-collinear stratum.  Consequently, the two-column arithmetic
estimate follows from:

1. the normalization/Fitting inequality (2385.5), now proved in Note 2386;
2. the quantitative estimate
   \(E_{\rm nc}(M)<(0.11215+o(1))M^3\).

The sharper margin permits a positive-constant estimate, although a global
BCZ/interpolation determinant is still required because an unweighted union
over all triangles grows much too quickly.

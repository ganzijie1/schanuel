# Vandermonde energy saturates the filtered endpoint

## 1. Purpose

Note 315 identifies a possible endpoint opening: choose a full-rank minor
of minimum arithmetic column weight and save a positive proportion of the
baseline denominator cost.  This note computes the complete intrinsic
curve model.  The saving in column weights is exactly balanced by the
Vandermonde separation cost of the approximation centers.

Thus a filtered rank profile alone is insufficient.  Any surviving gain
must be a genuinely non-Vandermonde arithmetic divisibility attached to
the logarithmic normal jets.

## 2. The rational-curve model

Let

\[
r_i=\frac{p_i}{q_i}\in\mathbb Q(i),
\qquad 1\le i\le K,
\]

be distinct Gaussian rational points.  Evaluate the complete polynomial
system \(1,t,\ldots,t^{K-1}\) at these points.  Its determinant is

\[
\Delta=\det(r_i^j)_{\substack{1\le i\le K\\0\le j<K}}
=\prod_{1\le i<j\le K}(r_j-r_i).
\]

After multiplying row \(i\) by \(q_i^{K-1}\), the determinant becomes a
nonzero Gaussian integer.  Hence

\[
\log|\Delta|
\ge
-(K-1)\sum_{i=1}^K\log|q_i|.
\]

The same cost follows pairwise from

\[
|r_i-r_j|
=\frac{|p_iq_j-p_jq_i|}{|q_iq_j|}
\ge\frac1{|q_iq_j|}.
\]

Each \(\log|q_i|\) occurs in exactly \(K-1\) pairs.

## 3. Critical approximation gives equality of scales

First suppose a fixed number of denominators are comparable,
\(|q_i|\asymp Q\), and every center satisfies the critical Dirichlet
estimate

\[
|r_i-\theta|\ll Q^{-2}.
\]

Then

\[
|r_i-r_j|
\le |r_i-\theta|+|r_j-\theta|
\ll Q^{-2},
\]

and therefore

\[
\log|\Delta|
\le
-K(K-1)\log Q+O(K^2).
\]

The arithmetic lower bound has exactly the same leading term:

\[
-(K-1)\sum_i\log|q_i|
=-K(K-1)\log Q+O(K^2).
\]

There is no strict determinant margin.  This is the elementary local model
of the incompatibility in Lemma 1 of note 315.

The noncomparable case is no better.  If \(|q_j|\ge|q_i|\), then

\[
|r_i-r_j|
\ll |q_i|^{-2}+|q_j|^{-2}
\ll |q_i|^{-2},
\]

whereas arithmetic separation gives

\[
|r_i-r_j|\ge(|q_iq_j|)^{-1}.
\]

The analytic upper bound is at least as strong as the arithmetic scale only
when the denominators are comparable; otherwise it supplies less saving.
Moreover, points with \(|q_i|\asymp Q\) are separated by
\(\gg Q^{-2}\), so a disk of radius \(O(Q^{-2})\) contains only boundedly
many of them.  Hence one cannot obtain an unbounded new gain by packing
many comparable critical approximants into the same local determinant.

## 4. Confluent jets do not change the balance

Give center \(r_i\) a jet multiplicity \(T_i\).  The confluent Vandermonde
determinant, with divided derivatives, is

\[
\Delta_{\mathrm{conf}}
=u\prod_{i<j}(r_j-r_i)^{T_iT_j},
\]

where \(u\) is a fixed nonzero product of factorial units according to the
chosen integral normalization.

The denominator contribution of \(q_i\) is

\[
T_i\sum_{j\ne i}T_j\log|q_i|,
\]

and the analytic collision exponent contains the same pair weights
\(T_iT_j\).  At exponent two the pairwise upper and lower scales again
coincide.  Increasing jet multiplicity only multiplies both sides by the
same quadratic energy.

## 5. Transfer to a smooth algebraic curve

Let \(C/\overline{\mathbb Q}\) be smooth near the selected generic point
\(y\), and choose an algebraic local parameter \(t\).  For a base-point-
free linear series \(s_1,\ldots,s_M\), the multicenter jet determinant has
the local factorization

\[
\Delta_C
=U(r_1,\ldots,r_K)
\prod_{i<j}(t(r_j)-t(r_i))^{T_iT_j},
\]

where \(U\) is the appropriate Wronskian/jet-bundle factor.

At the generic point, a nonzero algebraic Wronskian is a local unit.
Its value and inverse remain bounded on a sufficiently small complex
neighborhood.  It contributes no growing archimedean gain.  Globally its
divisor contributes an additional arithmetic height cost; it cannot
improve the endpoint balance.  If the Wronskian vanishes identically, the
linear series does not give the required generic full rank.

Thus the complete intrinsic curve determinant is locally the confluent
Vandermonde model times a unit.  Riemann--Roch/Hilbert rank growth changes
the organization of the columns but not the leading pairwise energy.

## 6. Relation to the filtered-matroid identity

For \(K\) simple evaluations on \(\mathbb P^1\), the denominator-weight
rank profile is

\[
r(k)=\min(k+1,K).
\]

The minimum basis has weights \(0,1,\ldots,K-1\), giving the apparent
column saving

\[
\sum_{j=0}^{K-1}j=\frac{K(K-1)}2.
\]

But the analytic determinant contains exactly \(\binom K2\) center
differences.  At Dirichlet exponent two, each difference costs two
logarithmic denominator units, recovering \(K(K-1)\log Q\).  The filtered
column average and the collision energy are two descriptions of the same
Vandermonde determinant, not independent savings.

## 7. Consequence for the cylinder

**THEOREM (intrinsic endpoint saturation).**  Complete intrinsic
evaluation and confluent-jet determinants on a fixed smooth algebraic
curve have no positive-proportion surplus at the Dirichlet exponent two.
Their filtered arithmetic cost and analytic collision gain share the same
leading Vandermonde energy.

**BARRIER.**  The filtered-minor target of note 315 cannot be achieved from
the ordinary curve Hilbert function or intrinsic jet separation alone.
The positive coefficient saving must survive after the universal
Vandermonde factor is removed.

**TARGET (normal-jet residual determinant).**  Factor the exact
rank-three logarithmic/radial cylinder determinant as

\[
\Delta_{\mathrm{cyl}}
=\Delta_{\mathrm{conf}}\Delta_{\mathrm{normal}}.
\]

Prove that the residual normal factor has either:

1. additional finite-place divisibility not charged by its denominator;
2. a strictly smaller denominator-weight slope than its archimedean
   collision slope; or
3. smallness at a second conjugate place.

Notes 301 and 313 show why intrinsic Wronskians and fixed punctured
extensions do not supply such a factor.  The remaining endpoint question
is specifically about the arithmetic determinant line of the two
logarithmic normal directions.

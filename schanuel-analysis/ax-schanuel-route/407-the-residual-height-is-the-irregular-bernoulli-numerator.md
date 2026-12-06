# The residual entry height is the irregular Bernoulli numerator

## Exact all-weight reduction formula

Let \(k=6m\), and retain the notation

\[
 b_m=\frac{G_k(-1/2)}{N_k},\qquad
 c_m=(2^k-1)b_m.
\]

Write the Bernoulli number in lowest terms as

\[
 B_k=\frac{A_k}{D_k},\qquad A_k\in\mathbb Z,\quad D_k>0,
\]

and put

\[
 S_k=2^{k/2}G_k(-1/2)\in\mathbb Z.
\]

### THEOREM 1.1

For every \(k=6m\ge6\),

\[
 \boxed{
 \operatorname{den}(c_m)
 =2^{k/2}\frac{A'_k}{\gcd(A'_k,S_k)},
 \qquad
 A'_k=\frac{|A_k|}{\gcd(|A_k|,m)}.}                       \tag{1.1}
\]

In particular,

\[
 \operatorname{den}(c_m)mid
 2^{k/2}\frac{|\operatorname{num}B_k|}
 {\gcd(|\operatorname{num}B_k|,m)}.                       \tag{1.2}
\]

### Proof

Let

\[
 g_k=\gcd((2^k-1)A_k,2kD_k).
\]

The content formula of Note 403 gives

\[
 N_k=\frac{(2^k-1)|A_k|}{g_k}.
\]

Hence the restored value is exactly

\[
 c_m=(2^k-1)\frac{G_k(-1/2)}{N_k}
 =\pm\frac{S_kg_k}{2^{k/2}|A_k|}.                         \tag{1.3}
\]

For even \(k\), von Staudt--Clausen puts both \(2\) and \(3\) in \(D_k\),
so \(A_k\) is coprime to \(6D_k\).  Since \(k=6m\),

\[
 \gcd(A_k,g_k)=\gcd(A_k,k)=\gcd(A_k,m).                  \tag{1.4}
\]

Writing \(|A_k|=hA'_k\), \(g_k=hg'_k\), with
\(h=\gcd(|A_k|,m)\), gives \(\gcd(A'_k,g'_k)=1\).  The odd
part of the reduced denominator in (1.3) is therefore
\(A'_k/\gcd(A'_k,S_k)\).

Finally, \(S_k\) is odd.  Indeed, after multiplying the degree-\(k/2\)
integral theta polynomial by \(2^{k/2}\) and evaluating at \(-1/2\), only
its terminal coefficient survives modulo two; Note 374 identifies that
coefficient with \(\pm N_k\), which is odd.  Also \(g_k\) is odd because
\((2^k-1)A_k\) is odd.  Thus no power of two cancels in (1.3), proving
(1.1). \(\square\)

## The finite coprimality phenomenon

Exact reduction at every weight \(6\le k\le300\) additionally gives

\[
 \boxed{
 \operatorname{den}(c_m)
 =2^{k/2}\frac{|\operatorname{num}B_k|}
 {\gcd(|\operatorname{num}B_k|,m)}.}
\]

because \(\gcd(A'_k,S_k)=1\) throughout that range.  This is verified by
`check-euler-restored-entry-denominators.py`; its default
quick range is 114, while setting `SCHANUEL_MAX_WEIGHT=300` performs the extended
audit.  The denominator reduction (1.1) is a theorem; only the all-weight
coprimality \(\gcd(A'_k,S_k)=1\) remains a TARGET.

The power \(2^{k/2}\) is the affine cost of evaluating a degree-\(k/2\) theta
polynomial at \(\lambda=-1/2\).  More importantly, after restoring the
\(2\)-Euler factor, the entire odd denominator is the Bernoulli numerator,
apart from the explicit factor shared with \(m\).

The observed simplified formula includes the coprimality of the primitive
target Eisenstein numerator with \(\operatorname{num}B_k\).  At an irregular
prime this is a genuine nonvanishing assertion for the mod-p Eisenstein cusp
reduction at \(\lambda=-1/2\); it is not a formal consequence of
von Staudt--Clausen or of the q-expansion principle.

If this coprimality eventually fails, the corrected denominator becomes
smaller.  Such a failure is therefore favorable for the desired Smith
cancellation, not an obstruction to the route.

## Consequence for the Smith problem

The large denominator in Note 406 is therefore not caused by the
von Staudt--Clausen primes.  Those control Bernoulli denominators and have
already been removed by the global theta normalization.  The remaining large
primes are the numerator primes of \(B_{6m}\), including irregular primes.

Thus ordinary Kummer congruences at primes satisfying \(p-1\mid6m\) do not by
themselves control the residual height: a prime may divide
\(\operatorname{num}B_{6m}\) while its collision period exceeds the Hankel
block.  This explains why the small-prime coefficient \(4\) and the raw
denominator logs in Note 406 live on different scales.

## Required diagonal Smith quotient

Define

\[
 D_m=\frac{|\operatorname{num}B_{6m}|}
 {\gcd(|\operatorname{num}B_{6m}|,m)}.
\]

After harmless powers of two, the corrected Hankel matrix has entries with
denominator \(D_{i+j+1}\).  The next arithmetic object is therefore the
fractional Hankel lattice

\[
 \mathcal L_n=(D_{i+j+1}^{-1})_{0\le i,j<n},
\]

together with the numerator matrix supplied by the theta evaluations.  What is
needed is not a bound on \(\prod D_m\), which is far too large, but a Smith
comparison proving that almost all of this diagonal Bernoulli height occurs
simultaneously in the numerator determinant.

A usable statement would be an exact or asymptotic factorization

\[
 K_n=\frac{S_n}{T_n}\,R_n,

\]

where \(S_n/T_n\) is a canonical Bernoulli Smith cofactor containing the common
large height, while the residual rational number \(R_n\) has denominator
\(\exp(O(n^2))\).  Only \(R_n\) should be compared with the Kummer coefficient
\(4\) and the spectral coefficient \(3\).

## Relation to multilevel theta lifting

The theta/Hasse double-difference lemma remains useful: it predicts the Smith
divisibility of the residual numerator once the diagonal Bernoulli lattice has
been isolated.  But it cannot replace that isolation.  The route has therefore
split cleanly into two independent tasks:

1. an all-prime Smith factorization for the reciprocal Bernoulli numerator
   lattice \(D_m^{-1}\);
2. signed checkerboard noncancellation for the corresponding spectral minor.

This is the precise arithmetic form of the “越过重数” requirement: theta
lifting supplies enough local multiplicity, while the Bernoulli Smith quotient
must show that this multiplicity survives the global rational normalization.

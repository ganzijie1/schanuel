# Distinct resonance primes numerically exceed the Cauchy deficit

Each nondegenerate prime divisor of
\[
 R_{mn}=2^m3^n-1                                    \tag{1}
\]
supports the resonant Legendre edge of Note 2347 and, after the confluent
order lift, the extra mixed Smith invariant of Note 2355.

Let `P_M` be the set of distinct primes dividing at least one `R_mn` with
`1<=m,n<=M`, excluding the degenerate cases where either `2^m` or `3^n` is
`+1` or `-1` modulo the prime.  Define the conservative mixed-jet supply
\[
 G(M)=\sum_{p\in P_M}\log p.                        \tag{2}
\]
Every prime is counted only once, regardless of multiplicity or the number
of resonant vertices.

## 1. Exact finite scan

Factoring every entry through `M=18` gives normalized values
\[
\begin{array}{c|ccccc}
M&6&8&10&12&18\\ \hline
G(M)/M^3&0.646&0.662&0.651&0.638&0.640.
\end{array}                                        \tag{3}
\]
The geometric deficit from Note 2348 is
\[
 {\log6\over6}=0.298626\ldots .                     \tag{4}
\]
Thus the observed distinct-prime supply is about `2.1--2.2` times the amount
needed to cross the bare Cauchy deficit.

This is the first energy ledger in the current route with the correct sign
and a substantial numerical margin.

## 2. What remains unproved

The scan is not an asymptotic theorem.  To use (3), one would need a lower
bound of the form
\[
 \log\operatorname{rad}_{\rm nd}
 \prod_{m,n\le M}(2^m3^n-1)
 \ge (\log6/6+\epsilon)M^3                         \tag{5}
\]
for some fixed `epsilon>0`, or an equivalent Fitting statement that counts
independent resonance cosets with multiplicity.

A bound as strong as (5) for a two-parameter exponential product is not a
routine consequence of Zsigmondy: one new prime of polynomial size per cell
would give only `O(M^2 log M)`.  Treating the numerical radical density as a
theorem would therefore hide a new number-theoretic conjecture.

## 3. Two possible ways forward

1. **Fitting multiplicity route.** Show that distinct resonance cosets for
   the same prime give independent mixed-jet summands.  Then the full
   prime-power divisor information of the product, whose logarithm is
   asymptotic to `(log 6)M^3/2`, may be usable without a radical theorem.

2. **Primitive-divisor route.** Prove a genuinely two-dimensional lower
   bound such as (5), perhaps by grouping cyclotomic factors according to
   the lattice of relations between `2` and `3`.

The first option is closer to the Hermite--Fitting program and should be
tested next: compute the number of independent confluent cocircuits for each
prime in a finite exponent box, rather than counting that prime only once.

Checker/scanner: `tools/scan-note2356-resonance-radical-energy.py`.

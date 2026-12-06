# Simple Iwasawa zeros still allow cubic Hankel loss

> **Arithmetic qualification (Note 469).**  This theorem is an abstract
> Iwasawa-power-series countermodel.  Genuine Kubota--Leopoldt values at
> integral weights are rational Bernoulli samples whose global height
> excludes the one-fixed-prime `Omega(n^3)` spike constructed here.  The
> example still proves that `mu=0` plus simplicity alone is insufficient;
> it is not a counterexample to the stronger arithmetic input.

## Status

`THEOREM` for an explicit one-branch p-adic model with `mu=0`, one simple
zero, and a subsequence of actual Hankel determinants having
`Omega(n^3)` negative valuation.  `BARRIER` for deriving an aggregate
`O(n^2)` Fitting deficit from Ferrero--Washington plus simple zeros.

## 1. The model branch

Fix an odd prime `p`, choose `chi in Z_p`, and put

\[
 T_\chi=(1+p)^\chi-1,
 \qquad
 G(T)=T-T_\chi.
\]

Then `G in Z_p[[T]]`, its linear coefficient is a unit, its Iwasawa
`mu`-invariant is zero, and it has exactly one simple zero.  At an integer
weight `s`,

\[
 v_p\bigl(G((1+p)^s-1)\bigr)=1+v_p(s-\chi).
\]

Thus neither `mu=0` nor simplicity bounds proximity of the zero to the
sampled weights.

## 2. A p-adic Liouville zero

Choose integers recursively by

\[
 \chi=\sum_{j\ge1}p^{D_j},
 \qquad
 m_k=\sum_{j=1}^kp^{D_j},
 \qquad
 D_{k+1}\ge m_k^2,
\]

and set `n_k=m_k+1`.  Then

\[
 v_p(m_k-\chi)=D_{k+1}\ge(n_k-1)^2.
\]

For every other integer `0 <= s <= 2n_k-2`,

\[
 v_p(s-\chi)=v_p(s-m_k)\le\log_p(2n_k).
\]

## 3. The actual determinant, not only a tropical bound

Consider

\[
 A^{(n)}_{ij}
 =\frac1{G((1+p)^{i+j}-1)},
 \qquad0\le i,j<n.
\]

For `n=n_k`, the reverse permutation selects the central antidiagonal
`i+j=m_k` in all `n` rows.  It is the unique permutation with this
property; every other permutation misses at least two central entries.
Because the central depth is quadratic while every other depth is only
logarithmic, the reverse-permutation term is the unique term of minimum
p-adic valuation.  It cannot cancel.  Therefore

\[
 v_p(\det A^{(n_k)})
 =-n_k(1+D_{k+1})
 \le-c n_k^3
\]

along an infinite subsequence.

This is the valuation of the actual square Fitting determinant.  One
prime and one simple branch already overwhelm the `O(n^2)` row--column
Kummer gain.

## 4. Literature boundary

Closed Bernoulli Hankel formulas exist for the consecutive raw moments;
for example,

\[
 \det(B_{i+j})_{0\le i,j<n}
 =(-1)^{\binom n2}
 \prod_{i=1}^{n-1}\frac{i!^6}{(2i)!(2i+1)!}.
\]

They do not apply to the progression `B_{K+6r}`, Bernoulli normalization,
or reciprocals of different p-adic-zeta branches.  Standard Iwasawa
theory supplies no large-sieve or zero-density estimate controlling the
distance of those zeros from integer weights.

`CUBIC-LOSS BARRIER.`  An aggregate relative-Fitting estimate of
`O(n^2)` cannot follow from `mu=0` and simple zeros alone.  It needs a new
uniform p-adic Diophantine separation theorem, a genuine cross-prime and
cross-branch average bound, or a sufficiently wide reservoir which avoids
the exceptional samples.

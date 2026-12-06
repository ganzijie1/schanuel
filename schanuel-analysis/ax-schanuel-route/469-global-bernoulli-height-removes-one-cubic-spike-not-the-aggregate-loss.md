# Global Bernoulli height removes one cubic spike, not the aggregate loss

## Status

`THEOREM` for the rational Liouville bound, Bernoulli-height asymptotic,
and the resulting single-spike coefficient eight.  `BARRIER` for deriving
the aggregate quadratic relative-Fitting estimate from global height
alone.  This note narrows, but does not invalidate, the abstract model of
Note 466.

## 1. Rational samples constrain a genuine branch

For a reduced rational number `x=A/B`,

\[
 v_p(x)>0\Longrightarrow v_p(x)\log p\le\log|A|,
\]

and the sum over all positive valuations equals `log|A|`.  On a
nonsingular Kubota--Leopoldt branch,

\[
 v_p(F_{p,\beta}(s))=1+v_p(s-\chi_{p,\beta}).
\]

At integral weights, `F` is a p-unit multiple of a rational Bernoulli
value.  Hence

\[
 v_p(s-\chi_{p,\beta})
 \le\frac{\log|\operatorname{num}F_{p,\beta}(s)|}{\log p}-1.
\]

This uses the rational sample itself and does not require the p-adic zero
to be algebraic.

## 2. Optimal Bernoulli height scale

Write `B_k=A_k/D_k`.  Von Staudt--Clausen and Euler--Stirling give

\[
 \log|A_k|
 =k\log k-(1+\log(2\pi))k+o(k),
\]

while reducing `B_k/k` changes only lower-order terms.  For the
Euler-restored primitive content of Note 403,

\[
 N_k=\left|\operatorname{num}
 \frac{(2^k-1)B_k}{2k}\right|,
\]

and exactly

\[
 \log N_k=k\log k-(1+\log\pi)k+O(\log k).
\]

For the actually reduced normalized theta entry, the cancellation in
Note 407 removes the duplicated Euler charge and returns the leading
height to the raw Bernoulli-numerator scale.  Both versions have the same
`k log k` coefficient.

## 3. A real single spike has coefficient eight

At minimal depth, the weight window begins at `K=2n+O(1)`.  The central
antidiagonal has weight

\[
 k_*=K+6(n-1)=8n+O(1)
\]

and length `n`.  Therefore any genuine central branch spike satisfies

\[
 n,d_p\log p\le8n^2\log n+O(n^2).
\]

More precisely, for the unreduced restored content,

\[
 n\log N_{k_*}
 =8n^2\log n
 +8\left(\log\frac8\pi-1\right)n^2
 +O(n\log n),
\]

while actual Bernoulli reduction changes the quadratic constant to

\[
 8\left(\log\frac4\pi-1\right)n^2.
\]

For an antidiagonal indexed by `r=xn`, its leading coefficient is

\[
 (2+6x)\min(x,2-x)\le8,
\]

with equality only at the center.

Thus the arbitrary p-adic Liouville zero in Note 466 cannot model one
fixed genuine Kubota--Leopoldt branch at infinitely many growing weights:
the rational Bernoulli samples exclude its `Omega(n^3)` central depth.

## 4. Why aggregate height is still cubic

Let

\[
 \ell_r=\min(r+1,2n-1-r,n)
\]

be the antidiagonal length.  The global tropical denominator only has the
height bound

\[
 \sum_p\tau_p(n)\log p
 \le\sum_{r=0}^{2n-2}\ell_r\log N_{K+6r}.
\]

Since

\[
 \sum_r\ell_r=n^2,
 \qquad
 \sum_r\ell_r(K+6r)=8n^3+O(n^2),
\]

one obtains only

\[
 \sum_p\tau_p(n)\log p
 \le8n^3\log n+O(n^3).
\]

Height alone allows the numerator mass at different weights to be
distributed among different small primes, after which each antidiagonal
is amplified by its own length.  It neither proves the desired `O(n^2)`
aggregate nor excludes an aggregate cubic loss.

`REVISED ARITHMETIC TARGET.`  The abstract Iwasawa hypotheses of Note 466
are too weak, while genuine rational samples rule out its one-prime cubic
mechanism.  What remains is a cross-weight theorem on the small-prime
parts of Bernoulli numerators, an averaged p-adic resultant bound, or a
systematic cancellation by the theta numerator on the same antidiagonal.
Ordinary Liouville and the product formula do not provide it.


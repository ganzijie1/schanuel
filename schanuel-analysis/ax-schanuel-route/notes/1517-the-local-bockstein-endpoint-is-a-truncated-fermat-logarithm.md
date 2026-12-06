# Note 1517. The local Bockstein endpoint is a truncated Fermat logarithm

## 1. Exact local formula

Fix a fibre `s` and one of its Hermite nodes `k`, and write

\[
 K=k+N,\qquad N^m=0,\qquad m=D-s+1.
\]

The excess normal derivative is `N` in this local coordinate.  Therefore

\[
 Q=K^p-K,
 \qquad
 C={Q+N\over p}={(k+N)^p-k\over p}.                 \tag{1.1}
\]

Since `p>D` and `m\le D+1\le p`, the possible term `N^p/p` vanishes in
the length-`m` block.  Thus (1.1) is an integral endomorphism there, with

\[
 C_k(N)=q_p(k)+
 \sum_{1\le j<m}{1\over p}{p\choose j}k^{p-j}N^j,
 \qquad q_p(k)={k^p-k\over p}.                        \tag{1.2}
\]

Modulo `p`, for `1\le j<m`,

\[
 [N^j]C_k(N)
 ={1\over p}{p\choose j}k^{p-j}
 \equiv {(-1)^{j-1}\over j}k^{1-j}\pmod p.           \tag{1.3}
\]

For `k\ne0`, this is the truncated logarithm

\[
 C_k(N)\equiv q_p(k)+k\log(1+N/k)\pmod p.             \tag{1.4}
\]

In particular, every positive-degree coefficient, including the endpoint

\[
 e_{k,m}:=[N^{m-1}]C_k
 \equiv {(-1)^{m-2}\over m-1}k^{2-m},                \tag{1.5}
\]

is a unit when `k\ne0` and `m>1`.

## 2. The local Krylov minor is anti-triangular

Modulo `p`, `Q=-N`.  On the last `ell` states of a length-`m` Jordan
block, the rows

\[
 C,CN,\ldots,CN^{\ell-1}
\]

form an anti-triangular `ell` by `ell` matrix.  Its anti-diagonal is
constant and equal to `e_{k,m}`.  Consequently

\[
 \det=\pm e_{k,m}^{\ell}\ne0                         \tag{2.1}
\]

for every `k\ne0` and `1\le\ell\le m`.  This proves the desired unit
endpoint statement on every nonzero local Hermite block, with no genericity
assumption and uniformly in `D<p`.

## 3. The zero node is a genuine exception

At `k=0`, formula (1.2) gives

\[
                         C_0(N)=0                     \tag{3.1}
\]

on the truncated block, because `N^p=0`.  Hence the stronger statement
"every local Jordan endpoint is a unit" is false.  The earliest local
counterexample is already the length-two block at `D=1,p=2,k=0` (and for
odd-prime work, `D=2,p=3,k=0`).  More importantly, reflection sends the
node `k` to `s-k`; at `s=1` it pairs the bad node `0` with the good node
`1`.  A one-direction local decomposition therefore does not by itself
give a parity-equivariant endpoint matching.

This does **not** contradict the computed full Bockstein ranks.  The high
Ferrers quotient is a global Newton subquotient: it does not split as an
arbitrary direct sum of all local CRT blocks.  Proving full rank still
requires showing that the high quotient has an endpoint matching avoiding
the zero-node obstruction, or using the reflected excess direction and
proving the resulting two-direction transition is unitriangular.

## 4. What is now proved and what remains

The local arithmetic part of the proposed triangularization is complete:

* `Q=-N`;
* every nonzero-node endpoint coefficient is the explicit unit (1.5);
* every tail minor inside one such block has determinant (2.1).

The remaining all-degree step is purely the global Ferrers/CRT incidence
lemma: after the cutoff `h=ceil(D^(2/3))+1`, assign the required even and
odd Krylov rows to exposed nonzero-node tails, compatibly with reflection.
Total Ferrers capacity alone is insufficient, as the failures in Note
1513 already show.

Direct `p^2` division verifies the full, hence each parity-row, rank for
every prime `D<p<T` through `D=22` at this cutoff.  No global counterexample
has appeared in that range.  The local identity and all local tail minors
are checked by `tools/check-local-bockstein-jordan-endpoints.py`.

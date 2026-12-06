# Full centered-Stirling jet rank: evidence and finite-order target

## Exact rank data

At the critical jet cutoff

    T=(L+1)(2L+1),

the exact centered-Stirling matrix over the prime field of order 1000003 has
full column rank for L=1,...,5:

```text
L   rows   columns   rank
1     48      36       36
2    285     225      225
3    952     784      784
4   2385    2025     2025
5   5016    4356     4356
```

These are exact finite-field rank computations, not floating-point tests.

## Infinite-jet independence

Use

    (exp(x)-1)^u = sum_(a=0)^u (-1)^(u-a) binom(u,a) exp(a x),

and the analogous expansion in y. After an invertible triangular change in
(u,v), the column functions become

    alpha^j z^(i-j) (1+t)^(i+j)
    exp((a z + b alpha/z)t),

with 0<=a,b<B and 0<=i,j<=L.

Over the differential field K(z), the rates

    lambda_(a,b)=a z+b alpha/z

are pairwise distinct for distinct (a,b). Exponential-polynomial independence
therefore proves that the full infinite jet family is linearly independent:
for each fixed (a,b), the Laurent coefficients z^(i-j) and the polynomial
degrees i+j separate the (i,j) columns.

## Finite-order gap

Infinite-jet independence does not by itself imply injectivity at the critical
cutoff T=(L+1)B. A general Wronskian bound gives a much larger order, while
the observed cutoff is quadratic in L. The remaining finite theorem is:

> The first T coefficient rows in t, with all Laurent z coefficients retained,
> separate the box of columns (0\le i,j\le L), (0\le u,v<B).

This is a multivariate confluent-Vandermonde statement. It should be proved by
ordering first by frequency total (u+v), then by boundary weight (i-j), and
using the distinct rates lambda_(a,b) after the finite-difference transform.

## Relation to Schanuel route

If this finite-order theorem is proved over characteristic zero, the full
centered-Stirling source box is already nonsingular at the critical jet order.
The remaining pointed Ax--Schanuel contradiction then concerns the one
additional arithmetic anchor row, not an unknown full-rank defect. The
cone/Koszul endpoint analysis of Notes 645--659 determines which subquotient
of this full matrix is the relevant pointed residual.

## Status

`EVIDENCE`: exact full-rank computations for L=1,...,5.

`THEOREM`: infinite-jet independence after finite exponential decomposition.

`TARGET`: sharp finite-order confluent-Vandermonde proof at T=(L+1)(2L+1).

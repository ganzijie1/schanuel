# The minimal-width reflection quotient has a common spine

## 1. Quotient witnesses, not only ranks

For a clean page `s`, put

\[
                         L_0=\left\lceil\frac{s+2}{2}\right\rceil. \tag{1.1}
\]

The parameterized checker now performs the following operation separately
in the two reflection parities:

1. row-reduce every old row at degree below `2L_0+1+s`;
2. form the exact Schur residual of the current `2s` rows on the free source
   orbits;
3. record the lexicographically first `2s` free orbits giving a nonsingular
   residual minor.

Thus the output is a source witness in the quotient by **all** old rows,
not merely a rank of the unreduced current block.

## 2. Stable pattern through page seven

For `s=3,4,5,6,7`, the witnesses have the following common properties.

* Every representative has `i=0` and `1<=j<=L_0`.
* The plus and minus witnesses agree on every orbit with `j>=2`.
* Their only difference is the first `j=1` chain.  The plus chain has
  `u=s+1`; the minus chain is obtained termwise by

\[
                         (u,v)\longmapsto(u-1,v+1). \tag{2.1}
\]

* Each parity residual has rank `2s`, so the complete reflected jump is
  `4s`.

For example, at `(s,L_0)=(5,4)` the common spine is

\[
\begin{aligned}
 &(0,2,2,6),(0,2,2,7),(0,2,2,8),(0,2,3,0),\\
 &(0,3,1,5),(0,4,1,5),
\end{aligned}                                      \tag{2.2}
\]

and the two boundary chains are

\[
 \begin{aligned}
 K_+&=\{(0,1,6,v):3\le v\le6\},\\
 K_-&=\{(0,1,5,v):4\le v\le7\}.                  \tag{2.3}
 \end{aligned}
\]

The identical witness is returned at the unrelated primes `1000003` and
`1000033`.  Page seven at `(s,L_0)=(7,5)` also has the same decomposition,
with a common spine of nine orbits and boundary chains of five orbits.

## 3. Narrowed determinant target

The data replace a pair of unrelated dense parity determinants by one
common quotient block and one shifted boundary chain.  The appropriate
all-order statement is now:

> **COMMON-SPINE REFLECTION LEMMA.**  At the minimal clean width, choose a
> Ferrers-ordered free quotient chart with `i=0`.  Its current residual
> matrix is block triangular after separating `j=1` from `j>=2`; the common
> `j>=2` block is nonsingular, and the two parity boundary blocks are
> related by (2.1) and have nonzero determinants of the same sign.

This is compatible with a Pascal/Stirling proof: on `i=0` the amplitude
polynomial is `(1+x)^j`, and (2.1) is one adjacent shift in the two Stirling
indices.  However, the checker-selected common spine has not yet been
replaced by a closed formula for arbitrary `s`, and no determinant
factorization is claimed here.

Even a proof at `L_0` would still require a width-suspension theorem to
cover every `L_0<L<=2s+1` relevant to the rational anchor.  These are the
two precise remaining pieces; scanning the full global matrix at more
isolated widths is no longer the main target.

## 4. Reproduction

```text
python tools/check-general-endpoint-reflection-blocks.py 5 4 \
  --witness --prime 1000003
python tools/check-general-endpoint-reflection-blocks.py 5 4 \
  --witness --prime 1000033
python tools/check-general-endpoint-reflection-blocks.py 7 5 \
  --witness --prime 1000033
```

These are finite rational nonvanishing certificates.  They do not prove
the common-spine lemma or Schanuel's conjecture.

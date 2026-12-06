# The critical old-row wedge is an exact total-degree triangle

## 1. Central-band inequalities in fixed-`j` coordinates

Put

\[
 B=2L+1,\qquad Q=B+s,
\]

where the clean-page condition gives `s<=2L-2`, hence `Q<2B`.
For the normalized `e=-j` symbol of Note 1293, write

\[
 p={q+n+j\over2},\qquad k={q-n-j\over2}.           \tag{1.1}
\]

Then `p+k=q` and `n=p-k-j`.  At row degree `q`, the central band is

\[
 -L-q+c(q)\le n\le L+q-c(q),
 \qquad
 c(q)=\left\lfloor{3\lfloor q/B\rfloor+1\over2}\right\rfloor. \tag{1.2}
\]

Because `q<Q<2B`, only

\[
 c(q)=0\quad(q<B),\qquad c(q)=2\quad(B\le q<Q)     \tag{1.3}
\]

occur.  Substituting `n=p-k-j` and `q=p+k` into (1.2) gives

\[
 2p\ge j-L+c(q),\qquad 2k\ge c(q)-L-j.             \tag{1.4}
\]

For `j<=2` and `L>=j+2`, both right sides are nonpositive in both
blocks (1.3).  Therefore every pair

\[
                         p,k\ge0,qquad p+k<Q       \tag{1.5}
\]

occurs as an old central row.  Conversely, every fixed-`j` row on which
the normalized exponential symbol is nonzero has `p,k>=0` and hence lies
in (1.5).

Thus the nonzero fixed-`j` old-row support is exactly

\[
 \boxed{\Lambda_Q=\{(p,k)\in\mathbf N^2:p+k<Q\}.} \tag{1.6}
\]

This is an all-parameter inequality proof, not an RREF pattern.

## 2. The current body is a boundary prefix

At current degree `q=Q`, the depth is

\[
 D=q+L-n=L+j+2k.                                  \tag{2.1}
\]

Consequently the `j=1` body rows of Note 1293 are

\[
 (p,k)=(Q-k,k),\qquad0\le k<a,                    \tag{2.2}
\]

whereas the ordinary part of the `j=2` body is

\[
 (p,k)=(Q-k,k),\qquad0\le k<b-1.                  \tag{2.3}
\]

Adjoining either prefix to (1.6) preserves the product-order lower-set
property: if `(Q-k,k)` is present, every boundary predecessor
`(Q-h,h)` with `0<=h<=k` is present, and all strict total-degree
predecessors already lie in `Lambda_Q`.

The remaining `j=2` row has normalized coordinate `k=-1`.  In Note
1293(2.2) its first term vanishes and its reflected term has coordinate
`k+j=1`.  This is precisely the one source-wall exchange which must be
included in the fixed-`j` wedge identification.

## 3. Candidate source columns are honest

For the `j=1` chains of Note 1291,

\[
 u+v=B+k<Q\qquad(0\le k<a\le s),                  \tag{3.1}
\]

so their valuation is strictly below the current source wall.  Their
coordinates also satisfy `0<=u,v<=B-1`, using `s<=2L-2`.

For every cell of the `j=2` Ferrers board

\[
 L+2v\le u\le2L,qquad0\le v\le\lfloor L/2\rfloor, \tag{3.2}
\]

the critical bound `L<=2s+1` gives `v<=s`; hence

\[
 u+v\le2L+s<Q,                                    \tag{3.3}
\]

and again the cell is inside the node box and below the valuation wall.
Thus no proposed body coordinate is outside the node box or the valuation
wall.

It also belongs to the prescribed total-degree staircase, rather than only
to the ambient box.  The staircase omits `sigma(L)<=B^2` final columns in
the order `(i+j+u+v,i,j,u,v)`.  Every candidate has total degree at most

\[
 d_{\max}=2L+left\lfloor{3L-2\over2}\right\rfloor+1. \tag{3.4}
\]

For even `L=2h>=8`, the `B^2` columns whose complementary coordinates have

\[
 0\le i,j\le L,\qquad u=0,\qquad0\le v<h
\]

all have complementary total degree `<6L-d_max`; hence the original
columns have degree strictly greater than every candidate.  Their number
is `(L+1)^2h>=B^2`.  For odd `L=2h+1>=7`, use `0<=v<=h`; their number is
`(L+1)^2(h+1)>=B^2`.  The remaining degrees `L<=7` are a finite exact
check.  Therefore at least all `sigma(L)` omitted columns occur strictly
after every candidate, proving staircase inclusion.

## 4. What remains on the source side

The row shape required by Note 1292 is now proved: old rows are the full
triangle (1.6), and current rows are its two parity boundary prefixes,
apart from the explicit `j=2` exchange.

The source columns (3.1)--(3.3) do not themselves lie on the same raw
triangle boundary.  They become boundary coordinates only after eliminating
the other `(e,r)` packets.  Therefore the sole remaining compatibility
statement is:

> **SOURCE-QUOTIENT TRIANGLE.**  The Hermite--Koszul elimination of all
> earlier `(e,r)` packets carries the candidate `K_1,K_2` columns to the
> Newton cells dual to (2.2)--(2.3), with a unit triangular matrix, and
> carries the exceptional `j=2` cell to the reflected `k=1` exchange.

Once this is proved, Note 1292 evaluates the body Schur complement.  No
row-shape conjecture or determinant conjecture remains.

## 5. Finite boundary audit

The small-degree part of the staircase-inclusion argument is checked by

```text
python tools/check-critical-candidate-staircase-inclusion.py
```

The script enumerates every clean critical pair through `L=7`, constructs
the prescribed total-degree staircase itself, and checks every cell in
(3.1)--(3.2).

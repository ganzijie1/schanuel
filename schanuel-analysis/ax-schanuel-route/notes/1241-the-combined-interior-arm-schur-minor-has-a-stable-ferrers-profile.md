# The combined interior--arm Schur minor has a stable Ferrers profile

The top-only and bottom-only minors of Notes 1238 and 1240 each miss a
small opposite staircase.  A canonical mixed minor is obtained without
guessing the splice: use the explicit interior square minor of Note 1236,
form its Schur complement on the normalized missing columns of Note 1239,
and take the lexicographically first independent high-tail rows.

This construction has now been carried out through `s=7`.  The selected
rows are independent of the tested characteristic, the full combined
minor is nonzero, and its main Ferrers boundary has a closed formula.

## 1. The actual combined square matrix

The column set consists of

\[
 (2s-2)s(s+1)
\]

interior columns from sources `0,...,s(s+1)-1`, followed by

\[
                         2sL,
 \qquad L=\left\lfloor{2s^2-s+3\over2}\right\rfloor
\]

normalized missing-chart columns from sources `0,...,L-1`.

The first row set is the reciprocal-factorial Hankel minor of Note 1236.
On all remaining high-tail rows, eliminate these interior columns and call
the resulting matrix `S_s`.  Selecting the pivot rows of `S_s^T` gives a
square Schur minor, hence a square minor of the original combined matrix.

For `s=2,...,7` the combined orders are

\[
                         28,102,240,480,828,1330,
\]

and every determinant is nonzero modulo both `1009` and `1000003`.
The selected row sets are identical in the two characteristics.

## 2. Filtration support survives the Schur elimination

Give a normalized missing column its least polynomial label and a target
row its coefficient label

\[
                         H=2q-(D-1)-d.               \tag{1}
\]

The exact audits find

\[
 S_s[(q,d),c]=0
 \qquad\text{whenever}\qquad H(q,d)<H_{\min}(c).     \tag{2}
\]

There are no violations of (2) through `s=7`.  Moreover every diagonal
label block has rank equal to the minimum of its row and column counts.

This is the expected all-order associated-graded theorem.  The interior
minor is itself block triangular in the primitive chain label, so its
inverse preserves the same filtration.  On the associated graded, the
missing slice determinants are the nonzero flags of Note 1239 and the
Hermite direction is a reciprocal-factorial Hankel block.  Thus (2) and
the maximal diagonal ranks should follow symbolically from Notes 1106,
1232, and 1239.

## 3. Closed main Ferrers boundary

Write the main degrees as

\[
                         d=6s+r,qquad0\le r<2s.     \tag{3}
\]

For even `s`, put

\[
 q_0={5s\over2}+1,qquad p_s=s-1,qquad r_s=s+1.
\]

For odd `s`, put

\[
 q_0={5s+3\over2},qquad
 p_s=\max(0,s-4),qquad r_s=s+2.
\]

Then every audited main slice begins at

\[
 \boxed{
 q_{\min}(r)=q_0+r-\mathbf1_{r\ge p_s}
 +\max\left(0,\left\lfloor{r-r_s\over2}\right\rfloor+1\right).}   \tag{4}
\]

It ends at `q=B-1`, except that for even `s` the last slice
`r=2s-1` ends at `q=B-1-s`.  Empty last slices are omitted.  Formula (4)
matches every selected main row through `s=7`, not merely the row counts.

At `s=8`, the same formula differs in exactly one boundary row: it predicts
`(q,d)=(21,48)`, while the canonical Schur basis begins that slice at
`q=22`.  Thus (4) is the stable core boundary but is not yet the final
all-order floor formula.  This one-cell correction must be incorporated
before using (4) as a theorem; the filtration and determinant results do
not depend on this provisional parametrization.

The low band lies in the unused part of degrees `T,...,6s-1`.  Its first
counts are

\[
                         s-1,s-1,s-3,s-5,\ldots,    \tag{5}
\]

with a small parity endpoint.  These are the two triangular arm-prefix
flags of Note 1238.

## 4. Exact remaining proof

The missing-chart prefix theorem will follow from two all-order statements.

1. Prove filtration preservation (2) and identify every diagonal graded
   block with a product of a nonzero slice content from Note 1239 and a
   strictly signed reciprocal-factorial Hankel minor.
2. Prove the Hall inequalities for the Ferrers row set (3)--(5), or
   equivalently construct its noncrossing path family in the composed
   polynomial/Hankel network.

This is now a proof about an explicit order-`s^2` boundary, rather than the
original order-`s^3` attachment matrix.  Once these two statements are
written, the first `L` missing packets are independent modulo the interior
module.  The terminal relation window of Note 1202 will then give the
balanced Smith lengths of Note 1201.

## 5. Verification

```text
python tools/check-missing-combined-explicit-minor.py 2 3 4 5 6 7 --prime 1009
python tools/check-missing-combined-explicit-minor.py 2 3 4 5 6 7 --prime 1000003
```

The checker constructs the original combined matrix, not merely a support
graph.  It verifies the interior determinant, forms the actual Schur
complement, checks (2), checks all diagonal ranks, verifies (4), and
evaluates both the Schur and combined determinants.

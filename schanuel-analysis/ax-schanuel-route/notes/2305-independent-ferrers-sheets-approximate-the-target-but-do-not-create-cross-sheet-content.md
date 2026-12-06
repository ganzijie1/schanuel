# Independent Ferrers sheets approximate the target but do not create cross-sheet content

Note 2304 proves exact conditional rationality and all-order nonvanishing for
the labelled-sheet arrowhead determinant.  This note performs its primitive
arithmetic audit.

## 1. Exact affine ledger

For sheet cores `K_lambda` and border vectors `p_lambda,q_lambda`, write
\[
 A=\prod_\lambda\det K_\lambda,qquad
 B=-A\sum_\lambda q_\lambda^tK_\lambda^{-1}p_\lambda. \tag{1}
\]
Then
\[
 \det\mathcal M(c)=Ac+B.                               \tag{2}
\]
The audit clears the joint denominator of `(A,B)` and divides their complete
integer gcd.  Hence every reported value is the actual primitive linear
form, not an entrywise height estimate.

## 2. Four-sheet shifted blocks give good rational approximations only

Use the rational cuts
\[
 [1/2,2/3],[2/3,1],\qquad[1/3,1/2],[1/2,1],           \tag{3}
\]
and the shifted block exponents
\[
 A_r=\{1,\ldots,r\},\qquad B_r=\{r+1,\ldots,2r\}.     \tag{4}
\]
The root error `|-B/A-c|` decreases rapidly:
\[
 6.49\cdot10^{-2},\ 1.14\cdot10^{-2},\ldots,
 3.99\cdot10^{-7}\quad(r=1,\ldots,10).               \tag{5}
\]
But after primitive reduction,
\[
 {1\over r^2}\log|A'c+B'|
\]
is positive and rises toward roughly `10.7` over the same range.  Thus the
packet is a strong rational approximation with a still stronger denominator;
it cannot prove irrationality.

## 3. Changing the Ferrers shape does not reverse the sign

Three natural families were checked exactly:

* shifted blocks as in (4);
* interlaced parity sets `A={1,3,...,2r-1}`, `B={2,4,...,2r}`;
* balanced opposite sets `A={-r,...,-1}`, `B={1,...,r}`.

Parity interlacing substantially reduces height, while the balanced shape
substantially improves the root error.  Neither makes the primitive linear
form tend to zero.  Exhaustive searches over all disjoint exponent sets in
`[-r-1,r+1] minus {0}` for `r=2,3,4` likewise give positive logarithmic
sizes.  The best small shapes are interlaced, but their logarithmic size
already grows from about `2.57` at `r=2` to `55.88` at `r=4` in the
four-sheet packet.

Rational equal subdivisions with one to four strips were also audited.
They improve the Schur root error as the strips narrow, but their endpoint
denominators increase the primitive form faster.  The only value below one
is the trivial order-one unsplit identity `2(c-1)` (primitive `c-1`), which
does not form an infinite small sequence.

## 4. Structural diagnosis

The arrowhead construction retains labels analytically, but its local
cores are block diagonal.  Consequently their finite-place costs multiply:
there is no cross-sheet minor whose prime divisibility becomes common
content before contraction.  This is the precise feature supplied by the
OpenAI Catalan determinant and absent here.

The next packet must keep Note 2304's unique global target border while
replacing
\[
 K_1\oplus\cdots\oplus K_L                              \tag{6}
\]
by a coupled sheet module.  A shared redundant Pascal/Fourier column matrix
must act across the sheet labels, so that digit reduction produces a common
maximal-minor divisor rather than a product of independent denominators.
Only after that common divisor is extracted may the labels be contracted.

This is now the exact arithmetic target for the Catalan transfer:

> **cross-sheet content theorem (CSCT):** construct a coupled labelled
> Ferrers matrix with the single period border of Note 2304, retain its
> all-order sign/nonvanishing, and prove a positive quadratic common-content
> surplus after all endpoint denominators.

Checker for the structural theorem: `tools/check-note2304-labelled-ferrers-sheets.py`.
Primitive ledger: `tools/scan-note2305-ferrers-sheet-ledger.py`.

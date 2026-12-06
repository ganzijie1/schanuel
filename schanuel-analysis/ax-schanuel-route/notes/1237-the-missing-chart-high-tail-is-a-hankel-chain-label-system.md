# The missing-chart high tail is a Hankel chain-label system

The all-order interior theorem of Notes 1232--1236 leaves the complete
missing `v=1` chart.  On the cleared-denominator high tail this chart has a
second canonical chain label.  Its diagonal blocks are again
reciprocal-factorial Hankel matrices, so determinant cancellation is no
longer the issue; the remaining problem is an explicit interval matching.

## 1. The high tail already contains the observed quotient

Put

\[
 D=2s+1,\qquad B=s^2+3s+1,\qquad T=4s+2.
\]

Use the actual sector rows `(alpha,d)` with

\[
 d\ge T,\qquad 0\le q=d-\alpha<B.
\]

After multiplication by the common denominator `(1+z)^D`, every `v=0`
polynomial has degree at most `4s+1=T-1`.  Hence every one of these rows
annihilates the complete rational base.  No choice of a Popov left-kernel
basis is involved.

Direct construction of this high-tail matrix gives the complete balanced
prefix increments for `s=2,3,4,5`:

\[
\begin{array}{c|c}
s&\text{increments through the first possible relation}\ \\ \hline
2&(4,4,4,4,2)\\
3&(6,6,6,6,6,6,6,6,6,0)\\
4&(8,\ldots,8,4)\quad(15\text{ full packets})\\
5&(10,\ldots,10,0)\quad(24\text{ full packets}).
\end{array}
\]

This is evidence, not yet the all-order proof.  Its importance is that the
proof may be carried out entirely in the high-tail polynomial model.

## 2. Exact aligned normal form

Put

\[
 C(z)=z^{D-3}(1+z)^2,\qquad Y=(1+z)(2+z).
\]

At arm depth `m`, align the two missing columns at the common slope
`lambda=u-a`.  On the overlap their integral column change gives

\[
 C(z)Y^{m-1},\qquad C(z)zY^{m-1}.
\]

Index these columns by

\[
 P_{2m-2}=CY^{m-1},\qquad
 P_{2m-1}=CzY^{m-1}.
\]

Because `C` and `Y` are monic, `P_j` is monic of degree

\[
                         \ell_j=D-1+j.               \tag{1}
\]

For a source prefix `0<=u<=U`, the original two slope intervals are

\[
 I_{m,+}=[m+1-D,U+m+1-D],
\]

\[
 I_{m,-}=[m+2-D,U+m+2-D]=I_{m,+}+1.                 \tag{2}
\]

Thus the aligned flag occurs on their overlap; one upper column remains at
the left endpoint and one lower column at the right endpoint.  These are
exactly the finite arm-tail boundary cells.

## 3. The chain label

For an aligned column `(lambda,j)`, define

\[
                         H=2\lambda+j.               \tag{3}
\]

Choose a target row `(q,d)` carrying a row label `H_0` by

\[
                         d=2q-(D-1)-H_0,             \tag{4}
\]

and put `alpha=d-q`.  Against a column `(lambda',j')`, its Hermite level is

\[
 n=\alpha+\lambda'=q-(D-1)-H_0+\lambda',            \tag{5}
\]

while the requested polynomial coefficient is

\[
 k=d-2n=(D-1)+H_0-2\lambda'.                        \tag{6}
\]

Since the column degree is `(D-1)+j'`, equations (3) and (6) give

\[
 k-\ell_{j'}=H_0-(2\lambda'+j')=H_0-H'.             \tag{7}
\]

Therefore the entry is zero whenever `H_0>H'`.  Ordering row and column
labels increasingly makes the matrix block upper triangular.

## 4. Diagonal blocks are strictly signed Hankel blocks

On a diagonal block `H_0=H'`, equation (7) selects the leading coefficient
of `P_{j'}`, which is one.  The entry is exactly

\[
 {1\over\bigl(q-(D-1)-H+\lambda'\bigr)!}.           \tag{8}
\]

For increasing selected `q` values and increasing column `lambda'` values,
(8) is a translated reciprocal-factorial Hankel matrix.  After harmless
row or column reversal, Note 1106 proves that every such square block is
nonzero with controlled sign.

Consequently no cancellation can occur inside any block reached by this
top-degree label.  It is tempting to assign every missing column using
(4), but the finite target wall forbids this at the largest labels.

## 5. The top label is only one side of the Ferrers splice

The exact candidate-row count was carried out through `s=10`.  After
removing the explicit interior rows of Note 1236, the top-degree rule (4)
has deficits at the last labels for every tested order.  For example, the
first deficient labels are

\[
 s=3:H=9,\qquad s=4:H=21,\qquad s=5:H=35.
\]

Some still larger labels have no legal row of the form (4), although the
direct high-tail matrix has full predicted rank.  Thus a proof using the
top label for every endpoint column would be false.

The missing rows come from the opposite polynomial face.  The least
degrees are

\[
 \min\deg P_{2m-2}=D-3,
 \qquad \min\deg P_{2m-1}=D-2,                      \tag{9}
\]

with nonzero coefficients `2^(m-1)`.  They give a bottom-degree chain
label dual to (3).  Columns of equal bottom label are separated by the
successive coefficients of `Y^(m-1)`, hence by the same Newton/Vandermonde
mechanism used for the low and high chains in Notes 1229--1232.

The correct all-order combinatorial lemma is therefore two-sided:

> Split the interval family (2) at an explicit label.  Match the left/bulk
> part by the top-degree Hankel blocks (3)--(8), match the terminal right
> part by the bottom-degree Newton--Hankel blocks from (9), and prove that
> the cross block vanishes in one direction.  At `U=L_s-1` the two shapes
> together contain all `2sL_s` columns; at `U=L_s` the unmatched excess is
> zero for odd `s` and `s` for even `s`.

This is the same kind of opposite-Ferrers-shell splice that closed the
primitive wedge.  The top half already has its strict Hankel determinant;
the next task is to write the bottom label and the splice point in closed
form.

## 6. Verification

The direct high-tail rank audit is

```text
python tools/check-missing-high-tail-sufficiency.py 2 3 4 5
python tools/check-missing-high-tail-label-counts.py 2 3 4 5 6 7 8 9 10
```

The second command deliberately reports the terminal deficits of the naive
all-top matching.  The identities (4)--(7) are checked independently in
`lean_checks/MissingHighTailLabelCheck.lean`.

# Nonlinear Muntz--Ferrers compression is genuinely noninvertible, but consecutive exponents win the bounded primitive scan

Note 2310 shows that a complete Bernstein basis is only a rational change of
basis.  A genuine noninvertible redundant compression is obtained by using
row functions of degrees larger than the matrix order.

## 1. General Muntz packet

Choose
\[
 0=a_0<a_1<\cdots<a_{n-1}                              \tag{1}
\]
and define
\[
 M_{ij}=\int z^j(1-z)^{a_i}d\mu(z),\qquad0\le i,j<n. \tag{2}
\]
Expanding `(1-z)^a` expresses every entry through rational positive moments,
except that the constant term contributes `c=log2 log3` to every entry in
column zero.  Thus the target coefficient matrix is the rank-one column
`1 e_0^t`.  Subtracting row zero from all other rows consolidates `c` into
one corner, and `det M` is affine in `c`.

Andreief gives
\[
 \det M={1\over n!}\int
 \det((1-z_j)^{a_i})\det(z_j^k)\prod_jd\mu(z_j).       \tag{3}
\]
For increasing `a_i`, the first determinant is a generalized Vandermonde in
`1-z`; the second is the ordinary Vandermonde in `z`.  Their orientation
signs differ by the fixed factor `(-1)^(n choose 2)` after the reversal
`z -> 1-z`.  Hence (3) has a fixed nonzero sign in every order.

If `a_i=hi` with `h>=2`, the row degrees reach `h(n-1)`, so this packet
cannot factor through an invertible basis change on polynomials of degree
below `n`.  It meets the noninvertibility condition isolated in Note 2310.

## 2. Correct rank-one primitive ledger

The coefficient of `c` is **not** the lower-right minor: `c` occurs in every
row of column zero.  The correct coefficient is the determinant obtained by
replacing column zero of the rational part by the all-ones vector.  All scans
in this note use that exact rank-one formula.

For linear stretches `a_i=hi`, `1<=h<=10`, through order `13`, every
`h>=2` is worse than `h=1` after joint denominator clearing and complete gcd
removal.  Larger `h` makes the rational root converge extremely fast to
`log2 log3`, but the primitive height grows faster still.

## 3. Exhaustive small Ferrers search

The search was then extended to every strictly increasing exponent set in
the following catalogs:
\[
\begin{array}{c|c|c}
n&\max a_i&\#\text{ shapes}\\\hline
3&14&91\\
4&12&220\\
5&10&210\\
6&9&126.
\end{array}                                             \tag{4}
\]
In every catalog the unique best primitive value is attained by
\[
 \boxed{(a_0,\ldots,a_{n-1})=(0,1,\ldots,n-1).}        \tag{5}
\]
The corresponding logarithmic sizes are approximately
`3.19,15.17,29.86,55.95` for `n=3,4,5,6`; they are positive and growing.

This is a bounded exclusion, not an all-order extremal theorem.  It shows
that noninvertibility alone does not create arithmetic content.  Sparse or
stretched Ferrers degrees improve analytic approximation while paying more
in binomial/moment denominators.

## 4. Consequence

The missing quotient must be noninvertible **and** arithmetically adapted to
base-`p` digit blocks.  Pure degree stretching has the first property but not
the second.  The live CSCT target remains a redundant prime-level module
whose quotient retains several incompatible label gradings rather than one
generalized polynomial flag.

Checker: `tools/check-note2311-muntz-ferrers-packet.py`.
Bounded scan: `tools/scan-note2311-muntz-ferrers-packet.py`.

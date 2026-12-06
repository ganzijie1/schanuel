# Note 1757. The gauged `m=1` chain has optimal height but only linear grid depth

## 1. Verdict

The all-`k` two-interface state of Note 1754 has the desired additive
height.  The apparent powers `b^{plus or minus (k-1)}` in the individual
canonical factors do not accumulate quadratically.  With the diagonal
gauge

\[
 G_k=\mathop{diag}(b^k,1),\qquad
 P_k=(b-1)^kG_kS_k,                            \tag{1.1}
\]

the matrices `P_k` are integral polynomials in `b,x` and satisfy a
recurrence whose `k`-th transition has coefficient norm exactly `6k-2`.
Consequently

\[
 h(S_k)=O\bigl(k\log k+k h(b)\bigr),           \tag{1.2}
\]

and the same order, with an added `O(k h(alpha))`, holds for the terminal
interfaces and residuals.  For bounded `b` this `O(k log k)` scale is
optimal: the determinant already contains `(2k-1)!`.

There is, however, a decisive label-placement obstruction.  Every pair of
alternative charts at a fixed depth is honestly contained in one fixed
`r by r` grid, and the union over all legal depths is also contained in
that same grid.  But the consecutive chain of Note 1754 remains in one
horizontal layer.  It can reach only

\[
 k\leq\left\lfloor{r-2\over2}\right\rfloor,
 \qquad T=k+1=O(r),                            \tag{1.3}
\]

whereas the economic window permits `T` of order `r^2`.  Thus height is
not the present obstruction; the one-row chain is too short.  Passing to
the next horizontal layer requires a new row-transition theorem and is
not supplied by Note 1754.

## 2. The diagonal gauge

Recall the canonical factors

\[
 Q_k={1\over b-1}\begin{pmatrix}
 (b-1)x-(k-1)b+3k-2&
 (-1)^k b^{-(k-1)}((k-1)b+k)\\
 (-1)^{k+1}b^{k-1}(kb+k-1)&
 (b-1)x-(3k-2)b+k-1
 \end{pmatrix}.                                \tag{2.1}
\]

Because `S_k=Q_kS_{k-1}`, equation (1.1) gives

\[
 P_k=R_kP_{k-1},\qquad P_0=I,                  \tag{2.2}
\]

where

\[
 R_k=(b-1)G_kQ_kG_{k-1}^{-1}
 =\begin{pmatrix}
 b((b-1)x-(k-1)b+3k-2)&
 (-1)^kb((k-1)b+k)\\
 (-1)^{k+1}(kb+k-1)&
 (b-1)x-(3k-2)b+k-1
 \end{pmatrix}.                                \tag{2.3}
\]

All powers depending exponentially on the step index have disappeared.
The remaining entries have degree at most two in `b`, degree at most one
in `x`, and coefficients of size `O(k)`.

If `norm F` denotes the maximum, over matrix rows, of the sum of the
absolute values of all integer coefficients in that row, then direct
inspection gives the exact value

\[
 \|R_k\|=6k-2.                                  \tag{2.4}
\]

The norm is submultiplicative, hence

\[
 \|P_k\|\leq\prod_{j=1}^k(6j-2)
 <(6k)^k.                                       \tag{2.5}
\]

The exact `b`-degree matrix is

\[
 \begin{pmatrix}2k&k\\2k-1&k\end{pmatrix}.    \tag{2.6}
\]

In particular both coefficient size and `b` degree are linear in `k` on
the logarithmic scale; no hidden triangular sum `1+...+(k-1)` remains.

## 3. Weil-height consequence and optimality

For an integer polynomial `f` of degree `d`, the standard evaluation
bound is

\[
 h(f(b))\leq \log\|f\|_1+d h(b).               \tag{3.1}
\]

Apply this coefficientwise to (2.5)-(2.6), then undo the factors
`(b-1)^kG_k`.  Since

\[
 h(b-1)\leq h(b)+\log2,                        \tag{3.2}
\]

one obtains (1.2), uniformly over all four entries and all coefficients
in `x`.

Evaluation at `x=2k+alpha` or `2k+1+alpha` costs at most

\[
 O\bigl(k(\log k+h(\alpha))\bigr).             \tag{3.3}
\]

The high columns, their cross product `(I_0,I_1,I_2)`, and the contractions
`p_{2k},p_{2k+1}` use only a fixed number of products and sums.  Therefore

\[
 h(I_i),h(p_{2k}),h(p_{2k+1})
 =O\bigl(k(\log k+h(\alpha)+h(b))\bigr).        \tag{3.4}
\]

This upper bound is sharp in its `k` dependence.  From Note 1754,

\[
 \det P_k=b^k(b-1)^{2k}\prod_{i=0}^{2k-1}(x-i). \tag{3.5}
\]

At `b=2`, the coefficient of `x` has absolute value

\[
 2^k(2k-1)!,                                   \tag{3.6}
\]

so a determinant-height inequality forces at least one entry to have
coefficient logarithm `Omega(k log k)`.  Thus the true worst-case order is
`Theta(k log k)`, not `Theta(k^2)`.

Even if one could run the chain at hypothetical economic depth
`k=Theta(r^2)`, (3.4) would be `O(r^2 log r)` for fixed `alpha,b`, matching
the desired quadratic-logarithmic scale.  The height is therefore not
fatal.

## 4. Every alternative is in one fixed grid

Let the prescribed column universe be

\[
 \Gamma_r=\{(i,j):0\leq i,j<r\},\qquad
 x_{i,j}=i+\alpha j,\quad y_{i,j}=b^i\Theta^j. \tag{4.1}
\]

At depth `k`, the two alternative square charts use:

\[
 \begin{array}{ll}
 \text{previous pivots:}&(i,0),\quad0\leq i<2k,\\
 \text{common high pair:}&(2k,1),(2k+1,1),\\
 \text{low alternative:}&(2k,0)\ \text{or}\ (2k+1,0).
 \end{array}                                    \tag{4.2}
\]

Each chart therefore has

\[
 2k+2+1=2(k+1)+1                              \tag{4.3}
\]

physical columns, exactly the row count of `h_{k+1}`.  The two interface
cofactors are coordinates of the common high wedge and add no columns.

For every fixed

\[
 K\leq K_{max}=\left\lfloor{r-2\over2}\right\rfloor, \tag{4.4}
\]

the union of both alternatives for every `1<=k<=K` is

\[
 \{(i,0):0\leq i\leq2K+1\}
 \ \cup\
 \{(i,1):2\leq i\leq2K+1\},                  \tag{4.5}
\]

of cardinality `4K+2`, and is a literal subset of the one fixed
`Gamma_r`.  Thus Notes 1748, 1752, and 1754 did not change the ambient
column universe from chart to chart.

## 5. Why the fixed-grid result is still insufficient

Condition (4.4) is not a mere counting artefact.  The all-`k` factors use
the consecutive abscissae

\[
 0,1,\ldots,2k+1                              \tag{5.1}
\]

with clean weights `1,b,...,b^{2k+1}`.  For irrational `alpha`, two grid
abscissae in different `j` layers cannot differ by a nonzero integer:

\[
 (i+\alpha j)-(i'+\alpha j')\in\mathbb Z
 \quad\Longrightarrow\quad j=j'.              \tag{5.2}
\]

Hence a consecutive chain cannot turn a corner into another row of
`Gamma_r`.  The largest initial jet reached by this construction is

\[
 T_{chain}=K_{max}+1=O(r),                     \tag{5.3}
\]

while the raw economic column budget allows

\[
 T_{econ}=\left\lfloor{r^2-1\over2}\right\rfloor. \tag{5.4}
\]

Restarting on `j=1,2,...` is not automatic.  Those pivots contain powers
of `Theta` and shifted abscissae `i+alpha j`; one must prove a row-to-row
transition preserving a bounded interface state, diagonal specialization,
and the height bound.  This is the next genuine theorem.  The all-`k`
one-row calculation alone cannot reach the economic window.

## 6. Checker

`tools/check-gauged-m1-height-and-grid.py` verifies the gauge recurrence,
exact transition norm, denominator clearing, `b` degrees, determinant and
factorial lower bound through `k=7`.  It also exhaustively checks the fixed
grid label union and the linear-versus-quadratic depth ledger through
`r=30`.

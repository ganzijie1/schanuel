# Note 1699. The lowest-frequency chart makes Ferrers edges terminal, but not the chart conditioned

## 1. The direct answer

Order the economical packet by the selected real embedding,

\[
 \beta_1<\cdots<\beta_M,
\]

and choose once and for all

\[
 B_0=\{\beta_1,\ldots,\beta_N\},\qquad
 E_0=\{\beta_{N+1},\ldots,\beta_M\}.                            \tag{1.1}
\]

Then the answer to the first question is **yes**:

1. \(A_{B_0}\) is invertible;
2. every \(e\in E_0\) satisfies \(e>\max B_0\);
3. consequently every first Ferrers residual
   \[
   R_e^{B_0}=\frac{\det[A_{B_0},A_e;v_{B_0},v_e]}
                    {\det A_{B_0}}                              \tag{1.2}
   \]
   is a terminal frequency insertion, with no column-sorting sign.

Invertibility follows from the extended complete Chebyshev property of
the distinct real exponentials \(x^{\beta_j}\): every ordered square
confluent alternant at positive ordered centres is nonzero with its fixed
orientation sign.  Thus one may proactively choose this chart; the first
Ferrers residuals do **not** require a theorem uniform over arbitrary
economical bases.

The answer to the stronger question—whether this observation completes
the kernel estimate—is **no**.  It removes nonterminality of (1.2), but
does not control the conditioning of the fixed chart or the cancellation
of its residual linear form.

## 2. Integer columns and the polynomial pivot

The auxiliary polynomial Hermite base is

\[
 P=\{0,1,\ldots,N-1\}.                                         \tag{2.1}
\]

The economical packet \(i+j\alpha\) contains the integer columns
\(i\) when \(j=0\).  In particular the lowest-frequency base generally
has a nonempty overlap

\[
 C_0=B_0\cap P.                                                 \tag{2.2}
\]

This is not a rank defect of \(A_{B_0}\); those columns occur only once
in the actual economical matrix.  It is, however, an obstruction to
treating *all* columns of \(B_0\) as nonpivot extras adjoined to \(P\).
The augmented \(P\cup B_0\) alternant would contain duplicate frequency
columns and vanish.  The factors

\[
 P_N(\beta)=\prod_{p=0}^{N-1}(\beta-p)                          \tag{2.3}
\]

also vanish on the overlap; their removable limits describe a confluent
normalisation, not two independent copies of the same actual column.

Jacobi's complementary-minor identity removes the common columns, but
leaves a complementary determinant of order \(N-|C_0|\), typically still
\(N-O(\sqrt N)\).  Hence the polynomial-pivot terminal estimate of Note
1694 does not automatically become an estimate for the raw lowest
economical base.

## 3. The fixed chart still contains replacement Pluecker ratios

Let

\[
 z^{(e)}_e=1,\qquad z^{(e)}_{E_0\setminus\{e\}}=0,\qquad
 z^{(e)}_{B_0}=-A_{B_0}^{-1}A_e.                                \tag{3.1}
\]

For every kernel vector,

\[
 c=\sum_{e\in E_0}u_ez^{(e)},\qquad u_e=c_e.                  \tag{3.2}
\]

Cramer's rule gives

\[
 (z^{(e)})_b=\pm\frac{D_{B_0-b+e}}{D_{B_0}}.                  \tag{3.3}
\]

Although \(e>\max B_0\), (3.3) is not the Ferrers residual (1.2): it
replaces a column while keeping the same \(N\) rows.  Equivalently, \(e\)
is terminal relative to the incomplete set \(B_0\setminus\{b\}\), but
there is no appended Ferrers row which turns its denominator into
\(D_{B_0}\).  The scalar insertion estimate for (1.2) therefore does not
bound (3.3).

Put

\[
 \rho_{B_0}=\max_{b\in B_0,e\in E_0}
 \left|\frac{D_{B_0-b+e}}{D_{B_0}}\right|.                      \tag{3.4}
\]

The exact chart comparison remains

\[
 \|u\|_\infty\leq\|c\|_\infty
 \leq\max\{1,(M-N)\rho_{B_0}\}\|u\|_\infty.                  \tag{3.5}
\]

Thus the arbitrary-base quantifier can be removed, but it is replaced by
one concrete fixed-base conditioning problem:

\[
 \boxed{\quad \log^+\rho_{B_0}=O(T\log T)\ ?\quad}             \tag{3.6}
\]

Note 1701 now establishes (3.6) at the selected real place by a confluent
HCIZ ratio: only \(N-1\) frequency-gap factors change, and the HCIZ
gradient contribution is bounded by the fixed logarithmic node span.
Strict total positivity alone did not give this estimate, but its HCIZ
integral refinement does.

## 4. A minimal conditioning example

Even total positivity and terminality of the outside column do not bound
the inverse chart.  For \(0<h<1\), take

\[
 A_h=\begin{pmatrix}1&1&1\\1&1+h&2\end{pmatrix}.               \tag{4.1}
\]

Its ordered \(2\)-minors are

\[
 h,\qquad1,\qquad1-h,                                        \tag{4.2}
\]

all positive.  Choose the first two columns as \(B_0\) and the last as
the terminal outside column.  Replacing the second base column gives

\[
 \frac{D_{\{1,3\}}}{D_{\{1,2\}}}=\frac1h.                      \tag{4.3}
\]

Hence a lowest ordered totally positive base can be arbitrarily poorly
conditioned.  In the actual frequency problem polynomial gap bounds make
\(-\log h=O(\log T)\), but an \(N\)-dimensional replacement ratio may
accumulate \(N\) such contributions.  Proving that this costs only
\(O(N\log T)=O(T\log T)\), rather than a quadratic ledger, is plausible
but remains a theorem to be supplied.

## 5. Does Siegel selection force another base?

No.  Since \(A_{B_0}\) is invertible, a nonzero kernel vector cannot have
all outside coordinates zero:

\[
 c_{E_0}=0\Longrightarrow A_{B_0}c_{B_0}=0
 \Longrightarrow c=0.                                         \tag{5.1}
\]

Thus every nonzero Siegel vector has a nonzero free-coordinate vector
\(u=c_{E_0}\), and the fixed chart (3.2) is algebraically valid.  Siegel's
lemma does not require changing bases.

What it also does not provide is a lower comparison between
\(\|u\|_\infty\) and \(\|c\|_\infty\).  If the largest coefficient lies
in \(B_0\), (3.5) loses \(\rho_{B_0}\).  Solving for \(c_{B_0}\) from a
chosen small \(u\) likewise introduces the height and denominators of
\(A_{B_0}^{-1}A_{E_0}\).  Hence fixing the lowest base is compatible with
Siegel selection but does not make its height free.

Finally,

\[
 vc=\sum_{e\in E_0}u_eR_e^{B_0}.                               \tag{5.2}
\]

All \(R_e^{B_0}\) are terminal and have controlled oriented signs, but
the algebraic coefficients \(u_e\) have no common sign.  Cancellation in
(5.2) is the separate residual-linear-form obstruction of Notes
1686--1687.

## 6. Corrected route statement

The lowest-frequency chart produces a real simplification:

1. prove terminal estimates only for the fixed family
   \(R_e^{B_0}\), \(e\in E_0\), rather than for every base;
2. prove one fixed-base conditioning estimate (3.6);
3. control the low-height linear form (5.2).

So arbitrary base exchange is not intrinsically required at the Ferrers
edge.  Replacement Pluecker ratios remain required only for conditioning
the one chosen chart.  This corrects the overstrong quantifier in Notes
1684 and 1698 without claiming that terminal insertion alone closes the
proof.

## 7. Checks

`tools/check-lowest-frequency-chart.py` verifies that a lowest ordered
base makes every outside insertion terminal, checks the exact chart and
replacement-minor formulas, confirms (5.1), and verifies the totally
positive ill-conditioning family (4.1)--(4.3).

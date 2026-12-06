# Note 1919. Offset pairing removes the column shift and leaves rank one

## 1. Pair \(P_{e+1}\), not \(P_e\), with \(D_e\)

In the monomialized leading matrix of Note 1917, let
\(0\le e<g\).  The \(P\)-row of degree \(e+1\) is

\[
 p^+_{e,r}
 =(-1)^{r+C-2-e}G_h(r+C-2-e).                         \tag{1.1}
\]

Introduce the full factorial row

\[
 d^*_{e,r}
 =(-1)^{r+C-2-e}F_h(r+C-2-e),\qquad r\ge0.            \tag{1.2}
\]

The actual effective \(D\)-row is truncated only at its first entry:

\[
 d_{e,0}=0,\qquad d_{e,r}=d^*_{e,r}\quad(r\ge1).       \tag{1.3}
\]

The compact-tail identity now gives, with no index shift,

\[
\boxed{
p^+_{e,r}
=e^{-1}d_{e,r}+E_h(r+C-2-e)
e^{-1}d^*_{e,0}\,\mathbf1_{r=0}.}                     \tag{1.4}
\]

This is stronger than the same-degree pairing of Note 1918.

## 2. Beta lifting leaves only an outer product

Let

\[
 H_{r,k}=B(r+b+k+1,q+1)
\]

and define

\[
\begin{aligned}
 X^+_{e,k}&=\sum_{r=0}^Lp^+_{e,r}H_{r,k},\\
 Y_{e,k}&=\sum_{r=0}^Ld_{e,r}H_{r,k},\\
 Z^+_{e,k}&=\sum_{r=0}^LE_h(r+C-2-e)H_{r,k}.
\end{aligned}
\]

Then (1.4) gives

\[
\boxed{
X^+_{e,k}-e^{-1}Y_{e,k}
=Z^+_{e,k}+e^{-1}u_eh_k,}                             \tag{2.1}
\]

where

\[
 u_e=d^*_{e,0},\qquad h_k=H_{0,k}.                    \tag{2.2}
\]

Thus the entire boundary correction is the outer product
\(e^{-1}u h^{\mathsf T}\), of rank one.

Since the \(D_e\)-rows occur in the same determinant, replacing every
\(P_{e+1}\)-row by \(P_{e+1}-e^{-1}D_e\) is an ordinary determinant-
preserving row operation over \(\mathbb R\).

## 3. The main paired block is STP

After reversing the \(e\)-order,

\[
 \mathcal Z^+
 =(Z^+_{e,k})_{0\le e<g,\ 0\le k<n}
\]

is strictly totally positive.  Indeed,

\[
 E_h(r+C-2-e)
 =\int_0^1x^{r+C-2-e}(1-x)^he^{x-1}\,dx
\]

is a strictly totally positive Hausdorff moment matrix after row
reversal, and \(H\) is a strictly totally positive beta moment matrix.
Cauchy--Binet preserves strict positivity.

The paired block is therefore exactly

\[
 \boxed{\mathcal Z^++e^{-1}u h^{\mathsf T}.}           \tag{3.1}
\]

## 4. The determinant expansion has only one boundary insertion

Let \(\mathcal M_0\) be the full leading-coefficient matrix after:

1. triangular Chebyshev monomialization;
2. the row replacements \(P_{e+1}\mapsto P_{e+1}-e^{-1}D_e\);
3. deletion of the outer-product boundary in (3.1).

Let \(\mathcal M\) retain that boundary.  Multilinearity and
\(\operatorname {rank}(u h^{\mathsf T})=1\) give

\[
\boxed{
\det\mathcal M
=\det\mathcal M_0
+e^{-1}\sum_{e=0}^{g-1}u_e\,\det\mathcal M_0[e\leftarrow h].} \tag{4.1}
\]

No term with two boundary-row insertions survives.  The original
exponential Cauchy--Binet sign problem has therefore collapsed to one
STP main determinant and at most \(g\) explicit cofactors.

Equivalently, whenever \(\mathcal M_0\) is invertible,

\[
 \det\mathcal M
 =\det\mathcal M_0
   \left(1+e^{-1}h^{\mathsf T}\mathcal M_0^{-1}\widetilde u\right), \tag{4.2}
\]

where \(\widetilde u\) is \(u\) embedded in the paired-row positions.

## 5. Revised arithmetic target

It is now enough to prove:

1. \(\det\mathcal M_0\ne0\), using its STP paired block and the unpaired
   factorial/compact rows;
2. the scalar in parentheses in (4.2) is nonzero;
3. the \(p\)-adic valuation of the \(g\) cofactor corrections in (4.1)
   is no smaller than the desired common content.

This is a rank-one determinant-lemma problem, rather than an arbitrary
tail-allocation problem.

Run

    python tools/check-note1919-offset-pairing-rank-one.py


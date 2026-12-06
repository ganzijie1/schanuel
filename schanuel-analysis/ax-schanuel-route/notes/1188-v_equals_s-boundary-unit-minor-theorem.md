# The `v=s` boundary unit-minor theorem

This closes the (v=s) local obstruction, subject only to the already
verified coefficient identity for the finite Toeplitz truncation.

## Statement

For (v=s), every Ferrers-stage restriction

\[
\beta_k:K_{k-1}\longrightarrow \mathbf Q^{E_k}
\]

is surjective. Moreover, it has a four-column minor equal to (1) after the
natural parity/degree normalization.

## Proof

At level (v=s) the active chart has exactly the two spine symbols

\[
g_0^{(s)}=H_s(tw),qquad
g_1^{(s)}=(1+t)^{-1}H_s(tw),qquad
H_s(z)=\left(\frac{e^z-1}{z}\right)^s.
\]

The factorization (H_s=H_1H_{s-1}) gives an explicit relation-compatible
pair for each radial translate. If (y_{a,u}) is the level-((s-1)) spine
column and (x_{a,u}^{(s)}) the level-(s) column, set

\[
x_{<s,a,u}=\Pi_B H_1(J)y_{a,u},qquad
x_{s,a,u}=x_{a,u}^{(s)}.
\]

The finite truncation identity

\[
\Pi_BH_1(J)\Pi_B=\Pi_BH_1(J)
\]

holds on every lower row because (J) only raises the radial/output index;
terms crossing (u=B-1) begin at (q\ge B). Therefore each pair is in the
exact relation kernel (K_0).

The constant coefficient of (H_1) is (1). Hence the four parity/degree
jets of the two spine pairs form the unit block

\[
D=I_2\otimes\begin{pmatrix}1&0\\ *&1\end{pmatrix},
\qquad \det D=1.
\]

The Hermite support rule sends a positive excess (r) by

\[
(Q_k+\epsilon,2s+j)\mapsto
(Q_k+\epsilon+r,2s+j+2r).
\]

For the (v=s) Ferrers blocks (E_k), every such term lies in a later
stage; there is no same-stage positive-excess term. Thus the matrix of the
raw relation-compatible spine pairs, ordered by increasing stage, is

\[
U=D+L,qquad L_{\ell k}=0\quad(\ell\le k).
\]

Since (D) is block diagonal and unimodular, (N=D^{-1}L) is strictly
block-lower-triangular and nilpotent. The finite inverse

\[
U^{-1}= (I-N+N^2-\cdots)D^{-1}
\]

exists over (mathbf Z). Applying its first (k) columns to the raw spine
relations kills all earlier blocks and leaves the (k)-th block equal to
the corresponding column of (D). These corrected columns lie in
(K_{k-1}), and their restriction to (E_k) spans all four coordinates.
Therefore (eta_k) is surjective and its pivot minor is (det D=1).

This is a finite induction; no global overlap dimension, Smith basis, or
genericity assumption is used.

## Consequence

The entire (v=s) boundary subcase has a unitriangular correction operator
and a nonzero coupled boundary determinant in every order. The remaining
local problem is only the (q=s-v>0) arm/flag case, where the current chart
has more than the two spine symbols and positive-excess terms can remain in
the same Ferrers stage.

The finite identity and support premises are checked exactly by
`tools/check-d2-closed-spine-lifts.py` and
`tools/check-d2-boundary-correction-factorization.py` for the recorded small
pages; the argument above supplies their all-order algebraic induction for
the (v=s) chart.

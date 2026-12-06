# Relation-compatible boundary packets (`v=s`)

## 1. Raw packets versus actual relation columns

At `v=s`, the two current-level spine symbols are

\[
g_0=H_s(tw),\qquad g_1=(1+t)^{-1}H_s(tw).
\]

Their radial translates have the desired unit two-column jet, but a raw
translate in the `v=s` source need not satisfy the finite relation

\[
R_s(x_{<s},x_s)=A_{<s}x_{<s}-A_sx_s=0.
\]

Therefore the raw columns cannot be used as actual packet lifts without a
correction in the lower Hermite levels.

## 2. Explicit relation-compatible construction

Let `K_{k-1}` be the exact relation space after the first `k-1` Ferrers
blocks have been killed, and let

\[
\beta_k:K_{k-1}\to\mathbf Q^{E_k}
\]

be restriction of the common image to `E_k`.  Choose any pivot minor of
`beta_k` and let `sigma_k` be its exact right inverse.  For the four basis
vectors `e_1,...,e_4` of `Q^{E_k}`, define

\[
\Theta_{k,i}=\sigma_k(e_i),\qquad i=1,\ldots,4.      \tag{1}
\]

These are relation-compatible by construction:

\[
R_s\Theta_{k,i}=0,
\qquad
\Theta_{k,i}|_{E_j}=0 (j<k),
\qquad
\Theta_{k,i}|_{E_k}=e_i.                              \tag{2}
\]

The remaining image of `Theta_(k,i)` lies in later stages.  Consequently,
with stages ordered increasingly, the complete common-image matrix of the
columns (1) is

\[
I+L,qquad L_{\ell k}=0\quad(\ell\le k).              \tag{3}
\]

In particular every `beta_k` is surjective whenever the pivot minor exists;
the diagonal block is exactly the identity.  To recover the chart-packet
normalization, replace the four basis vectors in (1) by

\[
D_k e_i,qquad
D_k=I_2\otimes\begin{pmatrix}1&0\\ *&1\end{pmatrix},
\]

which preserves relation compatibility and changes (3) to `D+L`.

## 3. What is genuinely closed

This gives a fully relation-compatible boundary construction once a local
right inverse of `beta_k` has been exhibited.  It proves the `D+L` shape
without using raw columns or a global dimension formula.  The strict
lower support follows from the exact Toeplitz shift inequality in
Note 1151.

For `s<=3`, the checker
`tools/construct-d2-corrected-packet-lifts.py` exhibits the required pivot
minors over `Q` at every stage; for `v=s` their determinants are `1`.

## 4. Remaining symbolic gap

The construction above is an explicit finite linear-algebra section, but
it does not yet give a closed formula for the correcting lower-level
columns in terms of the raw spine translates.  Thus it closes the
relation-compatibility problem computationally and proves the triangular
shape, while the all-`s` symbolic assertion that the prescribed raw spine
jets always admit such right inverses remains the final unsolved lemma.


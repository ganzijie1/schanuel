# Note 1965. The base row is an explicit Krein-graph regularity problem

## 1. Exact interpolation congruence

Fix (L=59N), (M=L-1), (s=7N), and positive endpoint weights

\[
 {\rho_{k+1}\over\rho_k}
 ={2L-k\over(L+s-k)(2L-k-1)}.
\]

For (v_m(k)=(1,k,\ldots,k^{m-1})), the zero-shift signed Gram matrix is

\[
 H_m=\sum_{k=0}^M(-1)^k\rho_kv_m(k)v_m(k)^T.
\]

Let (V_0=(v_m(k)^T)_{0\le k<m}), let (V_1) contain the remaining
rows, and put (C=V_1V_0^{-1}).  Since (V_0) is invertible,

\[
 \boxed{H_m=V_0^T\bigl(W_0+C^TW_1C\bigr)V_0,}             \tag{1.1}
\]

where (W_0=\operatorname{diag}((-1)^k\rho_k)_{k<m}) and (W_1)
is the analogous tail diagonal.  The entries of (C) are explicit
Lagrange extrapolation coefficients:

\[
 C_{k-m,j}=\ell_j(k)
 =(-1)^{m-1-j}{k\choose j}{k-j-1\choose m-1-j}
 \quad(k\ge m,\ 0\le j<m).                                \tag{1.2}
\]

In fact (1.2) is a diagonally scaled Cauchy matrix:

\[
 \boxed{
 |C_{k-m,j}|={m{k\choose m}{m-1\choose j}\over k-j}.}       \tag{1.3}
\]

The column sign in (1.2) is, up to one global sign, exactly the
fundamental symmetry (J_0).  Thus no moment determinant remains hidden
in the base-row problem, and the relevant totally positive matrix is a
specific Cauchy kernel rather than an arbitrary Vandermonde quotient.

There is also an exact Loewner form.  Put

\[
 a_k=(-1)^k\rho_k\left(m{k\choose m}\right)^2,
 \qquad F_m(z)=\sum_{k=m}^M{a_k\over k-z}.
\]

After removing the positive column factors ({m-1\choose j}), the tail
correction in (1.1) is the Loewner matrix

\[
 \boxed{
 \Lambda_{ij}=
 \begin{cases}
 \dfrac{F_m(i)-F_m(j)}{i-j},&i\ne j,\\[6pt]
 F_m'(i),&i=j.
 \end{cases}}                                               \tag{1.4}
\]

Indeed both cases equal
(sum_{k=m}^M a_k/((k-i)(k-j))).  Thus a rational
Nevanlinna/Pontryagin theorem for the explicit alternating-residue
function (F_m) would also prove the required inertia.

## 2. Krein-space form

Write (D_0=\operatorname{diag}(\rho_0,\ldots,\rho_{m-1})), let
(D_1) be the positive tail diagonal, and set

\[
 J_0=\operatorname{diag}((-1)^j)_{j<m},\qquad
 J_1=\operatorname{diag}((-1)^k)_{m\le k\le M},
\qquad B=D_1^{1/2}CD_0^{-1/2}.
\]

After one more positive congruence, (1.1) becomes

\[
 \boxed{\mathcal H_m=J_0+B^TJ_1B.}                         \tag{2.1}
\]

Consequently the desired base-row theorem is exactly

\[
 \operatorname{Inertia}(J_0+B^TJ_1B)
 =\operatorname{Inertia}(J_0).                             \tag{2.2}
\]

Equivalently, the graph ({(x,Bx)}) is a nondegenerate subspace of
the ambient Krein space with fundamental symmetry
(J_0\oplus J_1), and its positive and negative indices equal those of
the coordinate graph (B=0).  Formula (2.2) is also equivalent to the
odd-node compression having exactly (lfloor m/2\rfloor) eigenvalues
above (1/2).

This formulation separates the two structures that a proof must use:

1. (C) is the extrapolation matrix of the strictly totally positive
   consecutive-node Vandermonde system;
2. both domain and range carry alternating fundamental symmetries.

## 3. Why an ordinary norm perturbation is insufficient

A sufficient but wasteful condition for (2.2) is

\[
 \|B\|_2^2<1,                                               \tag{3.1}
\]

because then (|B^TJ_1B|_2<1).  Direct evaluation at the maximal
order (m=4N) gives

\[
 \|B\|_2^2\approx0.2949\ (N=1),\quad
 0.6748\ (N=2),\quad 1.1631\ (N=3),\quad1.7881\ (N=4).
\]

Hence absolute-value or Hilbert-space contraction estimates already
fail at (N=3).  This does not challenge (2.2): exact determinant
checks still have the required inertia.  It shows that cancellation
between the even and odd tail rows is essential.

Even the signed perturbation norm is not uniformly below one: at
(N=6,m=24), numerical evaluation gives
(|B^TJ_1B|_2\approx1.293).  Therefore the useful target is genuine
(J)-regularity, not a disguised small-norm argument.

## 4. The next theorem to seek

The remaining base-row problem has been reduced to the following
explicit statement.

> For (m\le4N), the weighted consecutive-node extrapolation matrix
> (1.2), with the hypergeometric ratios above, has a (J_0\)-regular
> graph in (J_0\oplus J_1).

Possible proof languages are a signed Neville elimination, a
Potapov (J)-contractive factorization, a generalized-Nevanlinna theorem
for the Loewner form (1.4), or a variation-diminishing theorem.  Any such argument must
retain the exact weight ratios: arbitrary decreasing weights do not
satisfy (2.2).

The checker verifies (1.1)--(1.2) exactly for small complete windows,
audits the inertia, and reproduces the failure of (3.1):

```text
python tools/check-note1965-krein-graph.py
```

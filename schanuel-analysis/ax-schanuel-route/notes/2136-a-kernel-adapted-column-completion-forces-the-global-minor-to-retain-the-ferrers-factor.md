# Note 2136. A kernel-adapted column completion forces the global minor to retain the Ferrers factor

## 1. Why full rank alone is insufficient

Note 2135 shows that a nonlinear logarithmic shear preserves the rank of a
complete interpolation packet.  But the determinant of a complete square
packet is itself shear-invariant.  Therefore a small Ferrers subdeterminant
can be bypassed by permutations using other columns unless the global
column basis is adapted to the prescribed Ferrers rows.

This note gives the exact basis adaptation.

## 2. Factor-preserving completion lemma

Let (K) be a field, let (V) be a finite-dimensional column space, and
let

\[
 A:V\longrightarrow U\oplus W                              \tag{2.1}
\]

be surjective, with (\dim U=k), (\dim W=m-k).  The component

\[
 A_U:V\to U                                                \tag{2.2}
\]

is the packet of the prescribed Ferrers rows.

Suppose (c_1,\ldots,c_k\in V) have images forming a basis of (U).  In
the application these are the Ferrers columns (X^\beta P), and Note 2134
gives

\[
 B=(A_Uc_1,\ldots,A_Uc_k),qquad\det B\ne0.                 \tag{2.3}
\]

Put (N=\ker A_U).  The restriction

\[
 A_W|_N:N\to W                                             \tag{2.4}
\]

is surjective.  Indeed, for (w\in W), surjectivity of (A) supplies
(v\in V) with (A(v)=(0,w)), and then (v\in N).

Choose (n_1,\ldots,n_{m-k}\in N) whose (W)-images form a basis.  In
the row split (U,W) and the column order (c,n), the selected global
minor is

\[
 \begin{pmatrix}
 B&0\\
 C&D
 \end{pmatrix},qquad \det D\ne0.                            \tag{2.5}
\]

Consequently

\[
 \boxed{\det A_{c,n}=\det B\,\det D.}                       \tag{2.6}
\]

No determinant permutation can bypass the Ferrers factor.

## 3. Insert the all-shape local formula

For the canonical Ferrers row/column order of Note 2134,

\[
 \det B
 =\left(\prod_{\alpha\in A}(\alpha+e_0)!\right)
   \varepsilon^{|A|},qquad
 \varepsilon=D_1P(L).                                      \tag{3.1}
\]

Thus the adapted global determinant satisfies

\[
 \boxed{
 \det A_{c,n}
 =\left(\prod_{\alpha\in A}(\alpha+e_0)!\right)
  (D_1P(L))^{|A|}\det D.}                                  \tag{3.2}
\]

The row and column sorting sign is still exactly the product of the two
permutation parities from Note 2134, multiplied by the chosen orientation
of the kernel basis (n_1,\ldots,n_{m-k}).

## 4. Arithmetic form over a number field

If the interpolation matrix has entries in a number field (E), all
spaces and maps above are defined over (E).  Gaussian elimination gives
an (E)-basis of (N), so the adapted determinant remains algebraic.
After clearing the original matrix denominators, a kernel vector can be
chosen from signed maximal minors of (A_U); hence its coordinates have
height bounded by

\[
 k\,h(A_U)+O(k\log k).                                      \tag{4.1}
\]

This coarse bound is not yet sufficient for the asymptotic interpolation
packet, because using an independent cofactor vector for every kernel
column may multiply the (k,h(A_U)) cost by (m-k).

The exact remaining arithmetic statement is therefore:

**Kernel lattice height (KLH).**  For the separated-weight interpolation
matrix, choose an integral/saturated basis of
(\ker A_U\) whose *total determinant height* is bounded by the height of
the Pluecker coordinate (\bigwedge^k A_U), plus (o(MH)), rather than by
((m-k)) independent cofactor bounds.

KLH is a standard-looking geometry-of-numbers/Smith-normal-form problem.
It is now the only obstruction to forcing every algebraic global minor to
retain the exact Ferrers tangent power.

## 5. Relation to existing interpolation theorems

The uniform interpolation theorem of arXiv:2611.30820 supplies the
surjectivity of (A).  Note 2135 transports it through the nonlinear
relation shear.  Note 2134 supplies the prescribed invertible block (B).
The factorization (2.6) therefore uses no new analytic hypothesis.

Once KLH is proved, the conjugate-tuple collision estimate of
arXiv:2611.39117 can be applied to (D), while (3.1) contributes the
additional squared/multilevel tangent saving.  This cleanly separates the
local relation factor from the ordinary labelled collision factor.

Run: `python tools/check-note2136-kernel-adapted-completion.py`


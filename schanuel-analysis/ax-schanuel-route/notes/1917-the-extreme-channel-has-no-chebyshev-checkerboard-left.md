# Note 1917. The extreme channel has no Chebyshev checkerboard left

## 1. Downward closure restores triangularity

The checkerboard obstruction of Note 1915 concerns arbitrary subsets of
the one-sided tail degrees.  The leading coefficient isolated in Note
1916 is different: it uses every \(P\)-degree

\[
 0,1,\ldots,p-1,\qquad p=n-g,
\]

and every core \(D\)-degree

\[
 1,2,\ldots,g.
\]

Both degree sets are downward closed.  Therefore the Chebyshev
connections are complete triangular changes of basis.

Put

\[
 R_e(t)=(1-t)^ht^{C-1-e}.
\]

For the \(P\)-rows, the diagonal of the change
\((R_0,\ldots,R_{p-1})\mapsto(P_0,\ldots,P_{p-1})\) is

\[
 1,1,2,2^2,\ldots,2^{p-2},
\]

and hence has determinant

\[
 2^{\binom{p-1}{2}}.                                  \tag{1.1}
\]

For the \(D\)-core, the diagonal is
\(1,2,\ldots,2^{g-1}\), with determinant

\[
 2^{\binom g2}.                                        \tag{1.2}
\]

Thus the effective-index matrix of Note 1916 factors as

\[
 \mathcal U_N=
 \begin{bmatrix}C_P&0\\0&C_D\end{bmatrix}
 \overline{\mathcal U}_N,                              \tag{1.3}
\]

where both connection matrices are integral triangular matrices and

\[
 \boxed{
 \det(C_P)\det(C_D)
 =2^{\binom{n-g-1}{2}+\binom g2}.}                    \tag{1.4}
\]

Consequently

\[
 \det(\mathcal U_N\mathcal H_N)\ne0
 \iff
 \det(\overline{\mathcal U}_N\mathcal H_N)\ne0.        \tag{1.5}
\]

There is no Chebyshev checkerboard cancellation left in this extreme
channel.

## 2. The remaining matrix is an explicit two-moment system

Define

\[
 G_h(v)=\sum_{\ell=0}^h\binom h\ell !(v+\ell),
\qquad
 F_h(v)=\sum_{\ell=0}^h\binom h\ell(v+\ell)!.
\]

The \(P\)-part of \(\overline{\mathcal U}_N\) is

\[
 \boxed{
 (\overline{\mathcal U}_N)_{P_e,r}
 =(-1)^{r+C-1-e}G_h(r+C-1-e),
 \quad0\le e<p,\ 0\le r\le L.}                        \tag{2.1}
\]

The \(D\)-part is

\[
 \boxed{
 (\overline{\mathcal U}_N)_{D_e,0}=0,\qquad
 (\overline{\mathcal U}_N)_{D_e,r}
 =(-1)^{r+C-2-e}F_h(r+C-2-e),}                        \tag{2.2}
\]

for \(0\le e<g\) and \(1\le r\le L\).

Hence the full-tail leading coefficient is now a mixed
derangement/factorial moment determinant followed by the positive beta
moment map.  The negative-parameter Charlier issue occurs only in the
\(G_h\)-block; the \(F_h\)-block is a positive Stieltjes moment block.

Combining Notes 1916 and 1917 gives

\[
\boxed{
[s^{n-g}]\Delta_N(s)
=\pm2^{g+\binom{n-g-1}{2}+\binom g2}
\det(\overline{\mathcal U}_N\mathcal H_N).}            \tag{2.3}
\]

## 3. Exact first-scale audit

At the first Catalan scale,

\[
 n=48,\qquad g=4,\qquad p=44,
\]

so

\[
 \binom{p-1}{2}+\binom g2
 =\binom{43}{2}+\binom42=903+6=909.
\]

For the first \(48\) effective-index columns, exact integer determinants
satisfy

\[
 \boxed{
 \det(\mathcal U_{1,[0,47]})
 =2^{909}\det(\overline{\mathcal U}_{1,[0,47]}).}      \tag{3.1}
\]

Both determinants are nonzero.  This verifies the complete triangular
reduction without using floating point arithmetic.

## 4. Revised all-scale target

The all-scale theorem no longer needs arbitrary Chebyshev-minor signs.
It is precisely

\[
 \operatorname {Row}(\overline{\mathcal U}_N)
 \cap\mathcal J_N=\{0\},                              \tag{4.1}
\]

with \(\overline{\mathcal U}_N\) given explicitly by (2.1)--(2.2) and
\(\mathcal J_N\) the high shifted-Jacobi space of Note 1916.

This is a two-measure multiple-orthogonality problem.  A viable proof can
now use one of:

1. an AT/Nikishin-system argument for the \(G_h/F_h\) pair;
2. the exact decomposition
   \(G_h=e^{-1}F_h+(-1)^vE_h\) and a block norm bound;
3. a spectral resultant between the mixed moment recurrence and the
   Jacobi differential operator.

Run

    python tools/check-note1917-extreme-channel-triangularization.py


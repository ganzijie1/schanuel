# Note 2255. The \(\log2\,\log3\) mixed kernel is exact but has rank two

## 1. Algebraic truncation under the hypothetical relation

Put

\[
 L_2=\log2,\qquad L_3=\log3,
\]

and suppose, for contradiction, that

\[
 c=L_2L_3\in\overline{\mathbf Q}.                 \tag{1.1}
\]

Use the algebraic logarithm truncations

\[
 x_N=\sum_{l=1}^N\frac{(1/2)^l}{l},qquad
 y_M=\sum_{l=1}^M\frac{(2/3)^l}{l},               \tag{1.2}
\]

so \(x_N\to L_2\), \(y_M\to L_3\).  Define the entirely algebraic
Cartesian kernel

\[
 F_{N,M}=x_Ny_M-c.                                 \tag{1.3}
\]

Writing \(t_N=L_2-x_N\), \(u_M=L_3-y_M\), the assumed relation gives

\[
 F_{N,M}=-L_2u_M-L_3t_N+t_Nu_M.                   \tag{1.4}
\]

Thus every entry is analytically small, although the displayed tail
decomposition contains transcendental coefficients.

## 2. Exact mixed minor removes those coefficients

For arbitrary indices \(N_0<N_1\), \(M_0<M_1\), the matrix
\((F_{N_i,M_j})_{i,j<2}\) equals

\[
 (x_{N_i})_i(y_{M_j})_j^t-c\,\mathbf1\mathbf1^t.
\]

Hence

\[
 \boxed{
 \det(F_{N_i,M_j})_{i,j<2}
 =-c\,(x_{N_1}-x_{N_0})(y_{M_1}-y_{M_0}).}        \tag{2.1}
\]

For consecutive indices this becomes

\[
 \boxed{
 \det\begin{pmatrix}
 F_{N,M}&F_{N,M+1}\\
 F_{N+1,M}&F_{N+1,M+1}
 \end{pmatrix}
 =-c\,rac{(1/2)^{N+1}}{N+1}
       \frac{(2/3)^{M+1}}{M+1}.}                  \tag{2.2}
\]

This is a genuine algebraic mixed kernel: the unwanted coefficients
\(L_2,L_3\) have disappeared, its sign is fixed when \(c>0\), and its
denominators are explicit Hilbert denominators.

## 3. Sharp rank obstruction

Unfortunately (1.3) is the sum of two rank-one matrices.  Therefore

\[
 \operatorname {rank}(F_{N,M})\le2                \tag{3.1}
\]

on every finite Cartesian grid, and all minors of order at least three
vanish identically.  Moreover the matrix of adjacent mixed minors is

\[
 C_{N,M}=-c\,a_Nb_M,qquad
 a_N=\frac{(1/2)^{N+1}}{N+1},quad
 b_M=\frac{(2/3)^{M+1}}{M+1},                     \tag{3.2}
\]

which itself has rank one.  Iterating the same Cartesian compound does
not create a growing nonzero determinant.

Thus the exact mixed identity solves coefficient elimination but not
quadratic amplification.  A width-\(H\) packet must introduce an
additional index not separable as a product of the \(N\)- and \(M\)-
increments—for example a coupled Hermite grade, labelled center, or
non-Cartesian cutoff wall.

## 4. General sparse-polynomial version

If

\[
 P(X,Y)=\sum_{r=1}^{R}c_rX^{a_r}Y^{b_r},           \tag{4.1}
\]

then the Cartesian evaluation matrix
\(P(x_N,y_M)\) has rank at most \(R\), because it is a sum of \(R\)
outer products.  Hence all Cartesian minors above the support size
vanish for purely tensor-rank reasons, independently of the relation
\(P(L_2,L_3)=0\).

This explains why the complete relation-ideal Ferrers determinant must
couple Taylor/Hermite grades to the Cartesian truncation indices.  A
plain evaluation tensor sees the monomial support rank, not the desired
relation-specific arithmetic germ.

## 5. Verification

Run `python tools/check-note2255-log2log3-mixed-kernel.py`.


# Note 1963. Lagrange extrapolation is a Cauchy--Loewner pencil, not a small tail

## 1. Diagonal interpolation block

Fix the zero-shift order (m), and use the Lagrange basis

\[
 \ell_j(k)=\prod_{0\le i<m, i\ne j}{k-i\over j-i},
 \qquad 0\le j<m.
\]

For the endpoint weight

\[
 {\rho_{k+1}\over\rho_k}
 ={2L-k\over(A-k-1)(2L-k-1)},
 \qquad A=66N+1,quad L=59N,                     \tag{1.1}
\]

the signed Gram matrix is

\[
 G_m=D_m+T_m,qquad
 D_m=\operatorname{diag}((-1)^j\rho_j)_{j<m},    \tag{1.2}
\]

\[
 T_m=\sum_{k=m}^{L-1}(-1)^k\rho_k
       \ell(k)\ell(k)^T.                         \tag{1.3}
\]

Thus the first (m) nodes have exactly the desired inertia
((\lceil m/2\rceil,\lfloor m/2\rfloor)).  The Newton basis
(\binom{k}{j}) gives the same decomposition after the unit lower
Pascal congruence; Lagrange coordinates merely diagonalize its initial
Neville block.

## 2. Absolute Loewner smallness fails sharply

A sufficient perturbative criterion would be

\[
 \left\||D_m|^{-1/2}
 \sum_{k\ge m}\rho_k\ell(k)\ell(k)^T
 |D_m|^{-1/2}\right\|<1.                         \tag{2.1}
\]

At the first tail node,

\[
 \ell_j(m)=(-1)^{m-1-j}\binom mj.
\]

The single (j=m-1) Rayleigh contribution is

\[
 c_{N,m}=m^2{\rho_m\over\rho_{m-1}}.             \tag{2.2}
\]

At the maximal target order (m=4N),

\[
 c_{N,4N}={16N^2(114N+1)\over(62N+1)(114N)}.    \tag{2.3}
\]

It already exceeds one at (N=4).  Hence no absolute tail-norm
argument around the first (m) nodes can reach the target wall.

## 3. Single-node signed Neville elimination also fails

Starting from (D_m), add the tail nodes one at a time.  The first
matrix-determinant-lemma factor is

\[
 F_{N,m}=1+(-1)^m\rho_m
 \sum_{j=0}^{m-1}{(-1)^j\binom mj^2\over\rho_j}.  \tag{3.1}
\]

If every such factor were positive, every rank-one update would
preserve inertia.  At the actual maximal order the first failure is

\[
 N=6,qquad m=24,qquad
 -0.072<F_{6,24}<-0.071.                         \tag{3.2}
\]

Here the update has positive sign.  Since its determinant factor is
negative, it removes one negative direction: the inertia changes from
((12,12)) to ((13,11)).  Thus a proof demanding positive scalar
Neville factors is false, not merely quantitatively weak.

The next node has negative sign and its scalar factor is also negative:

\[
 -3.70<F^{(2)}_{6,24}<-3.69.                     \tag{3.3}
\]

The two-node block factor is their product and satisfies

\[
 0.266<F^{[2]}_{6,24}<0.267.                     \tag{3.4}
\]

Thus the adjacent even--odd block restores the original inertia.  This
does not prove all blocks, but it identifies (2\times2), rather than
scalar, Neville elimination as the first viable scale.

## 4. The full extrapolation matrix is scaled Cauchy

For every (k\ge m), the exact extrapolation identity is

\[
 \boxed{
 |\ell_j(k)|=\binom kj\binom{k-j-1}{m-1-j}
 ={m\binom km\binom{m-1}j\over k-j}.}            \tag{4.1}
\]

Its column sign is ((-1)^{m-1-j}).  Put

\[
 a_k=m\binom km,qquad d_j=\binom{m-1}j,qquad
 \epsilon_j=(-1)^{m-1-j}.
\]

Then

\[
 \ell_j(k)=\epsilon_j{a_kd_j\over k-j}.          \tag{4.2}
\]

The tail evaluation matrix is therefore a diagonal scaling of the
Cauchy kernel (1/(k-j)), followed by one fixed checkerboard column
signature.  This is substantially stronger than a generic Lagrange
tail description.

## 5. Cauchy partial fractions give one Loewner matrix

Define the rational function

\[
 \mathcal F_m(x)=\sum_{k=m}^{L-1}
 {(-1)^k\rho_ka_k^2\over k-x}.                   \tag{5.1}
\]

Let (\mathcal L_m) be its Loewner matrix on
(0,1,\ldots,m-1):

\[
 (\mathcal L_m)_{ij}=
 \begin{cases}
 {\mathcal F_m(i)-\mathcal F_m(j)\over i-j},&i\ne j,\\
 \mathcal F_m'(i),&i=j.
 \end{cases}                                     \tag{5.2}
\]

Partial fractions and (4.2) give the exact factorization

\[
 \boxed{T_m=R_m\mathcal L_mR_m,qquad
 R_m=\operatorname{diag}(\epsilon_jd_j).}         \tag{5.3}
\]

Consequently

\[
 \boxed{R_m^{-1}G_mR_m^{-1}
 =\operatorname{diag}\left({(-1)^j\rho_j\over d_j^2}\right)
  +\mathcal L_m.}                                 \tag{5.4}
\]

This is the correct finite (J)-Loewner pencil.  Its displacement
rank is two:

\[
 (i-j)(\mathcal L_m)_{ij}=\mathcal F_m(i)-\mathcal F_m(j).    \tag{5.5}
\]

## 6. What remains

Equations (2.3) and (3.2) exclude both absolute smallness and scalar
positive-pivot induction.  Equation (5.4), however, retains all
checkerboard information and explains the paired recovery (3.4).

The precise next theorem is a (J)-regularity statement for the
Cauchy--Loewner pencil (5.4): adjacent even--odd Schur blocks must
preserve the alternating inertia, even when their two scalar Neville
factors are both negative.  Equivalently, one needs a continued
fraction or partial-fraction theorem for (5.1) that groups its
alternating residues in pairs.  The first pair is positive at the
tested actual scales, but this note does not claim the all-block
inequality.

Thus Newton/Lagrange interpolation has not proved the base row, but it
has reduced it from a dense Gram problem to one explicit diagonal plus
rank-two-displacement Loewner matrix and located the exact failure of
the two simpler inertia strategies.

Run

    python tools/check-note1963-lagrange-cauchy-loewner.py


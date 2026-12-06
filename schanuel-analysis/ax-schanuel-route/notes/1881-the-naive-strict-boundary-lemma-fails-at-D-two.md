# The naive strict boundary lemma fails at D=2

## 1. Verdict

The strict boundary lemma proposed in Note 1878 is false if “strict” means
that the staircase-normalized Schur tail (Z_D=T_DC_D^{-1}), in its
natural jet-window rows, induces the formal Ferrers matrix (H_D) modulo
two. The smallest counterexample is (D=2):

\[
H_2=\begin{pmatrix}1&0\\6&3\end{pmatrix}\equiv I_2\pmod2,         \tag{1.1}
\]

whereas exact Schur elimination gives

\[
T_2={1\over5}\begin{pmatrix}2&54\\-44&62\end{pmatrix},\qquad
Z_2={1\over5}\begin{pmatrix}1&54\\-22&62\end{pmatrix}
\equiv\begin{pmatrix}1&0\\0&0\end{pmatrix}\pmod2.                \tag{1.2}
\]

Thus ordinary finite-window projection is not strict for the input
(g)-layer filtration. The formal boundary theorem of Note 1878 remains
correct; what fails is its direct identification with the natural Schur
rows.

The corrected filtration must also put weights (0,1,\ldots,D-1) on the
output after an integral lower-triangular elimination. For (D=2),

\[
\begin{pmatrix}1&0\\22&1\end{pmatrix}Z_2
=\begin{pmatrix}1/5&54/5\\0&250\end{pmatrix}.                      \tag{1.3}
\]

After output weights (1,2) are removed, the diagonal is odd. In general,
existence of this integral output change is precisely PL2, and the exact
output weights are PL1. Therefore the corrected strictness assertion is
equivalent to the unresolved Pascal-LDU theorem; it cannot be assumed as
a shortcut to it.

## 2. Exact finite-window Stirling matrix

Let

\[
V(g)=-\log(1-g),\qquad
{V(g)^j\over j!}=\sum_{m\ge j}{m\brack j}g^{[m]},        \tag{2.1}
\]

where ({m\brack j}) is the unsigned Stirling number of the first kind.
Write

\[
\alpha_r=2^{r-1},\qquad
\beta_r=2^{r-2}(2^{r-1}-1)\quad(r\ge2),                 \tag{2.2}
\]

and put (\beta_0=\beta_1=0). In (g)-jet coordinates, the exact layer
matrices are

\[
\begin{aligned}
F^{g}_{n,j}
 &=\sum_{r=1}^{n-j}{n\choose r}\alpha_r{n-r\brack j},\\
G^{g}_{n,j}
 &=\sum_{r=2}^{n-j}{n\choose r}\beta_r{n-r\brack j}.    \tag{2.3}
\end{aligned}
\]

These formulas include every finite-window leakage term; no asymptotic or
infinite-matrix limit is being used.

Let (J_N) be the jet change from (V) to (g). Faà di Bruno, or direct
composition with (g(V)=1-e^{-V}), shows that (J_N) is lower triangular
with diagonal one and integral entries. Hence the complete initial-jet
determinant and every mixed determinant (K_{D,k}) are unchanged by this
row-coordinate change.

However, taking a middle row window does not commute with forming the
Schur complement. In particular, the top (D\times D) block of (F^g)
need not be a two-adic unit: for (D=2) it is

\[
\begin{pmatrix}2&2\\4&9\end{pmatrix},qquad\det=10.       \tag{2.4}
\]

The corresponding block in the original (V)-jet Schur decomposition has
odd determinant. This is the exact mechanism behind the failure of naive
strictness: a lower-unitriangular change on the complete jet flag can mix
rows across the later middle-window cut.

## 3. Corrected Rees statement

Let (Lambda_D=\mathbf Z_2^D) be the output lattice of (Z_D). A correct
strict boundary statement must assert the existence of a flag

\[
0=\Lambda^{-1}\subset\Lambda^0\subset\cdots\subset
\Lambda^{D-1}=\Lambda_D                                  \tag{3.1}
\]

and an integral unit lower-triangular basis change such that the (i)-th
graded output receives weight (2^i), while the boundary map on associated
graded spaces is the unit Ferrers map of Note 1878. In matrix terms this is

\[
Z_D=L_D\operatorname {diag}(u_0,2u_1,\ldots,2^{D-1}u_{D-1})U_D,
\quad u_i\in\mathbf Z_2^\times,                           \tag{3.2}
\]

with (L_D,U_D\) integral unit triangular. This is exactly Note 1875's
staircase LDU statement.

Thus the corrected filtration is mathematically sound but not a new proof:
constructing its integral output flag is the bordered-minor problem.

## 4. The invariant replacement: mixed tau packets

Although the Schur matrix is not coordinate-strict, the mixed determinant
of Note 1878 is coordinate invariant:

\[
\det K_{D,k}(f_2)=\det A_D\det T_D[k].                   \tag{4.1}
\]

The complete lower-unitriangular Stirling jet change has determinant one,
so it preserves the left side exactly. Consequently the safe form of the
leading-unit problem is the mixed-tau congruence

\[
2^{-k(D-1)}\det K_{D,k}(f_2)\in\mathbf Z_2^\times.       \tag{4.2}
\]

The formal Ferrers determinant of Note 1878 evaluates the constant
confluent boundary packet in (4.2). Positive-excess Stirling packets may
mix under the finite window, and proving that their total does not cancel
the constant unit is still required.

This determinant formulation avoids the false commutation between a jet
coordinate change and an internal Schur window. It is the appropriate
starting point for Desnanot--Jacobi or Plücker relations.

## 5. What is proved and what remains

Proved here for every order:

1. the exact Stirling convolution formulas (2.3);
2. complete initial-jet coordinate invariance;
3. the distinction between complete-flag invariance and middle-window
   Schur projection;
4. equivalence of corrected weighted strictness with the Pascal-LDU
   factorization.

Disproved: natural-row strictness (\operatorname {gr}(Z_D)=H_D), already
at (D=2).

Still open: constructing the integral output flag in (3.1), or proving the
coordinate-invariant mixed-tau unit congruence (4.2).

## 6. Reproducibility

Run `python tools/check-note1881-strict-boundary-counterexample.py`. It
verifies the exact Stirling matrices, complete jet-coordinate change,
the (D=2) counterexample, and the corrected weighted factorization.

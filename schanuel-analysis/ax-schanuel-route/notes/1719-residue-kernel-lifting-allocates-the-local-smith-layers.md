# Note 1719. Residue-kernel lifting allocates the local Smith layers

## 1. The local problem

Let

\[
 {\cal O}=K[\Theta]_{(\Theta)},\qquad {\cal F}=K(\Theta),
\]

and write a full-row-rank matrix in a fixed chart as

\[
 A=(B\;G),\qquad B\in{\cal O}^{N\times N},\quad
 G\in{\cal O}^{N\times L},\quad D=\det B\ne0.              \tag{1.1}
\]

Put \(Q=B^{-1}G\).  The free coordinates of an integral kernel vector are
not all of \({\cal O}^L\), but the congruence lattice

\[
 \Lambda=\{x\in{\cal O}^L:Qx\in{\cal O}^N\}.              \tag{1.2}
\]

If \(X\) is a basis matrix of \(\Lambda\), then

\[
 C=\binom{-QX}{X}                                          \tag{1.3}
\]

is a basis of the full integral kernel.  Thus the acceptance condition of
Notes 1717--1718 is exactly a construction of \(X\), not merely a short
formula for \(Q\).

## 2. Exact residue-kernel lifting algorithm

Set \(X_0=I_L\).  If \(QX_s\) is integral, stop.  Otherwise let \(-p_s<0\)
be the least Laurent exponent occurring in \(QX_s\), and let

\[
 R_s=[\Theta^{-p_s}](QX_s)\in K^{N\times L},\qquad
 r_s=\operatorname {rank}_K R_s.                           \tag{2.1}
\]

Choose \(U_s\in\operatorname {GL}_L(K)\) whose first \(L-r_s\) columns
are a basis of \(\ker R_s\).  Define

\[
 J_s=\operatorname {diag}(I_{L-r_s},\Theta I_{r_s}),\qquad
 X_{s+1}=X_sU_sJ_s.                                        \tag{2.2}
\]

This is not a heuristic Smith step.  For \(z\in{\cal O}^L\), the lowest
coefficient of \(QX_sz\) vanishes exactly when the constant term of \(z\)
lies in \(\ker R_s\).  Hence

\[
 \{z:QX_sz\in{\cal O}^N\}
 =U_sJ_s\{w:QX_sU_sJ_sw\in{\cal O}^N\}.                   \tag{2.3}
\]

Iterating (2.3) proves that, at termination,

\[
 \boxed{\Lambda=X_s{\cal O}^L.}                            \tag{2.4}
\]

If every pole of \(Q\) has order at most \(q\), then
\(\Theta^q{\cal O}^L\subseteq\Lambda\).  Consequently the process
terminates after at most \(qL\) units of rank increment, and

\[
 \nu_\Theta(\det X_s)=\sum_s r_s.                          \tag{2.5}
\]

This is the missing direction-by-direction allocation: at each Laurent
layer it scales only a complement of the coupled residue kernel.

## 3. The determinant is exactly \(D/\Delta\)

Let \(\Delta=\Delta_N(A)\).  There is an exact identification

\[
 {\cal O}^L/\Lambda
 \simeq (B{\cal O}^N+G{\cal O}^L)/B{\cal O}^N.              \tag{3.1}
\]

The two ambient cokernel lengths are respectively
\(\nu_\Theta(D)\) and \(\nu_\Theta(\Delta)\).  Therefore

\[
 \operatorname {length}({\cal O}^L/\Lambda)
 =\nu_\Theta(D)-\nu_\Theta(\Delta).                       \tag{3.2}
\]

Combining (2.4)--(3.2) gives

\[
 \boxed{\det X_s\sim D/\Delta\quad\hbox{in }{\cal O}.}    \tag{3.3}
\]

Thus (1.3) is a genuinely saturated local kernel basis and passes the
determinant test demanded in Note 1718.  Only the Laurent principal part of
\(Q\) is used: regular coefficients never enter a residue matrix.

For the high--low decomposition of Note 1717, the bounded Neumann sum
computes precisely this relevant principal part.  Feeding it into
(2.1)--(2.2) therefore completes the *formal local allocation step*.
It does not yet give the desired height estimate.

## 4. Minimal coupled example: columnwise pole clearing overcounts

Take \(N=L=2\), \(q\ge2\), and

\[
 B=\begin{pmatrix}1&0\\0&\Theta^q\end{pmatrix},\qquad
 G=\begin{pmatrix}0&0\\1&\Theta^{q-1}\end{pmatrix},
 \qquad
 Q=B^{-1}G=
 \begin{pmatrix}0&0\\\Theta^{-q}&\Theta^{-1}\end{pmatrix}. \tag{4.1}
\]

Here \(\Delta_2(A)=1\), \(D=\Theta^q\), and

\[
 \Lambda=\{(x_1,x_2):x_1+\Theta^{q-1}x_2\equiv0
                    \pmod {\Theta^q}\}.                   \tag{4.2}
\]

An exact basis is

\[
 X=\begin{pmatrix}-\Theta^{q-1}&\Theta^q\\1&0\end{pmatrix},
 \qquad \det X=-\Theta^q.                                 \tag{4.3}
\]

Clearing the two columns independently would instead use
\(\operatorname {diag}(\Theta^q,\Theta)\), of determinant
\(\Theta^{q+1}\).  It loses one factor because the two pole directions
cancel at the last residue layer.  Residue-kernel lifting finds this
cancellation automatically.

The example also separates two notions of depth.  There is no nontrivial
Schur-unit correction at all--one may regard \(I-E=I\)--yet the lifting
algorithm takes \(q\) rank-one residue rounds.  Thus the \(O_\delta(1)\)
number of Neumann powers in Note 1717 does not imply \(O_\delta(1)\) Smith
allocation rounds.  The former computes the principal part; the latter
solves its coupled congruences.

## 5. What is and is not gained

For the layer-separated Hermite chart, Notes 1716--1717 bound the pole
width by \(q=O(T/r)\) and give the relevant principal part using only
boundedly many Schur powers in the fixed-slack regime.  The algorithm above
then constructs the correct local lattice and proves
\(\det C_E\sim D/\Delta\) over the \(\Theta\)-DVR.

It does **not** prove that the matrices \(U_s\) have collectively additive
height \(O(T\log T)\).  Generic Gaussian elimination of the residue kernels
can pay for the same input at many of the at most \(qL\) rank increments.
The Pascal/displacement structure from Notes 1715 and 1712 must still be
used to compress those coupled kernel calculations.

Nor is (1.3) a basis over \(K[\Theta]\).  Its construction ignores every
prime away from \(\Theta\); the unit factors inverted in \({\cal O}\) may
have nonzero roots.  Global polynomial patching and the short residual
Bezout certificate remain open.  No global saturation or Schanuel
consequence is claimed.

Finally, the thin-boundary certificate of Note 1713 does not replace this
balanced-box construction.  That certificate is a pure \(X\)-polynomial of
degree \(ST\).  Although its individual height is short, it lies outside
the mixed low-bidegree \(r\times r\) box when \(r\asymp\sqrt{ST}\), and it
does not supply the selected-place gain required from a balanced auxiliary
function.

## 6. Exact checker

tools/check-residue-kernel-smith-allocation.py implements (2.1)--(2.2)
over exact rational Laurent functions.  It verifies the recursion invariant,
the determinant formula, and saturation on (4.1) for several \(q\), and
checks that independent pole clearing has the predicted extra index.

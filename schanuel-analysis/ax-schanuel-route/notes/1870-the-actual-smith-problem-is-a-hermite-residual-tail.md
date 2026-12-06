# The actual Smith problem is a Hermite residual tail

## 1. Exact result

Retain the notation of Note 1868.  Put

\[
 N_D=\left[
 \left(f{V^j\over j!}\right)^{(n)}(0),
 \left({f^2\over2}{V^j\over j!}\right)^{(n)}(0)
 \right]_{D\le n<3D,\ 0\le j<D}.
\]

Thus, after the layer-zero identity block has been eliminated, the actual
three-layer jet matrix is integrally equivalent to
\(I_D\oplus N_D\).  With the blocks of Note 1868, write

\[
 N_D=\begin{pmatrix}A_D&B_D/2\\ C_D&E_D/2\end{pmatrix},
 \qquad
 T_D={1\over2}\left(E_D-C_DA_D^{-1}B_D\right)={S_D\over2}.       \tag{1.1}
\]

Since \(\det A_D\) is odd, block elimination over \(\mathbf Z_2\) gives

\[
 \boxed{K_D^{(3)}\sim_{\mathbf Z_2}I_{2D}\oplus T_D.}             \tag{1.2}
\]

Here equivalence means multiplication on both sides by matrices in
\(\operatorname {GL}_{3D}(\mathbf Z_2)\).  Consequently, without assuming
any determinant formula, the non-unit two-primary Smith factors of the
actual system are exactly those of the single \(D\times D\) matrix \(T_D\).
If \(T_D\) is nonsingular and \(q_D\) is the largest Smith exponent, then

\[
 q_D=\min\{q:2^qT_D^{-1}\in\operatorname {Mat}_D(\mathbf Z_2)\}.   \tag{1.3}
\]

Thus the desired denominator theorem is now the precise cardinal-solve
statement

\[
 \boxed{2^{O(D\log D)}T_D^{-1}\text{ is two-adically integral}.}  \tag{1.4}
\]

Formula (1.2) is unconditional.  Formula (1.3) is conditional only on
nonsingularity, as it must be.  This note does **not** prove (1.4).

## 2. Proof of the integral equivalence

The derivatives of \(f^2\) are even: in the notation of Note 1868,

\[
 b_m=\sum_{k=0}^m{m\choose k}a_ka_{m-k}
\]

is even, by pairing \(k\) with \(m-k\); when \(m\) is even, the middle
term is \({m\choose m/2}a_{m/2}^2\), also even for \(m>0\).  Hence
\(B_D/2,E_D/2\) are integral.  Note 1868 proves that \(A_D\) is invertible
over \(\mathbf Z_2\).  The two block matrices

\[
 L=\begin{pmatrix}I&0\\-C_DA_D^{-1}&I\end{pmatrix},\qquad
 R=\begin{pmatrix}I&-A_D^{-1}B_D/2\\0&I\end{pmatrix}
\]

belong to \(\operatorname {GL}_{2D}(\mathbf Z_2)\), and direct multiplication
gives

\[
 LN_DR=\begin{pmatrix}A_D&0\\0&T_D\end{pmatrix}.
\]

Finally \(A_D\in\operatorname {GL}_D(\mathbf Z_2)\), proving (1.2).
This also sharpens the determinant reduction:

\[
 v_2(\det K_D^{(3)})=v_2(\det T_D)                         \tag{2.1}
\]

whenever either side is defined.  In particular the conjecture of Note
1868 is \(v_2(\det T_D)=D(D-1)\).

## 3. Hermite-residual interpretation

For each \(0\le j<D\), let \(x^{(j)}\in\mathbf Z_2^D\) be the unique solve

\[
 A_Dx^{(j)}=(B_D/2)e_j,
\]

and define

\[
 R_j(V)={f(V)^2\over2}{V^j\over j!}
       -f(V)\sum_{\ell=0}^{D-1}x_\ell^{(j)}{V^\ell\over\ell!}.     \tag{3.1}
\]

Then

\[
 R_j^{(n)}(0)=0\quad(D\le n<2D),
\qquad
 (T_D)_{rj}=R_j^{(2D+r)}(0)\quad(0\le r<D).              \tag{3.2}
\]

So \(T_D^{-1}\) is not an abstract Schur inverse: it is exactly the
cardinal interpolation solve for the next \(D\) jets of the \(D\) coherent
residuals which already vanish on the preceding \(D\)-jet window.  A proof
of (1.4) may therefore be sought by constructing cardinal combinations of
the \(R_j\), rather than by paying for the full adjugate of the original
\(3D\)-matrix.

This is also the correct place for a Pascal LDU argument.  The Pascal-like
block \(A_D\) costs no power of two at all; every two-primary denominator
is created in the passage from the zero window in (3.2) to its following
tail window.

## 4. What finite Smith computation says

Exact Smith computation for \(1\le D\le10\) gives

\[
 \boxed{q_D=D-1+v_2((D-1)!).}                              \tag{4.1}
\]

In the same range the complete two-primary Smith multiset of the actual
matrix agrees with that of the degenerate matrix of Note 1867 (including
unit factors).  Thus the evidence predicts the stronger linear estimate
\(q_D\le2D-2\), not merely (1.4).

Neither assertion in this section is used as an all-order theorem.  In
particular, equality of finite Smith data does not supply a square integral
change of columns.  The tempting substitution

\[
 f=g+g^2+{2^2g^3\over3!}+\cdots
\]

leaves the three-layer rectangle through its powers \(g^r\), \(r\ge3\).
This is the same boundary obstruction found in Note 1863.  A formal
coordinate change with integral coefficients therefore does not by itself
prove that the two finite Smith forms agree.

## 5. Strict conditional ledger

If the still-unproved identity

\[
 v_2(\det T_D)=D(D-1)                                    \tag{5.1}
\]

is assumed, integrality alone yields only

\[
 q_D\le D(D-1),                                          \tag{5.2}
\]

because the largest invariant-factor valuation is at most their sum.
This is quadratic and does not meet the balanced target.  Neither (5.1),
nor the leading-principal-minor pattern in Note 1868, automatically yields
an \(O(D\log D)\) inverse bound: one must control the codimension-one minors,
equivalently construct the cardinal solve (1.3).

Hence the genuine remaining statement is not “prove the determinant and
use an adjugate.”  It is the stronger tail-minor theorem

\[
 v_2(\det T_D)-\min_{i,j}v_2(\operatorname {cof}_{ij}T_D)
       =O(D\log D),                                      \tag{5.3}
\]

with the usual interpretation through all invariant factors.  The finite
data predict that the left side is exactly (4.1).

## 6. Reproducibility

Run

```text
python tools/check-note1870-actual-smith-tail.py
```

The checker verifies (1.1)--(3.2), the exact finite Smith data, and the
agreement with the degenerate system in the stated audit range.  It does
not promote the finite identities to an all-order proof.

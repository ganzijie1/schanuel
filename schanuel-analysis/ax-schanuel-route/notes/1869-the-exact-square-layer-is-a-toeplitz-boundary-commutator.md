# The exact square layer is a Toeplitz boundary commutator

## 1. Verdict

The Schur determinant isolated in Note 1868 admits a second exact
factorization.  After the standard factorial conjugation, let (T=T_f) be
the lower Toeplitz matrix for multiplication by the ordinary Taylor series
of (f), and split its first three (D)-blocks as
\[
 T=\begin{pmatrix}
 L&0&0\\ H_1&L&0\\ H_2&H_1&L
 \end{pmatrix}.
\]
If \(\widetilde S_D\) is the factorially conjugated Schur complement of
Note 1868, then
\[
 \boxed{\widetilde S_D=
 \bigl(H_1+[L,H_2H_1^{-1}]\bigr)H_1.}             \tag{1.1}
\]
Thus the second layer is not independent data: the identity (T_{f^2}=T_f^2)
removes it completely, leaving one finite-section boundary commutator.

This is a genuine structural reduction, but it does not yet prove
\(v_2(\det S_D)=D^2\).  The tempting next assertion that the commutator has
bounded rank is false: it already has rank two for (D=2), and exact
computation gives full rank (D) through (D=10).

There is also a useful one-parameter reformulation.  Put
\[
 g=1-e^{-V},\qquad f_x={e^{xg}-1\over x},\qquad f_0=g.
\]
Then the determinant is an even polynomial in (x), and its constant term
is the uniformly solved degenerate determinant.  The exact remaining
congruence can therefore be stated as
\[
 {\det K_D(f_{2z})\over2^{D(D-1)}}\in
 1+2z^2\mathbf Z_2[z].                            \tag{1.2}
\]
Formula (1.2) would immediately prove the actual (x=2) theorem.  It is
verified in small exact cases, but an all-(D) proof is still missing.

## 2. Block multiplication proves the factorization

Write ordinary Taylor coefficients (c_n=a_n/n!), where
(a_n=f^{(n)}(0)).  Conjugating the derivative matrix by row factors
(1/n!) and column factors (j!) changes every block into a Toeplitz
block.  The relevant part of multiplication by (f) is therefore
\[
 T=\begin{pmatrix}L&0&0\\H_1&L&0\\H_2&H_1&L\end{pmatrix}.
\]
Since multiplication by (f^2) is (T^2), the four blocks in the
two-by-two tail matrix are
\[
 A=H_1,\quad B=H_1L+LH_1,\quad C=H_2,
 \quad E=H_2L+H_1^2+LH_2.                         \tag{2.1}
\]
Consequently
\[
\begin{aligned}
 \widetilde S_D
 &=E-CA^{-1}B\\
 &=H_1^2+LH_2-H_2H_1^{-1}LH_1\\
 &=\bigl(H_1+LH_2H_1^{-1}-H_2H_1^{-1}L\bigr)H_1,
\end{aligned}
\]
which is (1.1).  The cancellation of (H_2L) is precisely where the exact
square relation is used.  An arbitrary filtered second layer does not have
this cancellation, in agreement with the counterexample in Note 1863.

The finite-section boundary is essential.  Although (L) is lower
Toeplitz, (H_2H_1^{-1}) is not a lower Toeplitz polynomial in the nilpotent
shift.  Hence their commutator need not have the usual rank-two displacement
form.  Direct exact ranks are (2,3,\ldots,10) for (D=2,3,\ldots,10).

## 3. Exact parameter recurrence and parity

Let (a_n(x)=f_x^{(n)}(0)).  From
\[
 f_x'=e^{-V}(1+xf_x)
\]
one gets the integral recurrence
\[
 a_{n+1}(x)=(-1)^n+x\sum_{k=0}^n{n\choose k}
             (-1)^{n-k}a_k(x).                   \tag{3.1}
\]
The square layer is the exact binomial convolution
\[
 b_n(x)=\sum_{k=0}^n{n\choose k}a_k(x)a_{n-k}(x). \tag{3.2}
\]
In the divided-power (g)-coordinate these same correlations are
\[
 f_x=\sum_{r\ge1}x^{r-1}g^{[r]},\qquad
 {f_x^2\over2}=\sum_{r\ge2}(2^{r-1}-1)x^{r-2}g^{[r]}. \tag{3.3}
\]

To prove parity in (x), use instead the exponential layers
\(1,E,E^2\), (E=e^{xg}).  Replacing (x) by (-x), and then multiplying
every column by the common unit (e^{2xg}), changes these layers to
\(E^2,E,1\).  Multiplication of all (3D) functions by a common analytic
unit (h) multiplies their initial Wronskian by (h(0)^{3D}=1).  Reversing
the first and third (D)-column blocks contributes ((-1)^{D^2}=(-1)^D).
Finally, the triangular change from (1,E,E^2) to
\(1,f_x,f_x^2/2\) has determinant (1/(2x^3)) for each (j).  The sign
from ((-x)^{-3D}) cancels the block-reversal sign.  Therefore
\[
 \boxed{\det K_D(f_{-x})=\det K_D(f_x).}           \tag{3.4}
\]

At (x=0), Note 1863 gives
\[
 \det K_D(f_0)=\pm2^{D(D-1)}.                     \tag{3.5}
\]
Thus (1.2) is exactly the assertion that every positive even-degree packet
acquires one additional factor of two after the substitution (x=2z).
It is narrower than a generic filtered-deformation lemma.

## 4. Two stronger shortcuts are false

Coefficientwise content before substituting (x=2z) is already false for
(D=2).  With
\(Q_D(x)=2^{-D(D-1)}\det K_D(f_x)\), exact calculation gives
\[
 Q_2(x)=x^6+{9\over4}x^4+6x^2+1.                 \tag{4.1}
\]
Nevertheless
\[
 Q_2(2z)=64z^6+36z^4+24z^2+1\equiv1\pmod2.      \tag{4.2}
\]
So one must retain the scale (x=2z); the stronger claim
\(Q_D(x)\in\mathbf Z[x]\) cannot be used.

A direct lattice comparison with the degenerate matrix also fails.  If
\(K_D(0)\) and (K_D(2)\) are the two full jet matrices, then
\(K_D(0)^{-1}K_D(2)-I\) is two-adically integral for (D\le2), but at
(D=3) its entry in zero-based position ((1,8)) is
\[
 -{315\over4}.
\]
Hence the actual lattice is not an identity-mod-two perturbation of the
degenerate lattice.  A proof of (1.2) must work on determinant/Fitting
packets, not entrywise on the comparison matrix.

## 5. Remaining induction target

Equations (1.1) and (1.2) give two precise routes; the second is a
coefficientwise strengthening of the single specialization needed at
\(z=1\):

1. control the determinant of the finite Toeplitz boundary commutator in
   (1.1), retaining its full rank; or
2. prove that every positive (z^{2m})-packet in (3.3), after the exact
   square-layer cancellations, has valuation at least (D(D-1)+1).

The second form has the advantage that the constant packet is exactly the
three-node confluent Vandermonde already proved in Note 1863.  Neither the
generic filtered bounds nor entrywise Smith comparison proves the required
extra factor.  Uniform nonvanishing of the actual three-layer determinant
therefore remains open.

## 6. Reproducibility

Run

```text
python tools/check-note1869-toeplitz-boundary-homotopy.py
```

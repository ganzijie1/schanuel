# Every finite Hasse prolongation of two adjacent Padé levels is a unit gauge

## Status

- **THEOREM:** two adjacent Padé residuals are a `GL_2` change of the elementary frame `(1,y)` on the punctured chart away from `2`.
- **THEOREM:** every finite Hasse prolongation of this change of frame is invertible with unit determinant.
- **BARRIER:** scalar Padé plus arbitrarily high Hasse order is algebraically gauge-equivalent to the original coordinate frame and cannot remove the radial terminal factorial.
- **REDUCTION:** the next candidate must be a genuinely multi-exponential Hermite--Padé Schur complement involving the circuit cofactor, not another scalar-level stack.

## 1. The adjacent coefficient matrix is invertible

Use the residuals of Note 786 and set `m=n-1`.  They satisfy

\[
 \begin{pmatrix}L_n\\L_m\end{pmatrix}
 =A_n(x)\begin{pmatrix}1\\y\end{pmatrix},
 \qquad
 A_n=\begin{pmatrix}-P_n&Q_n\\-P_m&Q_m\end{pmatrix}. \tag{1}
\]

Its determinant is

\[
 \det A_n=-(P_nQ_m-Q_nP_m)
          =2(-1)^n x^{2n-1}.                       \tag{2}
\]

Over

\[
 R=\mathbb Z[1/2,x,x^{-1},y,y^{-1}],
\]

equation (2) is a unit.  Hence `A_n belongs to GL_2(R)` and

\[
 \begin{pmatrix}1\\y\end{pmatrix}
 ={1\over\det A_n}
 \begin{pmatrix}Q_m&-Q_n\\P_m&-P_n\end{pmatrix}
 \begin{pmatrix}L_n\\L_m\end{pmatrix}.            \tag{3}
\]

Thus the small selected complex values of `L_n,L_m` describe an
archimedeanly ill-conditioned algebraic basis, not a new sublattice.

## 2. Hasse prolongation preserves invertibility

Let `D^[r]` be Hasse derivatives in any etale circuit parameter and retain
orders `0,...,T`.  The Leibniz rule gives

\[
 D^{[r]}(A_nv)=\sum_{s=0}^rD^{[s]}A_n,D^{[r-s]}v.   \tag{4}
\]

Consequently the prolonged map from the jet packet of `v=(1,y)^t` to that
of `(L_n,L_m)^t` is block lower triangular:

\[
 J_T(A_n)=
 \begin{pmatrix}
 A_n&0&\cdots&0\\
 D^{[1]}A_n&A_n&\cdots&0\\
 \vdots&\vdots&\ddots&\vdots\\
 D^{[T]}A_n&D^{[T-1]}A_n&\cdots&A_n
 \end{pmatrix}.                                     \tag{5}
\]

Therefore

\[
 \boxed{\det J_T(A_n)=(\det A_n)^{T+1}.}            \tag{6}
\]

This is a unit in `R` for every finite `T`.  The inverse is the Hasse
prolongation of (3), equivalently the same triangular construction applied
to `A_n^{-1}`.

No factorial occurs in (5): Hasse coordinates make the jet product rule
integral.  Conversely, any factorial seen after changing to ordinary
derivatives is a coordinate charge and disappears on returning to the
primitive Hasse lattice.

## 3. Failure to interact with the radial terminal factorial

The terminal factor `product S_i!` in Notes 271 and 319 arises only after
contracting a large residual jet packet against the radial interpolation
conditions.  Equations (5)--(6) act *before* that contraction and are an
automorphism of its source lattice.  Hence they preserve every Fitting
ideal of the contracted map.

It follows that neither of the following can improve the terminal slope:

1. taking more consecutive scalar Padé levels;
2. applying arbitrarily many cofactor-Hasse jets to a fixed adjacent pair.

Both operations remain a unit gauge on the punctured chart.  The bounded
prime `2` is fixed and contributes only `O(T)`, never the required positive
quadratic surplus.

## 4. Required structural upgrade

The next possible object must cease to be a square scalar exponential
frame.  A natural candidate is a simultaneous Hermite--Padé system for

\[
 1,e^{x_1},\ldots,e^{x_n},                          \tag{7}
\]

or for the radial family `1,e^(a_1 lambda),...,e^(a_n lambda)`, followed by
a Schur complement against the circuit cofactor line.  To avoid the same
no-go it must satisfy both:

- after localizing all obvious generalized Vandermonde minors, the cofactor
  contraction is still nonsplit;
- its positive Fitting divisor is absent when the logarithmic circuit
  defect is set to zero.

If the full Hermite--Padé coefficient matrix becomes a unit frame before
the cofactor quotient, that construction is again only a gauge.  The next
calculation must therefore target the *non-square cofactor Schur
complement*, not the determinant of the pure approximation frame.


# The marked Cartan chain has a uniform residual quotient metric

## Status

- **THEOREM:** at `mu=0`, the marked chain receiver has a canonical integral
  left cokernel vector of norm one, uniformly in the number of blocks.
- **THEOREM:** all nonzero singular values of the residual-free row block lie
  between `6` and `8`; the first residual singular coefficient lies between
  `sqrt(48/49)` and `1`.
- **POSITIVE ADVANCE:** the residual quotient metric has no level-growing
  selector cost.  This is stronger than the abstract high-Fitting quotient
  of Notes 848--851 because the geometric endpoint marking supplies a
  canonical integral left selector.
- **CAUTION:** the primitive right kernel vector has height `q log 7`; a
  scalar determinant or source principalization pays that cost back.

## 1. Residual-free marked chain

Let `J_q(mu)` be the matrix of Note 873.  At `mu=0`, its first `q` rows are

\[
 r_i=7e_i+e_{i+1},
 \qquad0\le i<q,                                          \tag{1.1}
\]

and its last row is zero.  Hence

\[
 w=e_{q+1}^*                                              \tag{1.2}
\]

is a canonical left cokernel generator.  It is integral, primitive, and has
Euclidean norm one for every `q`.

## 2. Uniform transverse spectrum

Let `R_q` be the `q by (q+1)` matrix with rows (1.1).  Its Gram matrix is

\[
 R_qR_q^*=
 \begin{pmatrix}
 50&7&&0\\
 7&50&\ddots&\\
 &\ddots&\ddots&7\\
 0&&7&50
 \end{pmatrix}.                                           \tag{2.1}
\]

The eigenvalues are

\[
 \lambda_k=50+14\cos\frac{k\pi}{q+1},
 \qquad1\le k\le q.                                     \tag{2.2}
\]

Therefore

\[
 36<\lambda_k<64,
 \qquad6<\sigma_k(R_q)<8.                                \tag{2.3}
\]

All nonresidual directions remain uniformly conditioned as the Airy/Cartan
depth grows.

## 3. Residual singular coefficient

A right kernel vector of `J_q(0)` is

\[
 v_q=(7^{-q},-7^{-(q-1)},\ldots,(-1)^q)                  \tag{3.1}
\]

up to an overall sign/order convention.  Normalizing the last coordinate to
one gives

\[
 \|v_q\|^2=\sum_{j=0}^q7^{-2j}
 =\frac{1-49^{-(q+1)}}{1-1/49}.                           \tag{3.2}
\]

The perturbation from `J_q(0)` to `J_q(mu)` is

\[
 \mu e_{q+1}e_{q+1}^*.
\]

Standard simple-singular-value perturbation, using the left vector (1.2),
gives

\[
 \sigma_{\rm res}(J_q(\mu))
 =\frac{|\mu|}{\|v_q\|}+O(|\mu|^2).                      \tag{3.3}
\]

Thus

\[
 \sqrt{\frac{48}{49}}\,|\mu|
 \le\frac{|\mu|}{\|v_q\|}\le|\mu|,                    \tag{3.4}
\]

uniformly in `q`.

## 4. Source versus quotient height

Clearing denominators in (3.1) gives the primitive integral right kernel

\[
 (1,-7,7^2,\ldots,(-7)^q),                               \tag{4.1}
\]

whose height is `q log 7+O(1)`.  Therefore a proof which chooses a global
source kernel vector or principalizes the determinant pays the full growing
cost.

By contrast, the quotient functional (1.2) is fixed and integral.  The
Fitting/quotient formulation of the receiver can retain the bounded metric
(3.4) without choosing (4.1).  This identifies exactly why the endpoint
marking matters: it supplies the bounded global selector missing from the
unmarked intrinsic quotient in Note 851.

## 5. Remaining comparison

The receiver's own metric gate is now explicit.  The unresolved theorem is
to show that the actual marked Dwork--Airy/Padé complex maps strictly to this
quotient metric with only `O(L log L)+O(1)` distortion and with no hidden
source-kernel principalization.  If the comparison instead uses (4.1), the
apparent finite gain is cancelled.


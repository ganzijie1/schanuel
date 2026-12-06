# The full framed Airy extension has an algebraic companion model

## Status

- **THEOREM:** cyclic normalization algebraizes not only the Airy quotient
  but the full marked boundary--Airy Frobenius extension together with its
  declared return framing.
- **THEOREM:** in this model the Yoneda entry is literally `1`, while two
  consecutive normalized return differences are exactly the algebraic
  companion power `C^T`.
- **THEOREM:** the model retains the weight-`1/2` archimedean bound and the
  `1/3,2/3` finite Smith layers; no level-dependent analytic gauge remains.
- **CONSEQUENCE:** the finite and metric core of `FIL-COMP_(L,T)` is an
  explicit algebraic matrix, not merely an abstract ideal-valued receiver.
- **OPEN:** attach the algebraic Plücker boundary packet of Note 842 to this
  framed model by a global chain map on the circuit.

## 1. Cyclic normalization of the framed extension

At a good fibre write the marked relative Frobenius, after the neutral
boundary twist, as

\[
 \Phi=\begin{pmatrix}1&c\\0&F\end{pmatrix},        \tag{1.1}
\]

where `F` is rank two and the declared return is the first coordinate. Put

\[
 K_0=\binom{c}{cF}.                                \tag{1.2}
\]

Cyclicity says that `K_0` is invertible. In the quotient basis dual to the
row basis `K_0`, one has

\[
 cK_0^{-1}=(1,0),
 \qquad K_0FK_0^{-1}
 =C=\begin{pmatrix}0&1\\-\delta&\tau\end{pmatrix}, \tag{1.3}
\]

where `tau=tr(F)` and `delta=det(F)`. Therefore the full framed object is
locally isomorphic, up to the fixed integral comparison ideal of `K_0`, to

\[
 \boxed{
 \widehat\Phi=
 \begin{pmatrix}
 1&1&0\\
 0&0&1\\
 0&-\delta&\tau
 \end{pmatrix}.}                                  \tag{1.4}
\]

All entries lie in the algebraic exponential-sum field `Q(zeta_p)`. The
upper-right entry `1` is the primitive marked Yoneda class; it has not been
created by a Smith-basis denominator.

## 2. Exact return differences

Let

\[
 \ell=(1,0,0),
 \qquad i=(1,0,0)^t.                               \tag{2.1}
\]

The normalized framed return commutator is

\[
 \kappa_T=\ell\widehat\Phi^T-\ell.                 \tag{2.2}
\]

Since the boundary multiplier is one,

\[
 \kappa_{T+1}-\kappa_T
 =(0,(1,0)C^T).                                    \tag{2.3}
\]

Stacking two consecutive differences gives

\[
 \boxed{
 \begin{pmatrix}
 (1,0)C^T\\(1,0)C^{T+1}
 \end{pmatrix}=C^T,}                              \tag{2.4}
\]

because the first two Krylov rows of the row companion are `(1,0)` and
`(0,1)`. Thus the full nonsplit framed extension exposes exactly the same
companion matrix as Note 838, with no additional determinant or gauge.

## 3. Metric and Fitting consequences

Purity gives

\[
 \log\|\widehat\Phi^T\|_\infty
 \le\frac12T\log q+O(\log T),                     \tag{3.1}
\]

because the boundary accumulation is a geometric sum of the weight-`1/2`
companion powers. At the chosen ordinary place, the two-row return block in
(2.4) has Smith exponents

\[
 T/3+O(1),\qquad2T/3+O(1).                         \tag{3.2}
\]

Most importantly, (1.4) and (2.4) coexist in one matrix: the primitive
extension entry and the high-slope quotient no longer come from separately
assembled modules. The only comparison loss is the fixed content of `K_0`
at the chosen fibre, already bounded in Notes 806 and 808.

## 4. Remaining boundary attachment

The three-channel Padé sections give an algebraic boundary row and two Airy
input columns. Composing their finite-place frame with (1.4) is now an
ordinary algebraic matrix operation and preserves the unit Yoneda entry.
At the complex place, however, one must use the Plücker row operation of
Note 842 so that the boundary determinant is an algebraic small-jet packet.
Constructing one global chain map that has both descriptions is the
remaining part of `FIL-COMP_(L,T)`.


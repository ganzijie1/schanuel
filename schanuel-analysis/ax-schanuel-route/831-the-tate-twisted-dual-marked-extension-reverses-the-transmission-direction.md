# Dualization reverses both the transmission direction and the relative slope

## Status

- **THEOREM:** dualizing the marked Airy extension turns the boundary line
  into a quotient and the original return row into the Frobenius Bockstein of
  a boundary lift.
- **BARRIER:** the Airy slopes simultaneously change sign. Tensoring by any
  Tate object shifts the boundary and Airy slopes equally, so after boundary
  normalization the relative slopes remain negative.
- **CORRECTION:** the dual/Tate construction fixes the arrow direction but
  cannot create positive finite-place divisibility from a boundary Padé
  residual.
- **REDUCTION:** the original extension must be used in its natural direction:
  an algebraic small vector must first be placed in the Airy quotient, and
  the original return row then carries it to the boundary residual line.

## 1. Original block

Write

\[
 \Phi=\begin{pmatrix}a&c\\0&F\end{pmatrix}
\]

on (L_{\rm bd}\oplus M_{\rm Airy}\), where (a\) has slope zero and the
slopes of (F\) are (\lambda_1=1/3\), (\lambda_2=2/3\). The normalized
return from an Airy input to the boundary has consecutive term

\[
 a^{-N-1}cF^N,
\]

and therefore positive relative slopes (\lambda_1,\lambda_2\).

## 2. Dual block and the sign reversal

In the order (M^{\vee}\oplus L^{\vee}\),

\[
 \Phi^{\vee}=(\Phi^{-1})^t
 =\begin{pmatrix}
 F^{-t}&-F^{-t}c^ta^{-1}\\
 0&a^{-1}
 \end{pmatrix}.                                      \tag{2.1}
\]

The boundary is now a quotient, but the Airy-dual slopes are
(-\lambda_1,-\lambda_2\). A boundary lift acquires an Airy-dual Bockstein
with these negative relative slopes.

Tensor by a Tate object of slope (s\). The submodule slopes become
(s-\lambda_i\), while the boundary quotient has slope (s\). Normalizing by
the boundary Frobenius subtracts (s\), leaving

\[
 (s-\lambda_i)-s=-\lambda_i.                    \tag{2.2}
\]

Thus no Tate convention repairs the relative sign. For (s=1\), the absolute
submodule slopes are (1/3,2/3\), but the boundary quotient simultaneously
costs slope (1\); counting only the former is a product-formula error.

## 3. Correct remaining interface

Dualization remains a useful description of the extension class, but not a
positive-slope transmitter. The legal positive direction is the original
one:

\[
 \text{Airy quotient vector}
 \xrightarrow{\ cF^N\ }
 \text{boundary residual line}.
\]

Therefore the Padé/Hermite algebraic carrier must be lifted into the Airy
quotient before Frobenius iteration. Constructing that same-coefficient lift,
with complex boundary equal to (y\exp(-x)-1\), is the unresolved bridge.


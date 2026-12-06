# The cyclic Airy row produces the filtered slope pair

## Status

- **THEOREM:** in the ordinary cubic diagonal slope model, a cyclic integral
  return covector produces consecutive rows with Smith valuations (N) and
  (2N), up to fixed constants.
- **THEOREM:** if the minimal-slope coordinate of the return covector is a
  unit, it supplies a primitive upper-right coefficient for the filtered
  cyclic receiver of Note 819.
- **REDUCTION:** after the first theta quotient is identified with the
  minimal-slope line, the local Airy part satisfies all finite-place
  conditions of the desired Yoneda comparison.
- **OPEN:** prove that this minimal-slope line is globally the theta/circuit
  first quotient, rather than only a selected local Airy line.

## 1. Explicit slope model

Let (mathcal O) be a DVR with uniformizer (arpi), and take

\[
 F=\operatorname{diag}(\varpi,\varpi^2),
 \qquad c=(u,v),
 \qquad u,v\in\mathcal O^\times.
\]

The consecutive return block is

\[
 K_N=\begin{pmatrix}cF^N\\cF^{N+1}\end{pmatrix}
 =\begin{pmatrix}
 u\varpi^N&v\varpi^{2N}\\
 u\varpi^{N+1}&v\varpi^{2N+2}
 \end{pmatrix}.
\]

Its determinant is

\[
 \det K_N=uv\varpi^{3N+1}(\varpi-1),
\]

and (\varpi-1) is a unit. The smallest entry valuation is (N), hence

\[
 \operatorname{Smith}(K_N)=
 (\varpi^{N+O(1)},\varpi^{2N+O(1)}).             \tag{1.1}
\]

The first coordinate (u) is a unit, so the projection of (c) to the
minimal-slope line is primitive.

## 2. Filtered Yoneda insertion

Let (J_\theta\simeq\mathcal O/(\varpi^N)) be the first quotient supplied
by the theta/circuit comparison, and let (P_{\exp}=\mathcal O/(\mu)). The
unit minimal-slope projection (u) can be used as the upper-right entry in

\[
 Q_N=\begin{pmatrix}\varpi^N&u\\0&\mu\end{pmatrix}.
\]

Since (u) is a unit, (Q_N) represents the primitive class in

\[
 \operatorname{Ext}^1(P_{\exp},J_\theta)
 \simeq \mathcal O/(\varpi^N,\mu).
\]

The Airy second slope is retained in the quotient filtration through the
second row of (K_N); it is not an additional ordinary Smith factor of
(Q_N). This is exactly the distinction between the filtered cyclic module
and its ordinary Smith form.

## 3. What is proved and what is not

The local calculation proves that no further Airy nonvanishing statement is
needed once a good cyclic fibre has been selected: the primitive coefficient
and both slope orders are explicit. The unresolved statement is the global
filtered identification

\[
 J_\theta\ \simeq\ \text{minimal-slope Airy line},
\]

compatible with Hermite transitions and with the complex period quotient
(y\exp(-x)-1).


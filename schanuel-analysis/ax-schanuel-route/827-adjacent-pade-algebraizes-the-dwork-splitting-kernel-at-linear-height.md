# Adjacent Padé algebraizes the Dwork splitting kernel at linear height

## Status

- **THEOREM:** substituting the full Dwork splitting exponent into two
  consecutive integral Padé levels gives an exact joint determinant
  (2(-1)^{n+1}S^{2n-1}\).
- **THEOREM:** for algebraic (S\) of bounded height, this joint determinant
  has height (O(n)\), eliminating the entrywise factorial charge from
  Note 816.
- **REDUCTION:** the marked Dwork Frobenius can be algebraized at linear
  determinant height if the cohomological projection preserves this adjacent
  Plücker coordinate up to fixed integral factors.
- **OPEN:** prove that preservation through the Dwork projector, monomial
  reduction, and marked mapping cone.

## 1. Full splitting exponent

For the cubic phase (g_a(z)=z^3+az\), the Dwork multiplier is one
exponential

\[
 F_a(z)=\exp S_a(z),
 \qquad
 S_a(z)=\pi_p\bigl(g_a(z)-g_{a^p}(z^p)\bigr).       \tag{1.1}
\]

At a Teichmüller parameter (a^p=a\), this is

\[
 S_a(z)=\pi_p(z^3+az-z^{3p}-az^p).                \tag{1.2}
\]

The coefficients lie in the fixed algebraic field (K_p=\mathbf Q(\pi_p,a)\).

## 2. Adjacent Padé identity after substitution

Let (P_n\) be the integral diagonal Padé polynomial used in Note 782. The
universal polynomial identity

\[
 P_n(T)P_{n-1}(-T)-P_n(-T)P_{n-1}(T)
 =2(-1)^{n+1}T^{2n-1}                              \tag{2.1}
\]

holds in \(\mathbf Z[T]\). Substituting (T=S_a(z)\) gives an identity in
(K_p[z]\):

\[
 \det\begin{pmatrix}
 P_n(S_a)&P_n(-S_a)\\
 P_{n-1}(S_a)&P_{n-1}(-S_a)
 \end{pmatrix}
 =2(-1)^{n+1}S_a^{2n-1}.                          \tag{2.2}
\]

No factorial or hyperfactorial remains in this joint minor.

## 3. Height bound

For the absolute logarithmic height,

\[
 h\bigl(2S_a^{2n-1}\bigr)
 \le (2n-1)h(S_a)+\log2.                           \tag{3.1}
\]

At a fixed prime and fixed algebraic fibre, (h(S_a)=O(1)\). Therefore the
primitive adjacent-level determinant has height (O(n)\), exactly the scale
required in Note 816. This is a determinant-level cancellation; the
individual (P_n(S_a)\) may still have much larger coefficient height.

## 4. Remaining cohomological gate

The actual Dwork return block applies the semilinear projector (\psi\), then
reduces monomials to the Airy cohomology basis, and finally takes the marked
return row. These operations are linear but do not automatically preserve a
two-column Plücker coordinate. The required statement is that the image of
(2.2) is

\[
 u_n\,S_a^{2n-1}
\]

with (u_n\) of bounded height and bounded finite content, rather than a sum
of minors with cancellation. This is now the sole determinant-level
algebraization gate.


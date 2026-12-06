# Regular theta-to-Airy maps vanish even after the boundary exponential twist

## Status

- **THEOREM:** the rank-two Airy connection has formal exponential factors
  (\exp(\pm\frac23x^{3/2})\) at (x=\infty\), hence positive irregular
  slope.
- **THEOREM:** a nonzero morphism from a regular-singular differential module
  to the irreducible Airy module cannot exist over \(\mathbf C(x)\).
- **THEOREM:** twisting the source by \(\mathcal E^{-x}\) still does not
  match the Airy formal factors, so the boundary twist alone creates no
  horizontal map.
- **REDUCTION:** the theta/circuit comparison must use the nonhorizontal
  return/Ext class of the marked relative extension.

## 1. Airy asymptotics at infinity

The primitive Airy quotient is represented by (y''=xy\). Put
(y=\exp(\phi(x))\). Dominant balance gives

\[
 (\phi')^2\sim x,
 \qquad
 \phi(x)\sim\pm\frac23x^{3/2}.                 \tag{1.1}
\]

Thus the Airy module has positive formal slope at infinity. A regular-
singular Gauss--Manin/theta module has only power-logarithmic factors and
slope zero.

## 2. Differential-module obstruction

Let (R\) be regular singular and (A\) the irreducible Airy module. A
nonzero morphism (R\to A\) would be surjective by irreducibility. But a
quotient of a regular-singular module remains regular singular, contradicting
the positive Airy slope. Hence \(\operatorname{Hom}_\nabla(R,A)=0\).

The boundary twist does not change this conclusion. The formal exponent of
(R\otimes\mathcal E^{-x}\) is (-x\), whereas those of (A\) are
(\pm\frac23x^{3/2}\). Their differences

\[
 \pm\frac23x^{3/2}+x
\]

still have leading order (x^{3/2}\). Therefore
(\operatorname{Hom}_\nabla(R\otimes\mathcal E^{-x},A)=0\).

## 3. Correct consequence

The marked relative construction is useful for a different reason. It fits
into

\[
0\to\mathcal E^{-x}\to H_{\rm rel}\to A\to0
\]

and has a declared nonhorizontal return functional with unit defect. It does
not turn a theta line into an Airy slope line. Thus the first-layer
comparison in Notes 819--820 must be interpreted after arithmetic
specialization as a filtered-lattice/Ext comparison, never as a generic
horizontal map of connections.


# The marked Airy bridge must be an Ext correspondence, not a line map

## Status

- **THEOREM:** any horizontal map from a theta module twisted by
  \(\mathcal E^{-x}\) to the marked Airy module has zero composite with the
  Airy quotient.
- **THEOREM:** if the theta module has no trivial quotient, that entire map
  is zero.
- **CORRECTION:** Notes 819--820 describe specialized filtered lattices, not
  a generic horizontal identification of differential modules.
- **REDUCTION:** the global bridge must act on extension classes through
  pullback/pushout and the declared nonhorizontal return functional.

## 1. Factorization through the boundary

Let (T\) be a regular-singular theta module and suppose

\[
 f:T\otimes\mathcal E^{-x}\longrightarrow H_{\rm rel}
\]

is horizontal. Its composite with (H_{\rm rel}\to A_{\rm Airy}\) vanishes by
Note 821. Exactness forces (f\) to factor through the boundary subline
(\mathcal E^{-x}\). Cancelling the common exponential twist gives a
horizontal map (T\to\mathbf1\). Dense (SL_2\) monodromy, or simply absence
of a trivial quotient, forces this map to vanish.

## 2. What survives

The marked relative module still supplies:

1. the exact boundary coefficient (y\exp(-x)\); and
2. the unit return defect (D\ell=(0,0,-1)dx\).

These define a framed extension/return object. The legal comparison must have
the bivariant form

\[
 e_\theta\in\operatorname{Ext}^1(P_\theta,J_\theta)
 \quad\stackrel{a_*b^*}{\longmapsto}\quad
 e_{\rm rel}\in\operatorname{Ext}^1(A_{\rm Airy},\mathcal E^{-x}),
\]

followed by the nonhorizontal return coefficient. The coefficient maps (a,b\)
can exist only in a specialization-sensitive integral realization; generic
horizontal maps are ruled out.

## 3. Correct local-to-global statement

At a good finite fibre, the theta Bockstein quotient may be compared as a
finite filtered module to the first Airy elementary divisor, and the cyclic
return row supplies a primitive Yoneda coefficient. This is the valid local
content of Notes 819--820. It does not globalize to an isomorphism of
connections.

The remaining theorem is an integral specialization map on Ext/Fitting data
whose complex realization is the marked coefficient and whose finite
realization is the cyclic Airy block.


# A generic etale line moves both the cofactor and an additive coordinate

## Status

- **THEOREM:** on every minimal defect-one circuit, one can choose an
  algebraic one-parameter direction in the cofactor-etale base along which
  both a cofactor ratio and at least one additive coordinate move.
- **CONSEQUENCE:** the `sigma=0` branch of Note 784 is an artefact of
  restricting to a projectivized additive-direction fibre; it is not an
  unavoidable branch of the full circuit geometry.
- **CONSEQUENCE:** the Padé/Airy parameter and the cofactor carrier can use
  one common algebraic line family and one common adelic grid.
- **OPEN:** carry the cokernel complex of Note 845 through the resulting
  Hermite evaluation map and its Arakelov metric.

## 1. Two nonzero differentials

Let `W` be a minimal circuit of dimension `d=n-1`. Note 434 gives a
cofactor-etale chart

\[
 u=(u_1,\ldots,u_d):W^\circ\to U\subset\mathbb A^d,
 \qquad u_1=t=C_i/C_j,                              \tag{1.1}
\]

with `du_1,...,du_d` a basis of the function-field differentials. Hence
`dt=du_1` is nonzero.

Additive freeness implies that every coordinate `x_j` is nonconstant: if
one were constant in `Qbar(W)`, it would belong to the constant field
`Qbar` and the nonzero rational character selecting that coordinate would
violate additive freeness. Choose one `x_j`; then

\[
 dx_j=\sum_{r=1}^d a_r(u)\,du_r\ne0.               \tag{1.2}
\]

## 2. A constant algebraic direction avoiding both kernels

For `c=(c_1,...,c_d) in Qbar^d`, let

\[
 D_c=\sum_r c_r\frac{\partial}{\partial u_r}.       \tag{2.1}
\]

The condition `D_c t=0` is the proper hyperplane `c_1=0`. The condition

\[
 D_cx_j=\sum_r c_ra_r=0\quad\text{in }Qbar(W)       \tag{2.2}
\]

is also a proper `Qbar`-linear subspace of `Qbar^d`, because not every
`a_r` is zero. A finite-dimensional vector space over the infinite field
`Qbar` is not the union of two proper linear subspaces. Therefore there is
a constant algebraic vector `c` such that

\[
 D_ct\ne0,\qquad D_cx_j\ne0.                        \tag{2.3}
\]

Complete `c` to a matrix in `GL_d(Qbar)`. After this constant linear change
of the etale base, the first coordinate-line family

\[
 u=b+s c                                             \tag{2.4}
\]

is defined algebraically over the same number field. On its generic member,
both `t` and `x_j` are nonconstant.

## 3. Compatibility with the adelic grid

The simultaneous Minkowski approximation of Note 773 is invariant under a
fixed algebraic linear change of the etale coordinates. Prescribing the
finite residue disk of Notes 805 and 808 imposes only a fixed congruence
coset. Hence the centres may be selected on the line family (2.4) with

\[
 \Delta t\asymp Q^{-1},
 \qquad \Delta x_j\asymp Q^{-1},                   \tag{3.1}
\]

bounded conjugates, height `O(log Q)`, and the same good Airy residue disk.
The cofactor Ferrers carrier and the marked Airy/Padé complex therefore act
on one common moving coordinate.

## 4. Scope of the correction

Note 784's dichotomy remains correct *inside a fixed projective additive-
direction fibre*. The present theorem changes the curve: it uses a generic
line in the full cofactor-etale base. Since the final interpolation argument
is free to choose its algebraic grid direction, the direction-fibre
restriction is unnecessary. This removes the need for a separate purely
toric fallback in the current Airy route.


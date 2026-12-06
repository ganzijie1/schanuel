# Note 1718. Layer-separated minors do not yet give a saturated circuit basis

## 1. The tempting inference is false

Let `R=K[Theta]`, let `A` be an `N x m` full-row-rank matrix, and put
`L=m-N`.  Fix an invertible `N`-column chart `B`, with complement `E`, and
write

\[
 D=\det A_B,\qquad \Delta=\Delta_N(A).
\]

For every `e in E`, the usual fundamental circuit is

\[
 f_e=D e_e-\operatorname{adj}(A_B)A_e.                     \tag{1.1}
\]

Let `F` have these circuits as columns.  Its free block is

\[
 F_E=D I_L.                                                  \tag{1.2}
\]

Let `C` be any basis of the saturated kernel `ker_R A`.  Note 1709 proves

\[
 \det C_E\sim {D\over\Delta}.                               \tag{1.3}
\]

Since `F=CW` for an integral square matrix `W`, (1.2)--(1.3) give the exact
index

\[
 \boxed{\det W\sim D^{L-1}\Delta.}                         \tag{1.4}
\]

Thus a chart realizing the minimal maximal-minor valuation does **not** make
its fundamental circuits a saturated local basis.  If
`nu_Theta(D)=nu_Theta(Delta)=kappa`, then

\[
 \nu_\Theta([\ker A:RF])=L\kappa,                           \tag{1.5}
\]

not zero.  This corrects the plausible but wrong inference that the quotient
should be `D/Delta`; that latter determinant belongs to the free block of an
already saturated basis, not to the index of the adjugate circuit family.

For the `S=2` full box of Note 1716, `N=2T`, `m=r^2`, and
`L=r^2-2T`.  Whenever `kappa>0`, the raw layer-separated circuits therefore
miss a large amount of `Theta`-saturation even though the selected maximal
minor has optimal valuation.

## 2. What the layer-separated minor still gives

Choose the `T` globally lowest columns `L_0` and `T` columns `H` strictly
above their last level, as in Note 1716.  Then

\[
 D=\Theta^\kappa u(\Theta),\qquad u(0)\ne0,
 \quad
 \kappa=\sum_{\ell=1}^T\left\lfloor{\ell-1\over r}\right\rfloor. \tag{2.1}
\]

This proves that the chart has the optimal **determinant** valuation and that
`u` is a unit in `R_(Theta)`.  It bounds the largest Smith width by Note 1716.
But passing from determinant information to a basis requires distributing
the invariant factors among the `L` free directions.  Formula (1.5) shows
that adjugate circuits do not perform that distribution.

The high/low Schur-complement and bounded-depth Neumann expansion suggested
after Note 1716 is therefore aimed at a real missing step: it must construct
an integral free-coordinate lattice of determinant `D/Delta`, rather than
merely invert the chart over `K(Theta)`.

## 3. A second tempting shortcut also fails: there is no beta-Vandermonde factor

For a `2T`-set `S` of box columns, put `beta_c=i_c+alpha j_c` and
`y_c=b^{i_c}Theta^{j_c}`.  Its maximal minor is

\[
 D_S=\det(\beta_c^t,\;y_c\beta_c^t)_{0\le t<T,c\in S}.
                                                                    \tag{3.1}
\]

The determinant changes sign when the **pairs** `(beta_c,y_c)` are exchanged.
It is not alternating in the beta variables with the `y` variables held
fixed.  Already for `T=1`, it is `y_2-y_1`, which is not divisible by
`beta_2-beta_1`.  For `T=2`, exact division by the six-factor beta
Vandermonde again has a nontrivial denominator.

Consequently there is no universal cancellation of a full Vandermonde among
the circuit coordinates.  One may first interpolate the values `y_c` by a
polynomial in `beta_c`, after which an alternant factorization exists, but the
interpolation coefficients contain precisely the barycentric denominators
that the proposed cancellation was meant to remove.

A direct determinant estimate gives only

\[
 h(z_c)=O\bigl(T^2(h(\alpha)+\log(r+2))
                  +Trh(b)+T\log(T+2)\bigr).                 \tag{3.4}
\]

This still does not control a saturated basis: primitive individual circuits
can collectively generate a nonsaturated submodule (Note 1710).  Any improved
height bound must use the layer gap or Pascal/displacement structure, not a
nonexistent beta-Vandermonde quotient.

## 4. Exact remaining target

A successful local construction must output `C` with

\[
 AC=0,\qquad \det C_E\sim D/\Delta,                         \tag{4.1}
\]

and control the heights of all transition matrices.  In the positive-slack
regime, choosing `H` from the highest levels creates a level gap; a finite
principal-part/Neumann calculation may then distribute the Smith factors in
bounded depth.  However, proving only that the chart inverse has a short
principal part is insufficient: (4.1), or an equivalent determinantal
criterion for the resulting free lattice, must also be checked.

Even after this `Theta`-local target is met, the unit factor `u(Theta)` in
(2.1) need not be a polynomial unit.  Globalization over `K[Theta]` still
requires short multi-chart Bezout patching at the nonzero roots of `u`.

No saturated basis or Schanuel consequence is claimed here.  The contribution
is the exact index correction (1.4), the Vandermonde-factor warning above,
and a precise acceptance test (4.1) for the next construction.

## 5. Exact checker

`tools/check-layer-separated-circuit-index.py` verifies (1.4) on exact PID
examples, checks the `L*kappa` valuation rather than the erroneous zero
valuation, and verifies by exact division that the proposed beta-Vandermonde
factor is absent.

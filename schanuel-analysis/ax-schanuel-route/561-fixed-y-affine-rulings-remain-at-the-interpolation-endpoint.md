# Fixed-y affine rulings remain at the interpolation endpoint

## Status

`ARITY-THREE NORMAL FORM / EXACT VANDERMONDE REDUCTION / NO ALGEBRAIC-NORM
GAIN`.

In arity three, the non-big cofactor case of Notes 558--559 has

\[
 n=3,\qquad q=r=1,\qquad s=0.                             \tag{0.1}
\]

Thus a geometric generic cofactor fibre is a curve, its toric projection is
constant, and its additive projection is an affine line. This is the
smallest possible model, but it does not improve the endpoint ledger of Note
554. Relative to the cofactor base it removes the moving `y`-degree; it also
removes every independent `y`-column. The surviving determinant is exactly
one-variable confluent Vandermonde, while the selected exponential equality
still exists at only one transcendental analytic point.

## 1. Exact affine normal form

Let `B` be the normalized cofactor image curve and let `K=Qbar(B)`. After a
finite extension of `K`, let `F` be the geometric generic fibre of the
cofactor map. Note 559 gives

\[
 y_i|_F=Y_i\in K^*,\qquad 1\le i\le3.                    \tag{1.1}
\]

Choose local logarithms `Z_i=log Y_i`. By Note 558 the residual immersion
maps `F` to an affine line. Since `Z` is constant on `F` and `h=Z-x`, the
same is true of the additive projection. There is a nonconstant rational
parameter `u` on `F` and constants `a_i,b_i` algebraic over `K`, not all
`b_i` zero, such that

\[
 x_i=a_i+b_i u.                                          \tag{1.2}
\]

After completing `F` and deleting finitely many points, `u:F->P^1` is
finite. Hence for compatible relative heights

\[
 h_F(z)\asymp h(u(z))+1.                                 \tag{1.3}
\]

The residual logarithms on the selected branch are especially simple. If
`u_0=u(p)`, then `Z_i=x_i(p)` and therefore

\[
 Z_i-x_i(u)=-b_i(u-u_0).                                 \tag{1.4}
\]

Thus the fixed-y ruling gives exact linear contact, not a higher-order
contact. At least one residual coordinate has a simple zero.

## 2. Every algebraic interpolation packet is one-variable

Consider algebraic auxiliary columns made from monomials in `x` and `y`.
On `F`, (1.1)--(1.2) give

\[
 x^\alpha y^\beta=Y^\beta\prod_i(a_i+b_i u)^{\alpha_i}. \tag{2.1}
\]

The factor `Y^beta` is constant in `u`. It may rescale a column, but it does
not increase the rank of the restricted packet. A packet of additive degree
at most `D` lies in `K[u]_(<=D)` and has rank at most `D+1`.

For centres `u_j` with jet multiplicities `m_j`, any full-rank determinant
from a complete packet factors as

\[
 \Delta=U\prod_{i<j}(u_j-u_i)^{m_i m_j},                 \tag{2.2}
\]

where `U` is a nonzero coefficient determinant times powers of the constant
`Y_i`. For the monomial basis `1,u,...,u^D`, `U` is a unit after the declared
divided-power normalization.

Consequently fixed `y` does not create a residual determinant beyond the
one-variable confluent Vandermonde. It reduces both the moving height cost
and the number of independent columns. At Dirichlet exponent two, the
separation denominator and the selected collision in (2.2) are equal, as in
Note 316. The net theta density remains zero unless a new residual-dependent
finite-place congruence is added.

## 3. Why fixed y does not give an algebraic norm

Equation (1.4) is an identity between branch-dependent logarithmic periods
and algebraic functions. Neither

\[
 Z_i-x_i(u)
 \quad\text{nor}\quad
 Y_i\exp(-x_i(u))-1                                      \tag{3.1}
\]

is an algebraic function on `F`. Therefore its small selected value has no
field norm over `K(u)`.

The distinction persists after algebraic specialization. Suppose the base
is specialized so that `Y_i,a_i,b_i` are algebraic numbers, and suppose an
exact exponential collision survives at a complex value `u_0`:

\[
 \exp(a_i+b_i u_0)=Y_i.                                  \tag{3.2}
\]

Put `X_i=a_i+b_i u_0`, with fixed logarithm branches. For every pair `i,j`,

\[
 b_jX_i-b_iX_j=b_ja_i-b_ia_j\in\overline{\mathbb Q}.    \tag{3.3}
\]

Baker's theorem says that a nonzero algebraic linear form in logarithms of
algebraic numbers cannot be algebraic. Hence (3.3) either is impossible or
both sides vanish. If the three `X_i` are Q-linearly independent, Baker's
linear-independence theorem makes them Qbar-linearly independent, while
(3.3) with some nonzero `b_i` gives a nontrivial Qbar-linear relation. This
is a contradiction.

Thus no algebraic specialization of the fixed-y affine ruling preserves an
exact collision with the circuit's required Q-independent logarithms. At the
generic base the collision can exist, but its coefficients are constants
only over the transcendental field `K`; it is not a closed arithmetic place.
This is exactly the specialization obstruction of Notes 543 and 560 in the
present normal form.

## 4. Approximation and height ledger

On a real slice, ordinary rational approximation gives the critical
exponent two. More generally, even if one favourably assumes algebraic
parameters of height `log H` satisfying `|u-u_0|<<H^(-2)`, equation (1.4)
gives

\[
 \max_i|Z_i-x_i(u)|\ll H^{-2}                            \tag{4.1}
\]

on the selected sheet. For a general complex parameter, the existence and
normalization of such an exponent-two sequence are not asserted here. Even
under the favourable assumption, the contact is simple and the exponent is
not multiplied by the number of fixed toric coordinates.

There are two possible arithmetic viewpoints, neither stronger than Note
554.

1. Keep the generic cofactor base. Then `Y,a,b` have zero *relative*
   `u`-degree, but carry horizontal/divisorial height on `B`. The selected
   `u_0` is an analytic generic value, not a closed place of the relative
   function field, so the relative product formula cannot use (4.1).
2. Approximate or specialize the cofactor base as well. Then its height and
   all nonselected conjugates return to the global ledger. Exact preservation
   is excluded by Section 3, and approximate preservation remains small at
   only the selected embedding.

Holding `y` fixed along one fibre therefore saves no globally chargeable
height. It merely moves the `y`-height into the cofactor base or into a
constant comparison factor. In particular, it does not justify replacing
selected-sheet smallness by smallness of an algebraic norm.

One may also apply Hermite--Pade interpolation to the analytic functions
`exp(-b_i u)`. This is a potentially sharper analytic construction, but the
fixed-y geometry alone does not arithmeticize it. Over the generic base the
slopes `b_i` and constants `Y_i` lie in the transcendental field `K`, so the
usual number-field denominator estimates do not apply. After an algebraic
base specialization they do apply, but Section 3 excludes preservation of
the exact Q-independent collision; for approximate collisions the base and
conjugate costs return. Thus this note does not rule out a new uniform
Hermite--Pade theorem over the moving base. It shows that such a theorem
would be an additional arithmetic input, not a consequence of fixed `y` or
of the affine ruling.

## 5. What would genuinely improve the ruling

The affine normal form is still useful because it isolates the only possible
new input. Any improvement must provide at least one of:

1. arithmetic rationalization of the direction `b`, eliminating the
   non-big branch through Target AR rather than interpolation;
2. an algebraic period object whose norm contains (3.1) at all relevant
   embeddings;
3. a residual-dependent congruence involving the fixed circuit minor, with
   positive effective density after the constant `Y` and coefficient
   determinant in (2.2) are removed.

Ordinary polynomial interpolation in the affine parameter supplies none of
these.

## 6. Verdict

`PROVED`: in the `n=3`, `q=r=1`, `s=0` branch, the generic fibre has the
normal form `y=Y`, `x=a+bu`; the logarithmic residual has exact simple
contact, and every complete algebraic interpolation determinant reduces to
a constant times a one-variable confluent Vandermonde.

`PROVED`: an algebraic specialization cannot retain an exact collision with
three Q-independent logarithms. Baker's theorem forces a Qbar-linear
relation among them.

`NOT OBTAINED`: a better approximation exponent, a positive product-formula
margin, conjugate propagation, or an algebraic norm. The low-dimensional
model simplifies the matrix but does not improve Note 554's arithmetic
budget.

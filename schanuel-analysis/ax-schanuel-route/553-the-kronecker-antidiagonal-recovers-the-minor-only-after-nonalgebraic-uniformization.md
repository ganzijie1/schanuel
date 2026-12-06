# The Kronecker antidiagonal recovers the minor only after nonalgebraic uniformization

## Status

`POSITIVE LEVEL-ONE IDENTIFICATION / INTEGRAL NO-GO / REDUCTION`.
The Jacobi--Poincare construction is not merely an external tensor: on a
chosen analytic sheet its antidiagonal can be pulled back by

\[
                 (z,w)=(-x,\log y)
\]

and its first normal differential is then exactly `dlog(y)-dx`. Consequently
the level-one Kronecker normal Jacobian has the same maximal minor `M_I`, up to
a unit. This is the first direct same-minor identification found in the
elliptic package.

It does **not** supply the coefficient correspondence required by Notes 518
and 548. The substitution uses complex uniformization and is not algebraic.
At an ordinary prime the multiplicative input can be made integral through an
Igusa trivialization `Ehat ~= Gmhat`, but the additive input requires the
rational formal exponential `lambda_E^{-1}(-x)`. There is no integral
formal-group homomorphism `Gahat -> Ehat` with unit tangent. The universal
vectorial extension does contain an additive vector fibre, but the underlying Poincare line is
pulled back from `E x E^vee`; movement in that fibre changes the connection,
not the Kronecker divisor. In the canonical same-minor tower, Frobenius or
multiplication by `p^N` then supplies only the full Tate factor `p^(Nd)`, not
a bounded-unit comparison with growing extra valuation. This does not exclude
an as-yet unconstructed nonsplit primitive subquotient.

## 1. The exact analytic pullback

Let `E(C)=C/Gamma`, and let `theta` be the reduced theta function normalized
at the origin. The canonical meromorphic Kronecker section of the Poincare
bundle on `E x E` is represented on the universal cover by

\[
 \Theta(z,w)=\frac{\theta(z+w)}{\theta(z)\theta(w)}.              \tag{1.1}
\]

Its divisor is

\[
 [z+w=0]-[z=0]-[w=0].                                           \tag{1.2}
\]

Bannai--Kobayashi also record the comparison

\[
 \Theta(z,w)=\exp(zw/A)F_\tau(z,w),                              \tag{1.3}
\]

where `F_tau` is the two-variable Jacobi function. The exponential in (1.3)
is a change of analytic Poincare frame; the divisor is (1.2).

Work on a simply connected neighbourhood of the selected exponential sheet
and assume that `x` and `log y` avoid the two polar axes. Put

\[
 z=-x,\qquad w=\log y,\qquad h=\log y-x.                         \tag{1.4}
\]

Since `theta` has a simple zero at the origin, (1.1) gives

\[
 \Theta(-x,\log y)=u(x,y)h,\qquad u(p)\ne0,                      \tag{1.5}
\]

and hence, on `h=0`,

\[
 d\Theta=u(d\log y-dx).                                         \tag{1.6}
\]

For a defect-one circuit use (1.4) in each coordinate. If `J_log` is the
matrix of the forms

\[
 \omega_i=d\log y_i-dx_i
\]

on `W`, then the normal Jacobian of the pulled-back antidiagonals satisfies

\[
 J_{\rm Kron}=\operatorname{diag}(u_1,\ldots,u_n)J_{\log}
 \quad\text{on the exponential sheet}.                          \tag{1.7}
\]

Thus every selected maximal minor obeys

\[
 \det(J_{{\rm Kron},I})=\left(\prod_{i\in I}u_i\right)M_I.       \tag{1.8}
\]

This is a genuine positive result: the antidiagonal Schur complement can be
the **same** logarithmic minor, rather than an independent theta determinant.

The qualification is decisive. Both maps

\[
 x\longmapsto -x\bmod\Gamma,\qquad
 y\longmapsto \log y\bmod\Gamma                                \tag{1.9}
\]

are analytic uniformization maps. The second is only branch-independent if
the Kummer monodromy is sent into `Gamma`. Neither is an algebraic morphism
from `A^1` or `G_m` to the fixed elliptic curve: by properness it extends to a
map from `P^1`, and every such map to an elliptic curve is constant. Therefore
(1.8) is not a morphism in an algebraic, de Rham, syntomic, or integral
coefficient category.

## 2. The strongest fixed-prime formal version

Let `R` be a complete ordinary `p`-adic base, `E/R` an ordinary elliptic
curve, `F_E` its formal group, and `lambda_E` its formal logarithm over
`K=Frac(R)`. On the Igusa cover there is an integral trivialization

\[
                  \eta:\widehat{\mathbf G}_m\simeq\widehat E.   \tag{2.1}
\]

Consequently the multiplicative input has an integral elliptic incarnation

\[
 b(y)=\eta(y-1),\qquad \lambda_E(b(y))=\log y                  \tag{2.2}
\]

after the standard normalization. Over `K`, define

\[
 a(x)=\lambda_E^{-1}(-x),\qquad r(x,y)=F_E(a(x),b(y)).           \tag{2.3}
\]

Then

\[
 \lambda_E(r)=\log y-x,
 \qquad dr|_{h=0}=v(d\log y-dx),\quad v\in K^\times.            \tag{2.4}
\]

Since the formal Kronecker section is a unit times a local equation of the
antidiagonal (away from its two polar axes), (2.4) reproduces (1.8) formally.
It is therefore a legitimate **rational fixed-place level-one model** of the
desired Schur complement.

The asymmetry between (2.2) and (2.3) is intrinsic. The map `a` is a formal
group homomorphism from the additive formal group to the height-one formal
group of `E`, but it exists only after inverting `p`. Indeed, suppose that

\[
 f:\widehat{\mathbf G}_a\longrightarrow\widehat E              \tag{2.5}
\]

were an integral homomorphism with unit linear coefficient. Reducing modulo `p` and using
`[p]_{G_a}=0` gives

\[
 [p]_{F_E}(f(T))=f([p]_{G_a}(T))=0.                              \tag{2.6}
\]

For an ordinary formal elliptic group,
`[p]_{F_E}(T)=uT^p+...` with `u` a unit, so (2.6) forces the reduction of
`f` to vanish. In particular `f'(0)` is divisible by `p`, contradicting the
unit-tangent hypothesis. Nonzero integral maps such as a sufficiently
`p`-scaled formal exponential may exist, but their tangent already contains
the missing Tate factor and they encode `p^a x`, not `x`. Equivalently, the
unit-linear series `lambda_E^{-1}(-x)` cannot be made integral.

An arbitrary integral substitution `T=T(x)` does not repair this. It changes
the normal form to

\[
 d\log y-d\lambda_E(T(x)),                                      \tag{2.7}
\]

which is not the circuit form `dlog y-dx`; obtaining (2.4) to all orders is
exactly the forbidden additive-to-height-one formal exponential.

## 3. Why the universal vectorial extension does not repair integrality

Sprang's Poincare model uses the universal vectorial extension

\[
 0\longrightarrow V(\omega_{E/S})\longrightarrow E^\dagger
 \mathop{\longrightarrow}^{q^\dagger}E^\vee\longrightarrow0.   \tag{3.1}
\]

The Poincare bundle with universal connection is

\[
 \mathcal P^\dagger=(\operatorname{id}\times q^\dagger)^*
 \mathcal P.                                                     \tag{3.2}
\]

Thus the additive vector fibre in (3.1) parametrizes a connection on the
same underlying degree-zero line. Along that fibre the elliptic point in
`E^vee` remains zero, so the underlying Kronecker divisor does not move.
Placing `x` in `V(omega)` can contribute `dx` to a connection matrix, but it
cannot turn the antidiagonal equation into `log y-x`.

The geometric logarithm sheaves make this distinction explicit:

\[
 \mathcal L_n^\dagger
 =({\rm pr}_E)_*\bigl(\mathcal P^\dagger|_{E\times
       \operatorname{Inf}^n_eE^\dagger}\bigr).                  \tag{3.3}
\]

They are infinitesimal coefficient extensions in the connection parameter.
They do not create an algebraic map from the circuit to the elliptic point
which supports the divisor (1.2). Therefore the elliptic polylogarithm gives
a rich theta-side Ext object after a base map has been supplied, but it does
not provide either coefficient map `a,b` of Note 518.

There is also a local curvature check. Trying to pair the circuit cofactor
variation with the logarithmic residual gives

\[
 d(c\cdot h)=dc\cdot h+c\cdot dh=dc\cdot h,
 \qquad c\cdot dh=c\cdot\omega=0,                               \tag{3.4}
\]

and

\[
 d(dc\cdot h)= -dc\wedge\omega=0.                               \tag{3.5}
\]

Hence the pulled-back Poincare potential is the gauge-split class already
identified in Note 488. The universal connection does not turn (1.8) into a
nonsplit higher differential.

## 4. Integral theta and polylogarithm realizations retain the mismatch

Bannai--Kobayashi prove integrality of translated reduced Kronecker theta
expansions after substituting formal elliptic parameters at prime-to-`p`
torsion points. Bannai--Kings place their syntomic Eisenstein classes on the
ordinary modular locus, where the Igusa trivialization (2.1) exists. In the
standard basis of the Gauss--Manin object, Frobenius has eigenfactors `p` and
`1`, and the connection has the form

\[
 \Phi(\omega,u)=(p\omega,u),\qquad
 \nabla\omega=u\otimes\xi,\quad\nabla u=0.                       \tag{4.1}
\]

These theorems provide integral theta coefficients, an ordinary unit-root
lattice, distribution relations, and torsion specializations. They do not
integralize the additive map `a(x)` in (2.3).

Moreover, applying `[p^N]` to the formal antidiagonal gives

\[
 \lambda_E([p^N]r)=p^N h,
 \qquad d([p^N]r)|_{h=0}=p^Nv\,\omega.                           \tag{4.2}
\]

For a `d`-dimensional maximal minor this is precisely

\[
             \Delta_{N,I}=p^{Nd}u_{N,I}M_I,\qquad u_{N,I}\in R^\times.
                                                                    \tag{4.3}
\]

For this canonical multiplication tower, the whole growing valuation in
(4.3) is the Tate/comparison factor. After
normalizing to the unit-root/primitive lattice it disappears. Thus (4.3)
does not meet Target FP of Note 547, which requires bounded
`v(u_{N,I})` and additional unbounded divisibility of `Delta_{N,I}`. This is
the Poincare-bundle version of the Frobenius audit in Note 549. The argument
does not rule out every conceivable elliptic higher extension; it shows that
the standard `[p^N]`/Frobenius lift of the level-one same-minor construction
has no residual slope after its comparison factor is removed.

## 5. Exact verdict for the Schur complement

The Jacobi--Kronecker package reaches farther than an independent Katz
lattice:

1. on a chosen complex sheet, its antidiagonal gives a canonical simple
   divisor whose normal Jacobian is `unit times M_I`;
2. over a fixed `p`-adic field, the same statement exists rationally in formal
   coordinates; and
3. the Poincare/polylogarithm tower supplies genuine Ext and integral theta
   data on the elliptic side.

But the three statements do not coexist in one integral realization. The
analytic substitution (1.4) is nonalgebraic; the integral ordinary
trivialization handles `log y` but not `-x`; the additive fibre of
`E^dagger` changes only the connection; and the standard same-minor
Frobenius tower contributes only its full Tate factor.

### Target 5.1 (integral exponential--Kronecker antidiagonal)

A positive bridge would have to construct, over one separated fixed-prime
coefficient ring, an object replacing (2.3) with all of the following:

1. an integral algebraic or overconvergent coefficient map whose selected
   complex period is `(-x,log y)`;
2. a Kronecker normal equation whose differential is exactly
   `dlog y-dx`, so its selected Schur complement remains `unit times M_I`;
3. a nonsplit positive-slope subquotient not removed by the Tate/unit-root
   normalization; and
4. compatibility with the primitive Katz theta lattice through all levels.

Ordinary Poincare bundles, the universal vectorial extension, elliptic
polylogarithms, and their known syntomic realizations provide items adjacent
to these four requirements, but no cited theorem provides their conjunction.
The next search should therefore focus on an integral **exponential**
enhancement of the Kronecker antidiagonal, not on further ordinary elliptic
polylogarithm specializations.

## Primary sources used

- Kenichi Bannai and Shinichi Kobayashi, *Algebraic theta functions and
  p-adic interpolation of Eisenstein--Kronecker numbers*, especially Example
  1.10, equation (12), Corollary 2.16, and the construction of the
  two-variable measure.
- Johannes Sprang, *The algebraic de Rham realization of the elliptic
  polylogarithm via the Poincare bundle*, especially Sections 4--5: the
  universal vectorial extension, `P^dagger`, the infinitesimal Poincare model
  of the logarithm sheaves, and the Kronecker section.
- Kenichi Bannai and Guido Kings, *p-adic elliptic polylogarithm, p-adic
  Eisenstein series and Katz measure*, especially Sections 4.2--4.3: the
  Igusa formal-group trivialization and the Frobenius/Gauss--Manin matrices on
  the ordinary locus.
- Johannes Sprang, *Eisenstein--Kronecker series via the Poincare bundle*, for
  the algebraic Kronecker section, distribution relations, and its integral
  two-variable Amice realization.

Bibliographic data and stable links are in `references.md`.

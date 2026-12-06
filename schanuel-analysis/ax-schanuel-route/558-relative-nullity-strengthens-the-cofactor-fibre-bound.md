# Relative nullity strengthens the cofactor-fibre bound

## Status

`LOCAL GAUSS-FIBRE THEOREM / SHARPENED AX INEQUALITY / NEW DIMENSION
RESTRICTIONS`.  Note 557 used only the one fixed cofactor relation on an
`r`-dimensional fibre and obtained `ell_F+s_F<=n+r-1`.  At the generic minimal
circuit point, the residual map

\[
                       h=(\log y_i-x_i)_{i=1}^n            \tag{0.1}
\]

is a local immersion into `C^n`, and the mixed cofactor map is exactly the
ordinary Gauss map of the immersed hypersurface `h(W)`.  The relative-nullity
theorem for a constant-rank Gauss map makes its generic fibres affine linear
in `h`-space.  This supplies `n-r`, rather than one, linear relations over the
function field and sharpens Ax's inequality to

\[
                              \boxed{\ell_F+s_F\le2r}.       \tag{0.2}
\]

This is a genuine geometric improvement.  It still does not make the affine
directions rational.

## 1. The residual immersion

Let `W` be the defect-one minimal circuit of dimension

\[
                              d=n-1,                        \tag{1.1}
\]

and work near its selected generic exponential point `p`.  Choose local
logarithms and put

\[
 h_i=\log y_i-x_i,
 \qquad dh_i=d\log y_i-dx_i=\omega_i.                       \tag{1.2}
\]

Notes 544--545 prove that the `omega_i` span `Omega_W^1` at the generic
point.  Hence

\[
 h:W^{\rm an}\longrightarrow\mathbb C^n                    \tag{1.3}
\]

is a holomorphic immersion on a dense analytic open.  Its image is a
holomorphic hypersurface germ.

The tangent space of `h(W)` is the image of

\[
 dh:T_wW\longrightarrow\mathbb C^n.                         \tag{1.4}
\]

The unique relation

\[
                              \sum_i c_i\,dh_i=0             \tag{1.5}
\]

therefore gives the normal covector of that tangent hyperplane.  Consequently

\[
                         \kappa_W=\gamma_{h(W)},             \tag{1.6}
\]

where the right side is the ordinary Gauss map of the immersed hypersurface.
This equality is local analytic and does not assert that `h(W)` is algebraic.

## 2. Generic Gauss fibres are affine in residual space

Restrict to an open set on which the rank of the Gauss map is constant.  The
kernel of its differential is the relative-nullity distribution of the
second fundamental form.  The Codazzi equations imply that this distribution
is autoparallel.  Its leaves are totally geodesic in the flat ambient space
`C^n`, hence their images are open subsets of affine linear spaces.

This is the local part of the standard relative-nullity theorem; completeness
is needed only to make the leaves complete, not for autoparallelity or local
affine linearity.

Let

\[
 q=\dim\overline{\kappa_W(W)},
 \qquad r=d-q>0.                                           \tag{2.1}
\]

For a geometric generic cofactor fibre `F`, equation (1.6) now gives

\[
                              h(F)\subset h_0+L,             \tag{2.2}
\]

where `L subset C^n` is an `r`-dimensional linear subspace, and `h(F)` is
analytically open in `h_0+L` on the constant-rank locus.  For the leaf through
the selected point, `h(p)=0`, so one may take `h_0=0` locally.

Special Gauss fibres need not be linear; only the geometric generic fibre is
used here.  This distinction avoids the familiar nonlinear critical fibres
of a gradient map.

## 3. The sharpened Ax estimate

Keep the notation of Note 557:

* `K=C(F)` has transcendence degree `r` over the constant field `C`;
* `ell_F` is the `Q`-linear rank of the local logarithms `z_i=log y_i`
  modulo constants;
* `s_F=dim overline{y(F)}` is the generic rank of the toric projection.

Choose affine coordinates `t_1,...,t_r` on `h_0+L`.  Equation (2.2) gives

\[
 z_i-x_i=h_{0,i}+\sum_{j=1}^r A_{ij}t_j                  \tag{3.1}
\]

with constant coefficients `A_ij`.  Since the `x_i` lie in `K`, this yields

\[
                      \operatorname {trdeg}_K K(z_1,\ldots,z_n)\le r.
                                                                    \tag{3.2}
\]

Ax's differential theorem applied to `dy_i=y_i dz_i` gives, as in Note 557,

\[
 \operatorname {trdeg}_{\mathbb C}\mathbb C(z,y)
 \ge\ell_F+s_F.                                             \tag{3.3}
\]

On the other hand, (3.2) and `trdeg_C K=r` give the upper bound `2r`.
Combining them proves (0.2).

## 4. Character-rank consequences

Let

\[
 \rho_F=n-\ell_F                                           \tag{4.1}
\]

be the rank of the lattice of integer characters `m` for which `y^m` is
constant on the geometric generic fibre.  Equation (0.2) is equivalent to

\[
                              \rho_F\ge n+s_F-2r.            \tag{4.2}
\]

Several useful cases follow.

1. If the toric projection of `F` is generically finite, so `s_F=r`, then
   
   \[
                              \rho_F\ge n-r.                 \tag{4.3}
   \]
   
   Thus at least `n-r` independent integer toric characters are constant on
   the fibre.
2. If `F` has no constant integer character, so `ell_F=n`, then
   
   \[
                              s_F\le2r-n.                    \tag{4.4}
   \]
   
   In particular `r>=ceil(n/2)`.  Small cofactor fibres are therefore forced
   into the character case.
3. In the no-character case, since `q=n-1-r`,
   
   \[
                 \dim\overline{(\kappa_W,y)(W)}
                 =q+s_F\le r-1.                             \tag{4.5}
   \]
   
   Hence a geometric generic fibre of `(kappa_W,y)` has dimension at least
   
   \[
                  d-(r-1)=q+1.                              \tag{4.6}
   \]

Along the fibres in (4.6), `y` is constant, so `z` is locally constant and
`h=z-x`.  Their additive images are therefore contained in translates of
the same affine residual `r`-plane from (2.2).  Nothing in the argument makes
that plane rational over `Q`.

## 5. Effect on the geometric program

The cofactor-fibre problem now has a quantitative dichotomy.

* When `r<n/2`, constant integer toric characters are unavoidable.  The
  remaining task is to obtain matching additive relations and invoke
  lower-arity minimality.
* When no character exists, the cofactor fibre is necessarily large and the
  circuit is ruled, after also fixing `y`, by positive-dimensional pieces
  inside affine residual planes.  The remaining task is to rationalize one
  of those additive directions.

The Note 550 example remains a valid warning: its cofactor fibres have
constant `y` and irrational additive direction, so affine linearity alone
does not yield a weakly special subgroup.

## 6. Verdict

`PROVED`: the mixed cofactor map is the ordinary Gauss map of the local
residual immersion, and its geometric generic fibres are affine linear in
residual coordinates.

`PROVED`: Ax's fibre inequality improves from `ell_F+s_F<=n+r-1` to
`ell_F+s_F<=2r`, with the character-rank and vertical-fibre bounds
(4.2)--(4.6).

`OPEN`: rationality of the resulting toric characters together with their
additive partners, or rationality of an affine residual direction.  This is
now the narrow geometric obstruction in the non-big cofactor branch.

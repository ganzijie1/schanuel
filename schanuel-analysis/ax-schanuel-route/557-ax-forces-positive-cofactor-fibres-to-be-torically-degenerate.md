# Ax forces positive cofactor fibres to be torically degenerate

## Status

`FUNCTIONAL AX THEOREM / NEW COFACTOR-FIBRE DICHOTOMY / ARITHMETIC EXIT STILL
OPEN`.  Note 550 showed that rotundity alone neither makes the cofactor map
generically finite nor makes its positive-dimensional fibres weakly special.
There is nevertheless an additional restriction coming from Ax's
differential theorem.

Let `F` be an `r`-dimensional algebraic subvariety on which the logarithmic
cofactor line is constant.  Then `F` cannot be both multiplicatively free and
generically finite over its toric image.  More precisely, if `ell_F` is the
rank of the toric characters on `F` modulo constants and `s_F` is the
dimension of its toric image, then

\[
                         \ell_F+s_F\le n+r-1.             \tag{0.1}
\]

In particular,

\[
 \ell_F=n\quad\Longrightarrow\quad s_F\le r-1,           \tag{0.2}
\]

while

\[
 s_F=r\quad\Longrightarrow\quad \ell_F\le n-1.           \tag{0.3}
\]

Thus every positive-dimensional cofactor fibre either carries a constant
integer toric character or contains a torically vertical algebraic
direction.  The explicit counterexample in Note 550 takes the second exit:
all `y_i` are constant along its cofactor fibres.

## 1. Setup and the integrated cofactor relation

Let

\[
 W\subset G_n=\mathbb G_a^n\times\mathbb G_m^n
\]

be an irreducible algebraic variety over `C`, and put

\[
 \omega_i=d\log y_i-dx_i.                                  \tag{1.1}
\]

Assume that on a smooth open set the `omega_i` have rank `n-1`, so their
kernel defines the cofactor map

\[
 \kappa_W:W\dashrightarrow\mathbb P^{n-1}.                 \tag{1.2}
\]

Let `F` be an irreducible positive-dimensional subvariety contained in one
fibre of (1.2), and choose a nonzero constant representative

\[
                         c=(c_1,\ldots,c_n)\in\mathbb C^n   \tag{1.3}
\]

of that projective cofactor line.  At every smooth point of the relevant
open part of `F`, the defining relation line gives

\[
                         \sum_i c_i\omega_i=0.             \tag{1.4}
\]

Choose local logarithms `z_i=log y_i` on a simply connected analytic open in
`F`.  Equation (1.4) integrates to

\[
                    \sum_i c_i(z_i-x_i)=\gamma,
 \qquad \gamma\in\mathbb C.                                \tag{1.5}
\]

No rationality of `c` is asserted.  This is why (1.5) does not by itself
define an algebraic character or a weakly special leaf.

## 2. The two toric ranks

Let `K=C(F)` and define

\[
 \ell_F=dim_{\mathbb Q}
   \operatorname {span}_{\mathbb Q}\{z_1,\ldots,z_n\}
   \pmod {\mathbb C}.                                      \tag{2.1}
\]

Equivalently, `n-ell_F` is the rank of the lattice

\[
 \{m\in\mathbb Z^n:y^m\in\mathbb C^\times\text{ on }F\}.   \tag{2.2}
\]

Put

\[
 s_F=\operatorname {rank}_K(d\log y_1,\ldots,d\log y_n)
     =\dim\overline{y(F)}.                                  \tag{2.3}
\]

The equality in (2.3) is the characteristic-zero generic-rank theorem for
the toric projection.

## 3. Ax's inequality on the fibre

Work in the differential field of meromorphic germs on the universal cover
of a smooth open of `F`, with all tangent derivations.  Its constant field is
`C`.  The functions `z_i,y_i` satisfy

\[
                              dy_i=y_i,dz_i.              \tag{3.1}
\]

Ax's differential Schanuel theorem therefore gives

\[
 \operatorname {trdeg}_{\mathbb C}
   \mathbb C(z_1,\ldots,z_n,y_1,\ldots,y_n)
 \ge \ell_F+s_F.                                           \tag{3.2}
\]

On the other hand, `x_i,y_i` belong to `K`, and (1.5) is one nontrivial
linear algebraic relation on the `z_i` over `K`.  Hence

\[
 \operatorname {trdeg}_K K(z_1,\ldots,z_n)\le n-1.         \tag{3.3}
\]

Since `trdeg_C K=r`, equations (3.2)--(3.3) give

\[
                           \ell_F+s_F\le n+r-1,             \tag{3.4}
\]

which is (0.1).

This proof uses the functional theorem exactly where it is valid: on a
positive-dimensional algebraic fibre.  It makes no inference about the
transcendence degree of the selected zero-dimensional exponential point.

## 4. Consequences for a generic cofactor fibre

Let the minimal circuit `W` have dimension `d=n-1`, let

\[
 q=\dim\overline{\kappa_W(W)},\qquad r=d-q,                \tag{4.1}
\]

and suppose `r>0`.  Apply (0.1) to the geometric generic fibre after base
change to an algebraic closure of the cofactor function field.

There are two cases.

### Character case

If `ell_F<n`, some nonzero `m in Z^n` has `y^m` constant on the geometric
generic fibre.  Equivalently, after a finite base change,

\[
                         y^m\in\overline{\mathbb Q(\kappa_W)}^{\rm alg}.
                                                                    \tag{4.2}
\]

This is a relative toric character controlled by the cofactor parameters.
It is weaker than a weakly special relation: (4.2) does not say that `m dot
x` is algebraic over the same base or constant on the fibre.

### Vertical case

If the generic fibre has no constant integer character, then `ell_F=n`, and
(0.2) gives

\[
 s_F\le r-1.                                                 \tag{4.3}
\]

Consequently the combined map

\[
               (\kappa_W,y):W\dashrightarrow
               \overline{\kappa_W(W)}\times\mathbb G_m^n  \tag{4.4}
\]

has image dimension at most

\[
                              q+s_F\le d-1.                 \tag{4.5}
\]

It therefore has positive-dimensional generic fibres.  Along those fibres
both the cofactor line and every toric coordinate `y_i` are constant.  If
`c` is the fixed cofactor representative, (1.4) reduces there to

\[
                              c\mathbin\cdot dx=0.          \tag{4.6}
\]

Hence

\[
                              c\mathbin\cdot x=\beta        \tag{4.7}
\]

on each connected smooth fibre.  The fibre is therefore contained in the
mixed level set

\[
                    y=y_0,\qquad c\mathbin\cdot x=\beta.    \tag{4.8}
\]

This is a complex-coefficient analogue of a weakly special leaf.  It is a
strictly stronger conclusion than mere failure of bigness of the cofactor
map, but it is genuinely weakly special only when the line `C c` has a
rational representative.

## 5. What minimality does and does not remove

Proper-rank rotundity controls maps

\[
                  (x,y)\longmapsto(Mx,y^M)                 \tag{5.1}
\]

for fixed integer matrices `M`.  It does not control the map (4.4), whose
first component is the moving algebraic cofactor line.  Nor does it prohibit
an additive algebraic family over a fixed transcendental toric point.

In the character case, minimality can be applied only after one also obtains
the matching additive relation `m dot x`; (4.2) alone is insufficient.  In
the vertical case, a fibre with constant `y` need not contain a rational
additive direction.  The Note 550 counterexample has precisely this
behaviour and therefore shows that neither conclusion can be upgraded by
rotundity alone.

## 6. Revised geometric target

The old rational-degeneration target can now be split into two sharper
statements.

### Target CF-C (character completion)

From (4.2) at the generic exponential circuit point, prove that the same
integer vector makes `m dot x` constant on the same geometric generic fibre
(or supplies an equivalent fixed integer additive--multiplicative quotient).
Then both `m dot x` and `y^m` factor through the cofactor base, and a
lower-arity weakly special reduction becomes available.

### Target CF-V (vertical rationalization)

For a positive-dimensional generic fibre of (4.4), prove that a fixed
nonzero rational additive direction is tangent on a dense open and integrates
to an additive one-parameter stabilizer.  Quotienting by that stabilizer then
produces a lower-arity relation.

Either target would combine with minimality to eliminate the corresponding
branch.  Both are false for general free properly rotund varieties; any proof
must use the selected exponential point or a new arithmetic specialization
principle.

## 7. Verdict

`PROVED`: a positive-dimensional cofactor fibre is never simultaneously
multiplicatively free and torically generically finite.  It has a constant
integer toric character or a torically vertical direction.

`NEW GLOBAL CONSEQUENCE`: in the no-character branch, `(kappa_W,y)` has
positive-dimensional generic fibres with both cofactor and toric coordinates
constant, and each such fibre lies in the affine hyperplane
`c dot x=constant`.

`OPEN`: converting either the relative character or the additive vertical
fibre into a rational additive--multiplicative relation.  This is now the
precise exceptional-intersection geometry left after the determinant and
theta return-channel mechanisms have been removed.

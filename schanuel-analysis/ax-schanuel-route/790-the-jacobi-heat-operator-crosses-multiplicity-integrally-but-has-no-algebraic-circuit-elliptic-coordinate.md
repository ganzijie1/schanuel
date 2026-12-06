# The Jacobi heat operator crosses multiplicity integrally but has no algebraic circuit elliptic coordinate

## Status

- **THEOREM:** the theta heat equation is integral in multiplicative Jacobi coordinates and shifts two elliptic Euler orders into one modular order.
- **THEOREM:** in additive Hasse coordinates the same shift carries exactly the two consecutive factorial factors.
- **THEOREM:** the required circuit elliptic coordinate `y exp(-x)` is not an algebraic function on a nonconstant additive circuit direction.
- **REDUCTION:** Jacobi heat supplies the correct theta-side multiplicity operator, but pulling it to the selected circuit is exactly the missing exponential-normal-function coefficient morphism.

## 1. Integral multiplicative heat equation

Use the formal Jacobi theta series

\[
 \Theta(\zeta,q)=\sum_{m\in\mathbb Z}q^{m^2}\zeta^m.
\]

With integral Euler operators

\[
 D_q=q{\partial\over\partial q},\qquad
 D_\zeta=\zeta{\partial\over\partial\zeta},
\]

one has coefficientwise

\[
 \boxed{D_q\Theta=D_\zeta^2\Theta.}                 \tag{1}
\]

Indeed both sides have coefficient `m^2 q^(m^2) zeta^m`.  Thus the heat
operator is defined over the integral Laurent--`q` lattice; it converts one
base/modular derivative into two elliptic derivatives without a rational
constant or an external determinant.

This is structurally different from a pulled-back theta section.  Equation
(1) identifies two filtrations inside one non-square differential module
and is therefore a legitimate candidate for crossing multiplicity.

## 2. The factorial reappears in additive Hasse coordinates

Write `zeta=exp(z)` and

\[
 \Theta(e^z,q)=\sum_{r\ge0}a_r(q)z^r,
 \qquad a_r={1\over r!}\left.\partial_z^r\Theta\right|_{z=0}.
\]

The classical heat equation becomes, up to the fixed convention in the
`q` exponent,

\[
 D_q a_r=(r+2)(r+1)a_{r+2}.                         \tag{2}
\]

Equivalently, for ordinary derivative jets `b_r=r!a_r`,

\[
 D_q b_r=b_{r+2}.                                    \tag{3}
\]

Thus the heat operator removes the shift factors only in the ordinary
derivative lattice.  In the additive Hasse lattice, iterating (2) from
order `r` to `r+2s` produces

\[
 {(r+2s)!\over r!},                                  \tag{4}
\]

which is precisely a terminal factorial quotient.  Counting (1) as a
theta gain and (4) as an independent Hasse gain would double-count one
change between multiplicative and additive formal groups.

## 3. The circuit coordinate that would make (1) relevant

On a selected logarithmic sheet of the circuit put

\[
 h_i=\log y_i-x_i,
 \qquad
 \zeta_i=e^{h_i}=y_i e^{-x_i}.                       \tag{5}
\]

At the selected exponential point, `h_i=0` and `zeta_i=1`.  Therefore (5)
is exactly the elliptic/Jacobi coordinate in which the integral heat
equation would transport theta multiplicity to residual multiplicity.

However, `zeta_i` is not an algebraic function on the circuit whenever
`x_i` is nonconstant.  Suppose it were `f in K^*`, where
`K=Qbar(W)`.  Then

\[
 {df\over f}={dy_i\over y_i}-dx_i.                   \tag{6}
\]

Hence `g=y_i/f in K^*` satisfies

\[
 {dg\over g}=dx_i.                                   \tag{7}
\]

On a normal projective model, `dg/g` has at most simple poles, while if
`x_i` has a pole of order `s>0`, `dx_i` has a pole of order `s+1` in
characteristic zero.  Thus `x_i` has no divisorial poles and is constant;
relative algebraic closedness makes it an element of `Qbar`.

If `x_i` is constant, (7) makes `g` constant in `Qbar^*`.  Evaluation at
the selected point would then make `e^(x_i)=y_i=f g` algebraic whenever
`f` is algebraic there; for nonzero algebraic `x_i` this contradicts
Lindemann--Weierstrass.  The zero coordinate is excluded from the chosen
nonconstant additive direction.  Therefore the useful coordinate (5) is
intrinsically an exponential period/normal function, not an algebraic map
from `W` to `G_m`.

## 4. Exact comparison with the earlier Gauss-pullback no-go

Pulling the theta family back only along a cofactor ratio
`tau=C_a/C_b` is algebraic and gives the raw Gauss-pullback map of Note 474.
Its principal-parts prolongation is triangular and contributes no new
Fitting slope.  Adding (1) becomes nonseparable only when the elliptic
variable is simultaneously pulled back by (5).

But (5) is precisely the unavailable coefficient map

\[
 P_{\exp}\longrightarrow P_{\theta}
\]

in Notes 501, 518, and 548.  A common complex or rational exponential-motive
category can realize it as a period; it does not supply one integral lattice
compatible with every finite Frobenius realization.

## 5. Acceptance test for a Jacobi solution

A valid Jacobi-heat bridge must exhibit all of the following on one object:

1. an integral theta/Jacobi lattice on which (1) is defined;
2. an exponential normal-function lattice whose complex coordinate is (5);
3. a morphism identifying its multiplicative jet with the Jacobi elliptic
   jet, rather than merely tensoring the two objects;
4. a cofactor contraction whose Schur complement is the declared circuit
   minor or second fundamental form;
5. a residual finite divisor remaining after the factorial quotient (4)
   and all source Pluecker contents are saturated.

Current Jacobi, theta, rapid-decay, and arithmetic `D`-module theories
separately provide pieces 1 or 2.  No cited comparison provides pieces
2--3 integrally.  Hence the heat equation is the correct typed operator but
not yet the missing arithmetic bridge.


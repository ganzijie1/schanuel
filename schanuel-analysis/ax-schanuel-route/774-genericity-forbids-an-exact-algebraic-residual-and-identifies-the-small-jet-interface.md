# 774. Genericity forbids an exact algebraic residual and identifies the small-jet interface

Note 773 controls all archimedean lifts of two cofactor-adapted algebraic
centres.  It does **not** turn the analytic residual `y-exp(x)` into an
algebraic number.  This note records the no-go theorem and the corrected
Taylor-transfer statement.

## 1. No fixed algebraic function can encode the collision

Let `p` be the `Qbar`-generic point of the irreducible variety `W`, and let
`K=Qbar(W)`.

### LEMMA 1.1 -- GENERIC EVALUATION IS INJECTIVE

If `g in K` is regular at `p` and

```text
g(p)=0,                                                  (1.1)
```

then `g=0` in `K`.

### Proof

Write `g=A/B` on an affine open containing `p`, with `A,B` defined over
`Qbar` and `B(p) !=0`.  Equation (1.1) gives `A(p)=0`.  Since `p` is the
generic point, every algebraic equation over `Qbar` vanishing at `p`
vanishes on `W`; hence `A=0` in its coordinate ring.  QED.

There is a differential strengthening.

### LEMMA 1.2 -- NO HIGH EXACT FLATNESS

If `g in K` is regular at `p` and its first differential vanishes at `p`,
then

```text
dg=0 in Omega_(K/Qbar),
g in Qbar.                                               (1.2)
```

Indeed, the coefficients of `dg` in any algebraic etale chart are rational
functions.  Their values vanish at the generic point, so Lemma 1.1 makes
them identically zero.  In characteristic zero the constants of the
function field are `Qbar`.

Thus a fixed nonconstant algebraic section cannot have order-two contact
with a constant at `p`, and a fixed nonzero algebraic section cannot vanish
there at all.  Any assertion that an algebraic product-formula quantity lies
exactly in `(y-exp(x))^T` at `p` is therefore false unless the quantity is
identically zero.  The analytic functions `y_i-exp(x_i)` evade the lemma
precisely because they are not algebraic functions on `W`.

## 2. The valid scale-dependent interface

Let `G_D` be an algebraic rational section on the cofactor-adapted chart,
regular in a fixed complex neighbourhood of `p`.  It may vary with the
interpolation scale `D`.  Choose local etale coordinates `u` centred at
`p`.  Suppose that for some order `T=T_D`, saving `S=S_D`, and jet factor
`J=J_D`,

```text
|partial^nu G_D(p)|/nu! <= J exp(-S)
for every |nu|<T,                                      (2.1)
```

and on the fixed neighbourhood

```text
sum_(|nu|=T) sup |partial^nu G_D|/nu! <= M_D.           (2.2)
```

For the selected lifts of Note 773, `||u(z_Q)-u(p)||<=C/Q`.  Taylor's
formula gives

```text
|G_D(z_Q)|
 <= J exp(-S) sum_(r<T)(C/Q)^r
    +M_D(C/Q)^T.                                       (2.3)
```

For `Q>C+1`, this is

```text
|G_D(z_Q)| <= C'J exp(-S)+M_D(C/Q)^T.                  (2.4)
```

Choose

```text
log Q >= (S+log M_D+O(T))/T.                           (2.5)
```

Then the Taylor remainder is also `O(exp(-S))`.  Since `G_D` has algebraic
coefficients and `z_Q` is algebraic, `G_D(z_Q)` is now an algebraic number
to which the product formula applies.

This is the legitimate role of the etale grid.  It transfers an already
small packet of numerical jets to an algebraic point; it does not create
that packet from the exact exponential collision.

## 3. Height cost and the corrected slope inequality

Write `H_D` for the coefficient with which `h(z_Q)=O(log Q)` enters the
global height of `G_D(z_Q)`, including degree, other finite sheets,
denominators, and certificate variables.  Let `s_D` be the two-centre rank
from Note 772.  Equations (2.5) and Note 773 give a global charge of scale

```text
(H_D+s_D) log Q
 >= ((H_D+s_D)/T_D)
    (S_D+log M_D+O(T_D)).                               (3.1)
```

If `log M_D=o(S_D)` and the remaining fixed-place terms are `o(S_D)`, a
strict product-formula contradiction requires

```text
H_D+s_D < T_D                                           (3.2)
```

with a uniform margin.  This is the corrected meaning of the slope test in
Note 773.  The left side is not compared with a formal residual
multiplicity; the right side is the length of an actually proved small
selected jet packet.

## 4. Consequence for the current route

The geometry and arithmetic now have sharply separated jobs.

1. Notes 770--772 provide the exact radial envelope, the moving cofactor
   carrier, and a rational two-channel split with known index.
2. Note 773 supplies algebraic centres with bounded conjugates and exact
   `Delta_Q` height.
3. The Hermite/Ferrers construction must prove (2.1) simultaneously for all
   jets below `T_D`, while keeping `H_D+s_D<T_D`.

Merely proving a determinant nonzero, or merely making
`y(z_Q)-exp(x(z_Q))` small, does not establish (2.1).  Conversely, once
(2.1)--(3.2) are proved, the previously uncontrolled selected-sheet norm is
replaced by an ordinary product-formula estimate on `G_D(z_Q)`.

## Status

- `THEOREM`: genericity forbids any nonzero fixed algebraic residual that
  vanishes at the selected exponential point.
- `THEOREM`: a nonconstant algebraic function cannot have exact first-order
  flatness at the generic point.
- `THEOREM`: the Taylor transfer estimate (2.3)--(2.5).
- `TARGET`: construct the scale-dependent algebraic Hermite section with the
  simultaneous small-jet bound (2.1) and strict slope (3.2).


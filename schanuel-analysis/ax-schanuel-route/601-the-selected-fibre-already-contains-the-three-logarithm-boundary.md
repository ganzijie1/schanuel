# The selected fibre already contains the three-logarithm boundary

## Status

`ARITHMETIC SPECIALIZATION FRONTIER / BAKER INSUFFICIENT / LOGARITHMIC PERIOD REDUCTION`.

After Notes 595--600, the unresolved statement is no longer a generic
Ax--Schanuel estimate.  In the matched branch it is a pointwise assertion of
the following shape.  Let `u_1,u_2,c` be `Q`-linearly independent,

\[
 e^c\in\overline{\mathbf Q}^{*},
 \qquad
 \operatorname{trdeg}_{\mathbf Q}\mathbf Q(u_1,u_2,e^{u_1},e^{u_2})=2,    \tag{0.1}
\]

and suppose the missing equality surface forces `c` to be algebraic over the
field in (0.1).  The desired relative theorem is that this cannot happen.
Functional Ax--Schanuel does not apply to the isolated fibre `c=log q`.

## 1. The pure logarithmic specialization

Take

\[
                  u_1=\log 2,
 \qquad u_2=\log 3,
 \qquad c=\log 5,                                      \tag{1.1}
\]

with compatible branches.  The three numbers are `Q`-linearly independent:
a rational relation would exponentiate to `2^a3^b5^c=1`, forcing all three
integer exponents to vanish.  The hypothesis in (0.1) becomes

\[
             \operatorname{trdeg}_{\mathbf Q}\mathbf Q(\log2,\log3)=2,
\tag{1.2}
\]

which is itself the two-logarithm Schanuel assertion.  The prohibited
conclusion `log 5` algebraic over that field would then give

\[
             \operatorname{trdeg}_{\mathbf Q}
             \mathbf Q(\log2,\log3,\log5)=2,                \tag{1.3}
\]

contradicting the three-logarithm instance of Schanuel.  Consequently a
uniform proof of the relative target RLI-2 would, even on the pure toric
constant fibre, prove new algebraic independence of logarithms of algebraic
numbers.

This does not prove that RLI-2 is equivalent to the full logarithmic case:
RLI-2 assumes the lower-dimensional equality (1.2), while the latter is
unknown.  It does show that the isolated-fibre obstruction is at least as
deep as the first genuinely algebraic-independence cases of Schanuel.

## 2. Why Baker and Lindemann do not close the fibre

Baker gives `Qbar`-linear independence of logarithms of multiplicatively
independent algebraic numbers.  It does not exclude a polynomial relation
among `log 2`, `log 3`, and `log 5`.  Lindemann--Weierstrass controls
exponentials of algebraic numbers, whereas (0.1) asks for exponentials of
nonconstant algebraic functions of the logarithmic variables and a
transcendental specialization of the base parameter.

The same gap appears in the explicit cylinder of Note 599.  Substituting
`s=log 2` produces equations involving algebraic functions of `log 2` and a
second logarithmic parameter.  No known theorem turns those equations into
an algebraic contradiction without assuming a Schanuel-type statement.

## 3. Consequence for theta and interpolation

An interpolation determinant can be useful only after two independent inputs:

1. polynomial descent of the coefficient system, so that a finite-rank
   arithmetic differential equation exists (Note 598); and
2. a selected-fibre theorem excluding the algebraic dependence in (0.1).

Note 600 shows that finite theta levels and higher jets cannot supply the
second input by invariant completion.  They may improve a determinant once a
number-field horizontal section is already present, but they cannot create
the missing arithmetic specialization.

## 4. Verdict

`PROVED`: the matched-cylinder target contains a pure logarithmic period
boundary at least as deep as the conditional passage from
`log 2,log 3` to `log 5`.

`EXCLUDED`: treating Baker's linear-form theorem or Lindemann--Weierstrass as
an algebraic-independence theorem for this fibre.

`OPEN`: prove RLI-2 by a genuinely new relative specialization theorem, or
add geometric hypotheses strong enough to remove the equality fibre before
the theta/interpolation stage.


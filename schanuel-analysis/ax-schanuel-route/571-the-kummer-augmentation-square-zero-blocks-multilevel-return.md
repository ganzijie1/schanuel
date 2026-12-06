# The Kummer augmentation square zero blocks multilevel return

## Status

`EXACT DEPTH-ONE NO-GO`.  The Kummer G-connection of Note 567 is genuinely
arithmetic, but its branch augmentation ideal has square zero.  Therefore
the primitive ternary wedge residual has only first Kummer difference.
Multilevel theta differences become nonzero only after passing to tensor or
symmetric powers; every equivariant return to the original wedge kills
their higher augmentation grades.  A framed nonequivariant return can leave
a scalar, but that scalar is a comparison factor in the sense of Note 556.

## 1. The augmentation algebra is square-zero

Use the basis `e_0,e_1,e_2,e_3` for the connection of Note 567 and put

\[
 N_i=E_{i0},\qquad 1\le i\le3.                               \tag{1.1}
\]

Then

\[
 \Omega=\sum_{i=1}^3N_i\,d\log Y_i,
 \qquad N_iN_j=0\quad\hbox{for all }i,j.                    \tag{1.2}
\]

Thus the nontrivial part `J=(N_1,N_2,N_3)` of the monodromy algebra satisfies

\[
                              J^2=0.                         \tag{1.3}
\]

For a branch translation `m in Z^3`, the solution vector transforms by

\[
 T_mF=F+2\pi i\sum_i m_i e_i,
 \qquad T_m=1+2\pi i\sum_i m_iN_i.                          \tag{1.4}
\]

Equation (1.3) gives `T_mT_n=T_(m+n)` without any quadratic branch term.

## 2. The primitive wedge has only one nonzero difference

Write the wedge residual as the algebraic contraction

\[
                              R=C(b)F,                       \tag{2.1}
\]

where `C(b)` is the matrix representing
`V wedge (log Y-A)`.  Its branch difference is

\[
 \Delta_mR=(T_m-1)R
           =2\pi i\,V\wedge m.                              \tag{2.2}
\]

The right side is independent of the logarithm branch.  Hence

\[
                    \boxed{\Delta_n\Delta_mR=0}             \tag{2.3}
\]

for every pair of levels or branch directions.  In particular, an orbit
matrix made only from branch translates of `R` has branch-polynomial degree
at most one.  Adding more theta levels does not create successive vanishing
orders of the same primitive residual.

This is stronger than a dimension count: (2.3) is an identity in the
algebraic Kummer differential module.

## 3. Multiplication levels also give only comparison scalars

Under Kummer multiplication `Y -> Y^q`, normalized logarithmic increments
transform as

\[
                              L_z\longmapsto qL_z.            \tag{3.1}
\]

If the ruled data are scaled compatibly,
`(A,V,Y) -> (qA,qV,Y^q)`, then

\[
 V\wedge(\log Y-A)longmapsto q^2R.                         \tag{3.2}
\]

Thus a same-residual multiplication return has the form

\[
                              R_q=u_qR                       \tag{3.3}
\]

with an explicit level scalar `u_q`.  Its finite valuation and its
archimedean normalization belong to the same comparison line.  By the exact
divisor ledger of Note 556, `u_q` is not a residual-dependent gain.

There is also a local multiplicity obstruction which does not use the
adelic ledger.  By Note 564, in the completed local ring of the base curve
at `b_0`, the coordinates of `R` generate the parameter ideal `(s)`.  If an
algebraic same-residual return is

\[
                              \widetilde R=uR,
                 \qquad u\in\overline {\mathbb Q}(B),        \tag{3.4}
\]

then every nonzero `u` is a unit at the `Qbar`-generic point `b_0`: a zero
or pole of a nonzero rational function on `B/Qbar` is a closed algebraic
point.  Hence

\[
                  \operatorname {ord}_{b_0}(\widetilde R)=1. \tag{3.5}
\]

An algebraic theta comparison factor therefore cannot raise the selected
multiplicity at all.  To obtain order at least two, the return coefficient
must itself have a new transcendental zero at `b_0`, which is an additional
incidence rather than amplification of the old one.

## 4. Why tensor powers do not evade the obstruction

On `Sym^d(F)` or `F^(tensor d)`, the induced augmentation ideal need not
square to zero.  Iterated differences can therefore produce monomials of
degree up to `d`.  But these terms lie in higher augmentation grades.

Let

\[
 \rho:\operatorname {Sym}^d(F)\longrightarrow F             \tag{4.1}
\]

be a Kummer-monodromy-equivariant algebraic return.  Equivariance gives

\[
                     \rho(J^kM)\subset J^kF=0,
                     \qquad k\ge2.                           \tag{4.2}
\]

Consequently every genuinely multilevel term is killed on return to the
primitive connection.  Only augmentation degrees zero and one can survive.

If one instead multiplies solution coordinates before returning, the
surviving local equations are powers or products of the simple residual.
Their ideals are Rees-type thickenings such as `(R^d)`, not a new fixed
horizontal ideal.  Notes 503 and 531 show that increasing their colength
does not contradict the reduced circuit ideal.  If the return is made
nonequivariant by choosing an external theta vector, the choice supplies a
frame; the resulting coefficient is again the comparison factor of Notes
515 and 556.

## 5. Consequence for interpolation determinants

There are exactly three possibilities for a multilevel theta--interpolation
matrix built from this Kummer module:

1. it stays in the primitive module, where all second differences vanish by
   (2.3);
2. it moves to higher tensor degree, where higher differences exist but an
   equivariant return to `R` kills them by (4.2); or
3. it uses a framed return, where the surviving level factor is a
   comparison scalar and has zero net adelic density.

Therefore ordinary multilevel Kummer/theta lifting cannot turn the exact
simple zero of Note 564 into higher multiplicity on the **same** wedge
residual.  A successful construction must introduce a non-square-zero
mixed extension whose higher augmentation class maps horizontally to the
actual circuit Fitting quotient, not merely to a tensor power of its local
equation.

## 6. Refined target

The remaining live target is a depth-two mixed correspondence `E` with a
strict map to the circuit truncation such that

\[
 J_E^2\ne0
 \quad\hbox{and}\quad
 J_E^2E\longrightarrow H_N\otimes R_N/I_{\exp}              \tag{6.1}
\]

is nonzero after removing vertical and comparison torsion.  The second
condition is essential: a nonzero theta square inside an auxiliary tensor
category does not by itself reach the primitive wedge ideal.

## 7. Verdict

`PROVED`: the primitive Kummer connection and its wedge residual have
square-zero augmentation and no second branch difference.

`PROVED`: higher theta differences in tensor powers vanish under every
equivariant return to the primitive residual; multiplication returns only
level scalars.

`OPEN`: a genuinely depth-two mixed extension with a strict horizontal map
to the actual circuit Fitting quotient.

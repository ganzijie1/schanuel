# The two-Farey Padé tower is a primitive frame, not a common-smallness ideal

## Status

- **THEOREM:** two consecutive algebraic Padé residuals generate the unit ideal on the punctured additive chart after inverting `2`.
- **THEOREM:** the complete consecutive-level coefficient matrix is a split surjection of rank two there.
- **BARRIER:** stacking scalar Padé levels cannot by itself create a positive Fitting slope or an unbounded common vanishing packet.
- **TARGET:** any gain must survive after quotienting out this primitive Padé frame and must therefore lie in the nonsplit circuit-defect coupling.

## 1. Algebraic residual sections

Retain the integral diagonal Padé polynomials of Notes 781--782 and put

\[
 Q_n(x)=P_n(-x),\qquad L_n(x,y)=yQ_n(x)-P_n(x).       \tag{1}
\]

Each `L_n` is an algebraic section on `G_a x G_m`.  At a selected
exponential point `(c,e^c)`, its complex value is the negative Padé
remainder:

\[
 L_n(c,e^c)=e^cP_n(-c)-P_n(c)=-E_n(c).              \tag{2}
\]

Thus every individual level is archimedean-small as `n` grows.

## 2. Consecutive residuals have a unit Bezout relation

Eliminate `y` between two consecutive levels:

\[
\begin{aligned}
 Q_{n-1}L_n-Q_nL_{n-1}
 &=Q_{n-1}(yQ_n-P_n)-Q_n(yQ_{n-1}-P_{n-1})\\
 &=-\left(P_nQ_{n-1}-Q_nP_{n-1}\right).
\end{aligned}
\]

By the adjacent determinant identity of Note 781,

\[
 \boxed{Q_{n-1}L_n-Q_nL_{n-1}
       =2(-1)^n x^{2n-1}.}                          \tag{3}
\]

Let

\[
 R=\mathbb Z[1/2,x,x^{-1},y,y^{-1}].
\]

The right side of (3) is a unit in `R`; hence

\[
 (L_{n-1},L_n)=R.                                   \tag{4}
\]

So the two small complex numbers in (2) do not define simultaneous
finite-place divisibility.  Their archimedean smallness is exactly balanced
by the large coefficients in the Bezout relation (3).

## 3. Smith/Fitting interpretation of all consecutive levels

For any interval of levels `n,...,n+T`, form the coefficient matrix

\[
 M_{n,T}=\begin{pmatrix}
 -P_n&Q_n\\
 -P_{n+1}&Q_{n+1}\\
 \vdots&\vdots\\
 -P_{n+T}&Q_{n+T}
 \end{pmatrix}.                                     \tag{5}
\]

Every adjacent maximal minor equals a unit times `2x^(2m-1)`.  Therefore,
over `R`, one adjacent `2 by 2` block is invertible.  The map

\[
 R^{T+1}\xrightarrow{M_{n,T}^{,t}}R^2             \tag{6}
\]

is split surjective, its cokernel is zero, and its zeroth Fitting ideal is
the unit ideal.  Extra Padé levels only give further rows in an already
primitive rank-two frame.

This also explains the normalized identity

\[
 {P_n\over Q_n}-{P_{n-1}\over Q_{n-1}}
 ={2(-1)^{n+1}x^{2n-1}\over Q_nQ_{n-1}}.            \tag{7}
\]

The small denominator-normalized difference in (7) comes entirely from
division by the large `Q` values.  Clearing the integral lattice returns
the unit numerator (3).

## 4. Consequence for a Hasse--Wronski stack

Applying Hasse jets in a circuit parameter to (3) gives a triangular
Leibniz packet whose zeroth component is already a unit on the chosen
punctured chart.  Hence no determinant built solely by stacking jets of
the scalar `L_n` can acquire a common Fitting divisor before an additional
circuit-defect quotient is imposed.  The complete Hasse carrier of Note 779
preserves this conclusion because it is unimodular.

In particular, the fixed adjacent Pluecker charge of Note 782 does share
evaluation height, but it does so by making the Padé coefficient frame
primitive.  It does **not** cancel the radial terminal factorial of Notes
271 and 319: that factorial lies in the subsequent selected-residual
contraction, whereas the Padé frame has already become a unit before that
contraction.

## 5. The corrected coupled target

A successful joint determinant must first quotient the primitive frame
(5)--(6) against the circuit logarithmic defect

\[
 \omega_i=d\log y_i-dx_i
\]

and produce a nonsplit Schur complement.  Its positive arithmetic length
must remain after the unit Bezout relation (3) is used.  Equivalently:

> If setting `omega=0` or forgetting the irregular exponential path leaves
> the proposed positive Fitting ideal unchanged, then that ideal is an
> artifact; the pure Padé tower has unit Fitting ideal by (4).

This is now a sharp acceptance test for every Padé--Hasse construction.  It
does not rule out a mixed determinant, but it prevents the bounded
`+/-2` adjacent minor from being counted as the missing finite slope.


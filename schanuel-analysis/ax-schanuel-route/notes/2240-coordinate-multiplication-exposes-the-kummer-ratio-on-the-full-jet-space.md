# Note 2240. Coordinate multiplication exposes the Kummer ratio on the full jet space

**Status correction.**  The full-jet multiplication identity and the
adjugate exposure are exact.  Repeating the *global* adjugate once per
scalar row would repeat its determinant character and a scalar packet is
too thin.  The identity is now the algebraic input to the local
Catalan/Hankel amplifier PKHA of Note 2242.

## 1. The diagonal slice is not uniform in the separated weights

Note 2236 gives an exact diagonal-jet realization by taking
\(h=\lambda\). For each fixed set of weights it has positive density as
\(H\to\infty\), but the density depends on the ratio of the source and
jet weights. In the parameter scheme of arXiv:2611.39117 that ratio is
separated exponentially in the auxiliary parameter \(T\). Hence the
diagonal slice is a useful exact model, but its density is not a uniform
input to the final \(T\)-ledger.

There is a full-jet replacement that has no such loss.

## 2. Multiplication by a torus coordinate on jets

Let \(E_H\) be the reference evaluation map from the allowed polynomial
columns to the truncated row-jet space. Select any square nonzero minor
\(B_H\) whose columns have enough fixed frequency slack that multiplication
by \(Y_i\) remains in the allowed column simplex. Let \(B_{H,i}\) be the
matrix obtained by replacing every selected polynomial column \(F\) by
\(Y_iF\).

At center \(c\), substitution sends \(Y_i\) to
\(b_{c,i}(1+t_i)\). Therefore on coefficient rows
\((\lambda,\beta)\),

\[
 (M_iv)_{c,\lambda,\beta}
 =b_{c,i}\bigl(v_{c,\lambda,\beta}
              +v_{c,\lambda-e_i,\beta}\bigr),      \tag{2.1}
\]

with the negative-index term zero. Consequently

\[
 \boxed{B_{H,i}=M_iB_H,\qquad
 M_i|_c=b_{c,i}U_i,\quad U_i=I+S_i.}               \tag{2.2}
\]

Here \(S_i\) is a nilpotent integral shift on the finite jet Ferrers set.
It is the same at every center,

\[
 \det U_i=1,qquad
 U_i^{-1}=I-S_i+S_i^2-\cdots                         \tag{2.3}
\]

is integral, and no center or interpolation height enters its Smith
content.

The frequency slack costs one fixed column weight. Taking the reference
minor at scale \(H-w(Y_i)\) changes the row count by only
\(O(H^{n+m-1})\), so the construction has density \(1-o(1)\), uniformly
in the outer limit \(H\to\infty\) after the weights are fixed.

## 3. Adjugate exposure without division

Multiply (2.2) by the adjugate of \(B_H\):

\[
 C_{H,i}:=B_{H,i}\operatorname {adj}(B_H)
 =\det(B_H)M_i.                                    \tag{3.1}
\]

This is a polynomial matrix in algebraic entries of \(B_H,B_{H,i}\). Its
diagonal coordinate at row \((c,\lambda,\beta)\) is

\[
 (C_{H,i})_{(c,\lambda,\beta),(c,\lambda,\beta)}
 =\det(B_H)b_{c,i}.                                \tag{3.2}
\]

For an oriented Kummer edge \((c_0,c_1)\) adapted to an embedding, put

\[
 V_i=\det(B_H)\sigma(b_{c_0,i}),\qquad
 U_i=\det(B_H)\sigma(b_{c_1,i}),\qquad D_i=U_i-V_i. \tag{3.3}
\]

Then on **every** local jet coordinate,

\[
 \boxed{\frac{D_i}{V_i}=a_i^{-|A|}-1.}             \tag{3.4}
\]

Equations (2.3) and (3.1) show that exposing these diagonal coordinates
requires only a unitriangular row normalization and an adjugate/compound
coordinate. There is no thin diagonal-jet restriction and no division in
the algebraic construction.

## 4. Nonvanishing and quantifiers

The reference interpolation theorem supplies arbitrarily large scales
with \(B_H\ne0\). The analytic estimate of Proposition 12.3 is uniform in
the selected minor, so the selection may be made before applying each
embedding. Equation (3.1) then holds at every embedding, while the
embedding-dependent edge ordering has unit content by Note 2239.

The homogeneous logarithm kernel, Cartesian nonvanishing choice and ABP
of Notes 2232--2235 may now be applied to (3.3). Since every retained jet
coordinate supplies the same ratio, relation reservoirs are available on
a \(1-o(1)\) fraction of the reference row space.

## 5. Updated ERG gate

This closes the weight-uniform density and center-basis parts of ERG. The
remaining theorem is an adjugate reservoir-content estimate:

1. allocate the powers of \(\det(B_H)b_{c,i}\) required by the homogeneous
   ABP inside a compound determinant without paying \(\det(B_H)\) twice;
2. retain the labelled-collision upper bound after applying the integral
   unitriangular operators \(U_i^{-1}\);
3. compute the determinant character of the chosen adjugate/ABP
   representation and compare it with the pivot-reservoir normalization
   of Note 2238.

Unlike the earlier adjacent-column frame problem, all three items now
refer to one already nonzero selected minor \(B_H\).

## 6. Verification

Run `python tools/check-note2240-coordinate-multiplication.py`.

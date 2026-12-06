# Arithmetic norm gate for the isolated-fibre interpolation argument

## 1. Exact lemma

Let `K` be a fixed number field of degree `d`, and let
`Delta_T in K^*` be the determinant produced at interpolation order `T`.
Assume that there is a denominator bound `D_T >= 1` such that

\[
 I_T=D_T^{M_T}\Delta_T\in\mathcal O_K\setminus\{0}.       \tag{1}
\]

Then

\[
 \prod_{\sigma:K\hookrightarrow\mathbf C}|\sigma(I_T)|
   =|N_{K/\mathbf Q}(I_T)|\ge1.                         \tag{2}
\]

Consequently, if the analytic interpolation estimates imply

\[
 \prod_{\sigma}|\sigma(\Delta_T)|
   <D_T^{-dM_T},                                           \tag{3}
\]

then (1) is impossible.  This is the exact arithmetic contradiction needed
after the Ax--Schanuel defect has forced the determinant to vanish.

## 2. What the local determinant work must provide

The stable-boundary and high-order-core calculations are sufficient only for
the following local assertion:

*the leading coefficient of `Delta_T` is nonzero in `K` for every `T` in the
chosen packet.*

They do not by themselves provide (1) or (3).  To use the norm gate one must
also prove:

1. a fixed coefficient field `K`, independent of `T`;
2. a uniform denominator exponent `M_T` and explicit `D_T`;
3. a product over all embeddings of the analytic determinant bound;
4. a strict saving in (3), not merely `O(1)` or a bound at one embedding.

## 3. Why this is the correct specialization interface

The positive-dimensional Ax--Schanuel inequality controls the generic branch
of an inverse system.  At an isolated arithmetic fibre it supplies the
vanishing/defect hypothesis for the interpolation determinant, while the norm
gate supplies the contradiction at the specified algebraic coefficient field.
Thus no generic-specialization inference is being made: arithmetic enters
only through (1)--(3).

## 4. Current status

The high-order core identity of Note 1149 supplies the local nonzero leading
term for the first nontrivial `3x3` core.  A fixed-field denominator theorem
and the uniform conjugate product estimate remain open.  Until those are
proved, the Ax--Schanuel route is not a proof of Schanuel.


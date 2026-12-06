# The Airy second Smith layer is local data, not yet a global product-formula surplus

## Status

- **THEOREM:** the complete rank-two cubic Airy determinant is globally
  weight-balanced; its two local slopes sum to the determinant weight.
- **THEOREM:** isolating a high local Smith ideal by global
  principalization incurs an archimedean/height cost of the same normalized
  size.  A local `2/3` exponent is not by itself a product-formula gain.
- **BARRIER:** the pure tensor determinant `H_Gamma tensor K_N` of Note 807
  merely repeats a balanced Airy factor and cannot close the final
  inequality.
- **TARGET:** identify the first Airy Fitting layer with an already present
  circuit/Hermite constraint inside one nonsplit pushout, so that the second
  layer occurs as a genuine cross-Fitting quotient rather than a scalar
  Airy factor.

## 1. Weight--slope balance

For an ordinary cubic Airy fibre, write the two Frobenius eigenvalues as
`alpha,beta`.  Their normalized `p`-adic slopes are

\[
 \lambda_1=1/3,
 \qquad
 \lambda_2=2/3,                                            \tag{1.1}
\]

while every complex conjugate has absolute value `p^(1/2)`.  Moreover

\[
 \alpha\beta=p\cdot(\text{root of unity}),                 \tag{1.2}
\]

in the standard normalization.  Hence

\[
 \lambda_1+\lambda_2=1,                                   \tag{1.3}
\]

exactly the complex determinant weight.

At the coefficient-field level one must weight finite places by their local
degrees.  In the simplest two-prime splitting pattern the average is

\[
 {1\over2}{1\over3}+{1\over2}{2\over3}={1\over2},          \tag{1.4}
\]

equal to the complex weight of one eigenvalue.  Formula (1.4) is only an
illustration; the general equality is the product formula for the algebraic
Frobenius eigenvalue.

## 2. Principalizing a local Smith ideal pays back its norm

Let `E` be a number field containing the matrix entries and let `v|p`.
Suppose a local cyclic quotient contains

\[
 \mathfrak p_v^{e_N},
 \qquad e_N={2N\over3}+O(1).                               \tag{2.1}
\]

The normalized logarithmic contribution is

\[
 {n_v\over[E:\mathbb Q]}e_N\log p.                        \tag{2.2}
\]

Any global element generating (2.1), after a bounded class-group
correction, has height at least (2.2) up to `O(1)`.  This is just the product
formula (or the norm of the ideal).  Therefore turning the second local
Fitting ideal into a scalar algebraic coefficient does not produce a strict
margin.

The same audit is visible without eigenvalues.  Note 806 gives

\[
 \det K_N=\det K_0\,(\det F)^N.                            \tag{2.3}
\]

The growing factor is `p^N` up to a unit and has archimedean size `p^N`.
Its local valuation and global height match exactly.

## 3. Why the pure Hermite tensor is insufficient

Note 807 proves

\[
 \det(H_\Gamma\otimes K_N)
 =(\det H_\Gamma)^2(\det K_N)^{|\Gamma|}.                  \tag{3.1}
\]

Thus the Airy part of this determinant is a scalar balanced factor repeated
`|Gamma|` times.  Its local Smith decomposition is useful for designing a
quotient, but (3.1) itself gives no new global smallness.  Multiplying a
Hermite certificate by (3.1) cannot turn a critical product-formula
inequality into a strict one.

This corrects the tempting comparison of a local `2/3` slope with the
complex `1/2` weight.  A single local place must be weighted by its local
degree, and all conjugate places and principalization costs must be retained.

## 4. The only admissible use of the second layer

Let `I_circ` be the pre-existing selected circuit/Hermite Fitting ideal and
let

\[
 I_1(K_N)\subset I_2(K_N)                                 \tag{4.1}
\]

be the first and second local Airy determinantal ideals.  The required
construction is not the product `I_circ I_2`.  It is a nonsplit pushout or
mapping-cone square proving, up to a fixed ideal,

\[
 \boxed{I_1(K_N)=I_{\rm circ}\quad\text{inside the same
 selected residual module},}                               \tag{4.2}
\]

and then retaining the cross quotient

\[
 I_2(K_N):I_1(K_N).                                        \tag{4.3}
\]

Condition (4.2) prevents the low Airy layer from being introduced as a new
independent scalar factor.  Condition (4.3) must appear as torsion in the
same global cokernel, not as a separately principalized ideal.  Only then
can Hermite smallness and the high finite-place layer interact
non-factorably.

This is the precise algebraic meaning of “the multilevel lift passes the
multiplicity.”  Notes 806--809 prove every local and Ferrers prerequisite;
they do not prove (4.2).

## 5. Refined final inequality

Let `S_H` be the selected archimedean Hermite saving, `H_H` its algebraic
height, and `C_cmp` all fixed-per-channel comparison charges.  A candidate
cross determinant must establish

\[
 S_H+\operatorname{length}_v\bigl((I_2:I_1)/I_{\rm old}\bigr)
 >H_H+H_{\rm other}+C_{\rm cmp},                            \tag{5.1}
\]

where `I_old` denotes divisibility already forced by the original circuit
matrix.  The length in (5.1) must be measured after the identification
(4.2); inserting the raw `2N/3` again would double count the Airy weight.

The next proof task is therefore a same-module Fitting identity, not a
larger numerical choice of `N`.

## 6. Verdict

`PROVED`: the pure Airy tensor is globally neutral despite its asymmetric
local Smith layers.

`OPEN`: the nonsplit equality (4.2) and cross quotient (4.3).  This is now
the unique place where a genuine global surplus could enter.

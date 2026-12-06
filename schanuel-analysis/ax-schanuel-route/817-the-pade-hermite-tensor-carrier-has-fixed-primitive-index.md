# The Padé--Hermite tensor carrier has fixed primitive index

## Status

- **THEOREM:** for any rational-curve Ferrers/Hermite carrier, tensoring with
  two consecutive unit-displacement Padé levels produces a determinant whose
  only non-Vandermonde content is a fixed power of (2).
- **THEOREM:** the sign is the product of the ordered confluent-Vandermonde
  sign and the explicit Padé level sign; arbitrary column permutations are
  accounted for by their permutation sign.
- **REDUCTION:** this is an integral multilevel carrier with no factorial or
  denominator growth in its primitive index.
- **OPEN:** identify this carrier, after period normalization, with the
  marked Airy/circuit Yoneda complex.

## 1. Tensor determinant

Let (Gamma={(i,r):0\le r<m_i}) be a Ferrers/Hermite shape of total size
(M), with distinct rational nodes (t_i). Let (H_Gamma) be its Hasse--
Hermite matrix. For two consecutive Padé levels at unit displacement, write

\[
 K_n=\begin{pmatrix}A_n&B_n\\ A_{n-1}&B_{n-1}\end{pmatrix},
 \qquad \det K_n=2(-1)^{n+1}.
\]

The tensor carrier (C_{Gamma,n}=H_Gamma\otimes K_n) has

\[
 \det C_{Gamma,n}
 =\det(H_Gamma)^2\det(K_n)^M
 =\left(\prod_{i<j}(t_j-t_i)^{m_i m_j}\right)^2
   \left(2(-1)^{n+1}\right)^M.                 	ag{1.1}
\]

Thus, after localizing away from (2) and the node differences, the carrier
is unimodular. In particular, the Padé level does not introduce a growing
primitive denominator or factorial index.

## 2. Sign convention

With nodes ordered increasingly on the real line and Hasse rows ordered first
by node and then by derivative order, the confluent Vandermonde factor is
positive. If the columns are reordered by (sigma), the sign is multiplied
by (operatorname{sgn}(sigma)). If the two Padé channels are swapped, the
sign is multiplied by ((-1)^M). Therefore (1.1) controls the sign for every
column convention; no hidden sign remains in the Airy comparison.

## 3. Why this is useful for the final route

The carrier separates the two ledgers:

- the Hermite geometry contributes only the explicit node divisor;
- the multilevel exponential carrier contributes the fixed prime (2);
- any linear finite-place growth must therefore come from the *extension
  class* placed above this carrier, not from interpolation content.

Consequently the missing comparison can be stated as a matrix identity on one
fixed primitive carrier:

\[
 \operatorname{gr}(\mathcal B_N)\simeq
 (H_Gamma\otimes K_n)\oplus
 (\text{period-normalized Airy linking column}),
\]

up to integral triangular gauges. Once this identity is available, the only
nontrivial valuation is the second Fitting quotient of the linking column;
the carrier itself cannot hide a compensating height charge.


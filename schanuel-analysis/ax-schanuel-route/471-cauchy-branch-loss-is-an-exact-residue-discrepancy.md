# Cauchy branch loss is an exact residue discrepancy

## Status

`THEOREM` for a simple p-adic-zero Cauchy block and its layerwise Smith
valuation.  `REDUCTION` of the remaining branchwise denominator to an
explicit sequence of residue-discrepancy energies.

## 1. Exact Cauchy valuation

Over a DVR, let `x_i`, `y_j`, and `chi` have distinct row and column
coordinates and nonzero denominators.  For

\[
 C_{ij}=\frac1{x_i+y_j-\chi},
\]

the Cauchy determinant formula gives

\[
 v(\det C)
 =\sum_{i<i'}v(x_i-x_{i'})
  +\sum_{j<j'}v(y_j-y_{j'})
  -\sum_{i,j}v(x_i+y_j-\chi).
\]

The first two terms are precisely the row and column Kummer--Vandermonde
volumes; the last is the irregular-zero proximity.

## 2. Layer identity

At modulus `Q=p^a`, define

\[
 R_u=\#\{i:x_i\equiv u\pmod Q\},
 \qquad
 C_v=\#\{j:y_j\equiv v\pmod Q\},
\]

and let `chi_a` be the residue of `chi`.  The contribution of this layer
to the determinant valuation is

\[
 L_a=\sum_u{R_u\choose2}
     +\sum_v{C_v\choose2}
     -\sum_uR_uC_{\chi_a-u}.
\]

Since both total counts are `n`, completing the square gives the exact
identity

\[
 \boxed{
 L_a=\frac12\sum_{u\bmod Q}
       (R_u-C_{\chi_a-u})^2-n.}
\]

Thus the residual loss after double Kummer is not an arbitrary height:
it is the negative part of a squared discrepancy between the row residue
distribution and the reflected column distribution.

Equality `L_a=-n` occurs exactly when the two distributions match.  This
explains why a central reverse permutation can retain one full factor of
`n` at every deep level.  Making the column distribution deliberately
different improves the valuation, but the available column reservoir
limits the possible discrepancy.

## 3. High-resolution interpretation

If `Q` exceeds the whole row-column sum window, all nonzero residue counts
are zero or one.  Then

\[
 L_a=-\#\{(i,j):x_i+y_j\equiv\chi_a\pmod Q\}.
\]

The bad edges lie on one antidiagonal and already form a matching.  A
rectangular source can delete columns meeting that antidiagonal.

For `Q <= n`, consecutive rows have nearly uniform residue counts.  A
column set of the same density can match the reflected distribution on a
positive proportion of all rows, so the layer retains linear loss.  This
is the local reason fixed-width redundancy cannot turn every periodic
Iwasawa layer into `O(1)` loss.

`BRANCHWISE REDUCTION.`  For a genuine simple p-adic zeta zero, summing
the displayed discrepancy over its nested moduli `t_p p^{a-1}` gives the
complete principal Cauchy-block valuation.  Further progress requires an
arithmetic bound on how many layers remain active and how deeply their
residue centers approach the sampled integer window; no additional
unknown determinant cancellation is hidden inside this local block.


# The multiplicity residual has four local sources

The multiplicity residual \(E_M\) of Note 2392 cannot be bounded using
only row collisions, column collisions and the row--column kernel gcd.
The first exact counterexample occurs at \(M=92\):

\[
 3089^2\mid 2^{71}3^{92}-1,
\]

while \(3089\) also occurs in historical shells \(49\) and \(72\).  Only
one new radial-primitive factor is involved, so neither a same-row pair,
a same-column pair nor a row--column pair sees the extra valuation.

This identifies a fourth, Wieferich-type source.

## The powerful packet

Write the radial-primitive shell as a product of its individual
cyclotomic values,

\[
 P_M=\prod_{s\in\partial[1,M]^2}P_{M,s}.
\]

Define the within-factor powerful packet

\[
 W_M=
 \prod_s\frac{|P_{M,s}|}{\operatorname{rad}(|P_{M,s}|)}.
\tag{2393.1}
\]

Thus

\[
 v_p(W_M)=\sum_s\max(v_p(P_{M,s})-1,0).
\]

Let

\[
 V_{2,M}=\prod_{i<M}(2^M-2^i),\qquad
 V_{3,M}=\prod_{j<M}(3^M-3^j)
\]

and retain the kernel-small factor

\[
 k_{1,M}=\gcd(A_M,C_M)
\]

from Note 2391.

## Four-source divisibility

For every \(M\),

\[
 \boxed{
 E_M\mid k_{1,M}V_{2,M}V_{3,M}W_M.}
\tag{2393.2}
\]

Here the four factors have disjoint conceptual roles:

1. \(k_{1,M}\): one new-row and one new-column factor are active;
2. \(V_{3,M}\): two or more factors on the new row are active;
3. \(V_{2,M}\): two or more factors on the new column are active;
4. \(W_M\): one individual cyclotomic value has valuation greater than
   one.

### Primewise proof

Fix \(p\nmid6\).  Put

\[
 h_s=v_p(P_{M,s}),\qquad
 N_p=\#\{s:h_s>0\}.
\]

The powerful packet pays

\[
 \sum_s\max(h_s-1,0),
\]

so after removing it there remains at most one unit of valuation for each
active shell point.

Among active points on one row, all but one are paid by pair collisions:
for \(j_1\ne j_2\),

\[
 \gcd(2^M3^{j_1}-1,2^M3^{j_2}-1)
 \mid 3^{|j_1-j_2|}-1.
\]

The product of these pair differences is \(V_{3,M}\), with more than
enough multiplicity.  The same argument on the new column gives
\(V_{2,M}\).

If active non-corner points remain on both the row and column, one further
unit is paid by

\[
 \min(v_p(A_M),v_p(C_M))=v_p(k_{1,M}).
\]

The corner \((M,M)\) pairs with another row point through \(V_{3,M}\) and
with another column point through \(V_{2,M}\).

Finally, \(E_M\) can contain at most

\[
 \max\left(\sum_sh_s-1,0\right)
\]

units: its defining lcm already contains one historical occurrence of
every prime in the residual.  The preceding four charges cover this
quantity, proving (2393.2).

## Consequence and remaining obstruction

The three geometric packets \(k_{1,M},V_{2,M},V_{3,M}\) are explicit
Hermite/Vandermonde determinants.  The only part not controlled by
ordinary collision geometry is \(W_M\).

Proving

\[
 \log W_M=o(M^2)
\tag{2393.3}
\]

would complete the multiplicity-lift half of Note 2392.  However,
(2393.3) is a genuine uniform squarefull-value problem for the family

\[
 \Phi_g(2^u3^v).
\]

It cannot be silently inferred from ordinary Zsigmondy or BCZ theorems.
The \(M=92,p=3089\) event demonstrates exactly why a separate
Wieferich/powerful-part estimate is required.

The checker finds the failure of the three-source statement at \(M=92\)
and verifies the corrected four-source valuation bound through \(M=100\).

## Verification

Run

    python tools/check-note2393-four-source-multiplicity-bound.py

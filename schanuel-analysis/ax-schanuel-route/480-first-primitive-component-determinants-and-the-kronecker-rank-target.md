# First primitive component determinants and the Kronecker rank target

## Status

`FINITE EVIDENCE` at levels three and five.  `TARGET` for a confluent
Frobenius--Kronecker determinant formula proving all-order rank.

## 1. Direct target computation

Use the exact primitive sheets from Note 478, quotient each sheet by sign,
and evaluate at `a_b=3.676164103264732877...`.  For `Q=3` there are four
primitive sign classes on each sheet, hence eight columns.  With rows of
weights

\[
 6,12,\ldots,48,
\]

the row-normalized `8` by `8` determinant is nonzero.  Increasing the lattice
truncation gives

\[
 \begin{array}{c|c}
 B&\log|\det|\\ \hline
 9&-97.6512414\\
 13&-97.6514475\\
 17&-97.6515019\\
 23&-97.6515096.
 \end{array}
\]

At `Q=5`, the two sheets give twenty-four columns; the corresponding weights
run from `6` through `144`.  Truncations `B=9,13` give row-normalized logarithms
`-1739.0640` and `-1739.0994`.  These computations rule out the simplest
sheet coincidence or target-rank collapse, but do not prove uniform
nonvanishing.

## 2. Kronecker generating function

Primitive residue Eisenstein values are Fourier/Moebius projections of the
Eisenstein--Kronecker coefficients of the Kronecker theta section

\[
 \Phi(z,w;\tau)
 ={\theta'(0;\tau)\theta(z+w;\tau)
   \over\theta(z;\tau)\theta(w;\tau)}.                  \tag{2.1}
\]

Frobenius' elliptic Cauchy identity expresses a determinant of values
`Phi(x_i,w_j)` as a product of prime forms and one theta factor.  Conflating
the `x_i` at zero produces a determinant of Taylor coefficients in `z`.
Those coefficients are precisely the varying-weight Eisenstein--Kronecker
values, up to explicit factorial and period factors.

This suggests an exact route to Target 6.1:

1. apply the Frobenius identity to a complete torsion-point channel set;
2. take a divided-power confluent limit at `z=0`;
3. project from torsion characters to primitive residue components;
4. isolate the weight congruence `K mod 6` without losing rank;
5. prove that the residual theta factor is nonzero at `tau_b`.

## 3. The mod-six issue

The ordinary confluent identity naturally gives consecutive Taylor orders.
The checkerboard/Kummer packet uses only `K,K+6,...`.  A six-ray filter in the
local variable formally extracts these orders, but it also splits the full jet
space into six blocks.  It is not yet proved that one block alone has the
required `J_2(Q)` rank.  Expanding to all even weights may restore rank, but
then the Kummer periods and finite leading coefficient must be recomputed.

### TARGET 3.1 (sparse Frobenius determinant)

Derive a nonzero product or minor formula for

\[
 \det(E_{K+6i,v_j}(\tau_b))_{0\le i,j<n}               \tag{3.1}
\]

on a Galois-stable primitive component set, with all factorial, Fourier, and
exact-order-torsion comparison lattices explicit.  The finite computations
above are the first tests of (3.1).

Even if (3.1) is proved, the prime-form product must be compared with the
source Pluecker lattice: an exact product formula can certify rank while still
being adelically neutral after saturation.


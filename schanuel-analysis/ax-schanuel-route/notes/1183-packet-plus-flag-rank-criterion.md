# Packet-plus-flag criterion for the boundary rank chain

This note isolates the part of the all-order Plücker problem that is now
elementary linear algebra.

Let `M` be the finite coefficient-row space, `O` the old-row image, and
`Theta_n` the triangular Hermite packet.  Put `A=O+Theta_n` and let `H_n`
be the selected half packet.  Suppose the following two properties hold in
the associated graded for the output filtration:

* (packet) the ordered triangle packet has independent diagonal coefficients
  `1/i!`, and the odd packet has diagonal coefficients `-1/(i-1)!`;
* (flag) for every prefix `H_{n,<=k}`,
  `H_{n,<=k} ∩ (A+F_{<J}M)=H_{n,<=k}∩A`, and the successive top classes
  are nonzero.

Then the joint matrix with triangle columns first and half columns second is
  block upper triangular in the filtration quotient.  Its triangle diagonal
  is the packet diagonal, while its half diagonal is a reciprocal-factorial
  Ferrers minor.  Hence every joint cofactor is nonzero, with sign equal to
  the packet sign times
  `(-1)^{h(h-1)/2}` and the explicit column-sorting sign.

## Proof

Choose lifts compatible with the filtration.  Packet triangularity removes
all lower-order terms from the triangle columns by unitriangular column
operations.  The flag equality says that no nonzero half prefix can be
absorbed by old rows plus lower filtration terms.  Therefore elimination of
the triangle columns cannot change the first nonzero graded term of any half
column.  The top graded half coefficients are exactly the operator
`A(Y)=(e^Y-1)/Y`; on ordered pure-Y levels they are

`1/(r_i+c_j)!`.

The reciprocal-factorial strict-sign-regularity theorem (Note 1106) gives a
nonzero determinant for every strictly increasing row and column subsequence.
Thus the associated-graded joint cofactor is nonzero.  A filtered determinant
with nonzero initial coefficient is itself nonzero.

This proves the old-layer rank increment `R-2` and the final current-layer
increment `2s` whenever the packet and flag hypotheses hold.

## What remains

The packet hypothesis is now an all-order theorem (Note 1118).  The flag
hypothesis is equivalent to the top-face exclusion `E_J=0` in the relative
FCL theorem (Note 1107), together with its one-dimensional prefix jumps.
Thus the former single “coupled Plücker lemma” splits into:

1. relative transport of `T,X,Y` to the old quotient;
2. successor/radial saturation of `A` on the finite half strings;
3. the top-face flag exclusion.

Finite modular audits through `s=5` show these conditions in the tested
windows, but they are not yet proved for arbitrary `s` in characteristic
zero.  This reduction removes the need to prove a global sign theorem for a
sum of equal-weight matchings: one only needs the flag exclusion, after
which strict sign regularity supplies the final determinant.

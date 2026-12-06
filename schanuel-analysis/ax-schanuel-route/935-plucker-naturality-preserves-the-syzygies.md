# Plucker naturality preserves the syzygies

Status: THEOREM for the abstract rank-two packet; REDUCTION for identifying the actual Farey/Hermite packet with this source.

Let X be a matrix with two columns. Its boundary packet is the collection

    p_ij = det(X_(i,j)),

the coordinates of the exterior square of the column map. For any channel
transition W in GL_2,

    p_ij(X W) = det(W) p_ij(X).

This is the two-column Cauchy--Binet identity. Thus the adjugate transition
from Note 934 changes every Plucker coordinate by one common determinant
factor, exactly the factor already recorded in the companion Fitting ideal;
it cannot create a separate scalar divisor for individual coordinates.

For four boundary rows the unique quadratic syzygy is

    p_01 p_23 - p_02 p_13 + p_03 p_12 = 0.

Right channel changes multiply every coordinate by det(W), so the relation is
multiplied by det(W)^2 and remains zero. An integral change of boundary basis
acts through exterior-square G and preserves the same Grassmannian relation.
The exact symbolic check is in
`tools/check_plucker_naturality_under_channel_transition.py`.

Consequently, once the local Hasse/cofactor packet is represented by one
common two-column source, the syzygy part of the etale overlap problem is
automatic: the matrices from Note 934 act functorially on the packet. The
remaining arithmetic input is narrower than before: prove that the actual
Farey/Hermite elimination factors through this common source on every
selected chart, with integral boundary twists of total height O(L log L).

This does not by itself prove that source-identification statement; it
removes the separate concern that the adjugate transition might break the
Plucker equations.

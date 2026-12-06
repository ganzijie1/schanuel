# The Padé channels have one common coefficient source

Status: THEOREM for the finite Padé/Hermite packet at the normalized chart; REDUCTION for transporting it over the selected etale grid.

For fixed L and defect order m, let B be the matrix whose columns are the
adjacent Padé pairs and let M be the row-evaluation matrix from Note 841.
The three normalized channels are obtained simultaneously as

    (P_0,Q_0; P_1,Q_1; P_2,Q_2) = B M^(-1) [e_0,e_1,e_2].

Thus the channel coefficient matrix is one common source matrix, not three
independent constructions. The A_k and B_k rows in Note 842 are obtained by
applying fixed derivative/Hermite row operators to this same matrix. Every
selected boundary minor is therefore a minor of one common source followed
by the single right change M^(-1). By Cauchy--Binet all six selected minors
share the same determinant factor det(M^(-1)); the factor is exactly the
already charged generalized-Vandermonde denominator.

The finite determinant and nonvanishing checks are implemented in
`tools/check_three_channel_pade_frame.py` and
`tools/check_three_channel_packet_naturality.py`. Consequently, at the
normalized chart the required same-line factorization is proved, including
column order and the Plucker syzygies.

The remaining transport statement is now only this: the normalized common
source must be carried to every selected etale chart by the prescribed
cofactor/Hermite transition, with no independent re-solving of the three
channels. Its denominator and fixed divisor must remain bounded by
O(L log L). If that transport is established, the local source factorization
from this note combines with the adjugate pairing of Notes 934--936.

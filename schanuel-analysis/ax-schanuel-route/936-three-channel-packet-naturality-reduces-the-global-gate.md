# Three-channel packet naturality reduces the global gate

Status: THEOREM for a common three-channel source; REDUCTION for the actual Farey/Hermite identification.

The six quantities in Note 842 are minors of one common six-by-three row
matrix: the rows are the three algebraic rows A_k and the three shifted
denominator rows B_k. If the three Padé channels are changed by one common
matrix W, then every three-by-three minor satisfies

    det((XW)_I) = det(X_I) det(W).

This is Cauchy--Binet. In particular, the selected six boundary minors all
acquire one common determinant factor. They cannot split into independent
channel divisors. The full Grassmann--Plucker relations are preserved because
all Plucker coordinates are acted on by the same exterior-cube scalar under
the right source change. An integral change of the six row basis acts through
the exterior cube and preserves the relations as well.

The finite check in `tools/check_three_channel_packet_naturality.py` verifies
the six-row/three-column model and a representative Gr(3,6) relation.

This removes the syzygy concern from the remaining global step. What is still
required is concrete and now sharply stated: construct, for the actual
Farey/Hermite elimination, one common integral source matrix W on every
selected etale chart, and show that its fixed boundary twist has total height
O(L log L). Once this factorization is established, Notes 934--935 imply
that the companion adjugate pairing glues with the same Plucker ideal rather
than an external direct-sum determinant.

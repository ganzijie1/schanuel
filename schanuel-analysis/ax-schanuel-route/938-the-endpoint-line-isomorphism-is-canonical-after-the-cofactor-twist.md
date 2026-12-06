# The endpoint line isomorphism is canonical after the cofactor twist

Status: THEOREM for the determinant-line gluing lemma; REDUCTION for the
integrality of the chart matrices on the complete selected grid.

Let two etale frames be related by

    Sigma_j = H_ij Sigma_i G_ij,

with H_ij and G_ij invertible after the fixed divisor twist. The cofactor
row is

    beta_i = (y Q_i adj(S_i), det(S_i)),

and its exact transformation is

    beta_j = u_ij beta_i H_ij^(-1),
    u_ij = det(H_ij) det(G_ij).

Hence, if a cokernel vector is represented by v_i in chart i and by
v_j=H_ij v_i in chart j, then

    beta_j v_j = u_ij beta_i v_i.                     (1.1)

The companion boundary line has the same transition u_ij. Therefore the
local assignment

    [v_i]  |->  (beta_i v_i) e_i^comp

is independent of the chart after the companion boundary basis is changed by
the inverse scalar required by (1.1). On triple overlaps the determinants
multiply, so these local assignments glue to one global determinant-line
isomorphism. No scalar Smith generator is chosen: the construction is on the
cokernel line and the intrinsic Fitting quotient.

The finite matrix check is in
`tools/check_endpoint_line_isomorphism.py`. Combined with the exact endpoint
identity of Note 920 and the common-source factorization of Note 937, this
removes the previously informal comparison morphism from the proof
architecture.

The only remaining arithmetic statement is that the fixed divisor twist makes
all H_ij and G_ij integral on the selected congruence grid and that its total
height is O(L log L). This is independent of Frobenius depth T; the intrinsic
companion quotient still supplies the T/6 margin.

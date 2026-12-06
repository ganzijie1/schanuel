# The F7 diagonal packet has a spanning set of high Katz hits

Status: THEOREM in every rank for the highest Smith layer; STRUCTURAL LEMMA
only for an adelic subspace-theorem exit. Note 974 supplies the corrected
full-flag packet carrying quadratic depth.

Let `k=F_7`, let `r>=1`, and let `ell=(ell_1,...,ell_r)` be a nonzero highest
Smith direction for the symmetric Katz Gram. For `v in k^r`, put

    R_v=diag(v_1,...,v_r).                                (1.1)

The residual high-direction pairing is

    ell^t R_v ell=sum_i v_i ell_i^2 = c_ell dot v,
    c_ell=(ell_1^2,...,ell_r^2).                         (1.2)

Because `ell!=0`, the covector `c_ell` is nonzero.

## 1. Hyperplane-complement spanning lemma

For any field `k`, nonzero covector `c in (k^r)^dual`, and

    H_c={v in k^r:c(v)!=0},                              (1.3)

one has

    span_k(H_c)=k^r.                                     (1.4)

Indeed choose `u` with `c(u)=1`. If `w in ker(c)`, then both `u` and `u+w`
belong to `H_c`, so `w=(u+w)-u` lies in its span. Together with `u`, this
spans `k^r`.

More precisely, if `w_2,...,w_r` is a basis of `ker(c)`, then

    u, u+w_2,...,u+w_r                                  (1.5)

is a basis of `k^r` contained in `H_c`. Thus the full packet contains `r`
linearly independent channels that all meet the DVR acceptance criterion
of Note 967, even though the highest direction is not known in advance.

Applied to (1.2), every member of this hidden basis retains the doubled
highest quotient

    (det K)^2 Fitt_(r-1)(K)^(-2).                        (1.6)

## 2. Integral and complex cost

Lift each element of `F_7` to `{0,1,...,6}`. Then

    ||R_v||_op<=6                                        (2.1)

at every complex embedding. Contracting the square Pade remainder with
`R_v` therefore changes its complex norm by at most the fixed factor six.
No determinant of the `7^r`-element packet is taken: the packet is a finite
set of candidate sections, and the subspace theorem is applied to the set
of their values at one scale. Hence the analytic overhead is `O(1)` per
member; merely recording the packet cardinality costs

    log(7^r)=r log 7=o(r^2).                              (2.2)

The construction is invariant under the integral congruence that puts the
symmetric Gram in diagonal DVR coordinates: transport the packet by the
same congruence. On overlaps this is the same tensorial diagonal-channel
bundle already descended in Notes 968--970.

## 3. Why this changes the exceptional-subspace interface

The `r` coordinate matrices `E_aa` of Note 968 guarantee only one hit; that
single value could lie in an unknown exceptional hyperplane. The enlarged
packet guarantees that the values satisfying the high-layer criterion span
the entire channel space. Therefore no one proper linear subspace can
contain every high-hit value.

This is the conclusion shape in the Absolute Parametric Subspace
Theorem: for one fixed twisted-height parameter `Q`, all sufficiently small
points are contained in one proper subspace selected from a finite list.
However, the quotient in (1.6) has valuation `2a_r`; the highest invariant
factor `a_r` is not the complete determinant depth and need not be
quadratic in `r`. Thus (1.4) alone does not provide a fixed positive
twisted-height exponent. The full Newton-row flag of Note 974 is required
for that quantitative step.

The spanning assertion itself is unconditional. Its valid use is either as
the top layer of the complete flag or as a fallback selector; it must not
be counted as the whole quadratic Katz surplus.

The checker `tools/check_f7_spanning_high_hit_packet.py` verifies (1.2)--
(1.5) exhaustively through rank four and by a constructive basis test
through rank twelve.

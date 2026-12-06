# The filtered component cokernel descends with subquadratic transition height

Status: THEOREM for tensorial descent and the transition-height ledger;
BARRIER remains for converting vertical quotient length into a horizontal
exceptional-intersection conclusion.

Notes 962, 967, and 969 produce three apparently chart-dependent objects:
the primitive-component Gram `K`, the filtered cross-adjugate, and the
full-staircase cokernel frame.  They are in fact tensorial and can be placed
on the same cofactor-etale grid with subquadratic transition cost.

## 1. Basis-free form

Let `V` be the rank-`r` weight/Hasse channel bundle.  The component pairing
gives a symmetric map

    K:V -> V^dual.                                    (1.1)

The all-rank cokernel construction of Note 969 is taken with target
`V^dual`, so its period difference is another map

    R:V -> V^dual.                                    (1.2)

Hence

    T_R=[K 0; R K] : V direct_sum V -> V^dual direct_sum V^dual  (1.3)

and its filtered cross-adjugate are independent of a chosen basis.  Under a
change `g` of `V`, both `K` and `R` transform by congruence, and
`adj(K)R adj(K)` transforms with the corresponding determinant-line twist.
The ideals `det(K)` and `J_K=Fitt_(r-1)(K)` are intrinsic, so the quotient

    (det K)^2 J_K^(-2)                              (1.4)

and the diagonal hitting packet of Note 968 glue on overlaps.

The primitive component monodromy is a permutation lattice preserving the
conjugation matrix `J_Q`; therefore `F J_Q F^t` already descends to the base.
No norm over the full torsion field and no Fourier discriminant occurs.

## 2. Cofactor/Hasse transition cost

Use the simultaneous two-centre grid of Note 773 with approximation
denominator `H`.  Its cofactor separation is `eta/H`, all conjugate sheets
remain in fixed compact sets, and the cleared rank-`r` channel determinant
cost is exactly

    r log H+O(r).                                      (2.1)

The complete Hasse translation matrix of Note 779 is triangular with
determinant one.  Between centres separated by `O(1/H)`, its operator and
inverse-operator logarithmic norms are

    O(r log H+r).                                      (2.2)

Tensoring with the rank-`r` coefficient bundle does not multiply the
operator norm by `r`; it repeats the same operator on each coefficient
direction.  The determinant remains one.  Thus the filtered packet, which
uses operator/quotient norms rather than the determinant of the entire
tensor space, pays (2.2), not `r^2 log H`.

## 3. Remaining transition terms

Choose the primitive component level `Q=Theta(sqrt(r))`, different from 7.
Note 963 shows that its nongeometric `Q`-primary cost is `O(sqrt(r)log r)`;
the row-geometric `Q^k` factors are product-formula neutral.  The normalized
full-staircase coefficient height is `O(r log r)` by Note 950.  Permutation
and conjugation transitions have norm one.

Taking

    H=r^kappa,  kappa>0 fixed,                       (3.1)

gives total transition height

    O(r log H+r log r)=O(r log r)=o(r^2).             (3.2)

This is strictly below the quadratic complete `p=7` determinant depth. It
is not automatically below the single highest Smith quotient retained by
the cross-adjugate: that quotient has order `2a_r`, which need not be
quadratic. The full quadratic depth must be retained as a complete local
flag (Note 974), not attributed to one Fitting quotient. The selector-free
diagonal packet adds only `O(log r)` by Note 968.

## 4. Consequence and remaining barrier

The following parts now coexist on one filtered adelic bundle:

1. the nonzero primitive-component Katz Gram;
2. its complete all-page `p=7` depth;
3. the doubled highest quotient in the filtered cross-adjugate, without a
   claim that this one quotient has quadratic length;
4. the all-rank primitive finite cokernel frame; and
5. the simultaneous complex-small Pade remainder packet.

Their transition height is `o(r^2)`.  This closes the local-to-global
*descent and height* issue stated in Note 969.

It does not close the final logical implication.  After characteristic-zero
base change, a purely vertical factor is a unit, and Note 944 shows that
positive filtered arithmetic degree alone does not create increasing
horizontal adic length.  A final theorem must use the filtered cross-class
to force either:

- a nonzero scalar product-formula contradiction without principalizing
  `J_K`; or
- a specialization-sensitive exceptional intersection/formal arc whose
  horizontal multiplicity grows with the filtered quotient.

The checker `tools/check_filtered_descent_height_ledger.py` verifies the
scale inequalities and the determinant-one Hasse transition model.

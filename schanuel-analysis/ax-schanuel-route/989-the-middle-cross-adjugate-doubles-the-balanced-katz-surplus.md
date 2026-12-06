# The middle cross-adjugate doubles the balanced Katz surplus

Status: THEOREM for the exact Smith-coordinate identity and **formal local**
constant window; NO-GO for promoting that window directly to a scalar
product-formula margin.  Note 990 proves that the `4S` factor is principal
and has zero total adelic degree.

Let `r=2k`, let `K` be generically invertible, and let `D` be the nonsplit
cross block.  The filtered block adjugate of Note 967 has cross term

    C_D=-adj(K) D adj(K).                                (1.1)

For row and column `k`-planes `I,J`, write the balanced coordinate

    b_(I,J)(M)=det(M[I,J])^2/det(M).                    (1.2)

It is a coordinate of the PGL-linearized line of Note 986.

## 1. Exact Smith-coordinate factorization

Put `K=diag(pi^a_1,...,pi^a_r)` with
`a_1<=...<=a_r`, and let `I,J` be the bottom `k` Smith directions on the
left and right.  Independent integral permutations may send these two
planes to different Pade row and column positions.  Since `adj(K)` is
diagonal, Cauchy--Binet has one term and gives

    b_(I,J)(C_D)
      =u_K b_(I,J)(D),                                  (1.3)

where

    v_pi(u_K)
      =4 sum_(i=1)^k(A-a_i)-2(r-1)A
      =2A-4A_bottom
      =4S_(r,k).                                        (1.4)

Here `A=sum_i a_i` and `A_bottom=sum_(i=1)^k a_i`.
Thus the two adjugate factors contribute two copies of the canonical
middle balanced quotient `Q_mid(K)` from Note 988.

If the selected block of `D` and `det D` are units, then

    v_pi(b_(I,J)(C_D))=4S_(r,k).                       (1.5)

This is the middle-rank analogue of Note 967's doubled highest-layer
quotient.

## 2. Correct constant and rank conversion

For the complete p=7 Katz ordering,

    4S_(r,k)=(7/12)r^2+O(r log r).                     (2.1)

Therefore the selected finite logarithmic contribution is

    c_cross r^2+O(r log r),
    c_cross=(7/12)log 7=1.135114... .                  (2.2)

This is exactly Note 960's corrected contribution when its total Pade rank
`N=2r` is converted back to quotient rank `r`:

    (7log 7/48)N^2=(7log 7/12)r^2.                    (2.3)

At the complex place choose independent unit permutations so the left
plane becomes the lowest Pade row half and the right plane the highest
column half.  Note 984 gives

    log|b_(I,J)(P_r)|
      =c_P r^2+O(r log r),
    c_P=(9/4)log 3-3log 2.                              (2.4)

The formal, place-by-place cross-adjugate window is consequently

    c_cross-c_P
      =(7/12)log 7-(9/4)log 3+3log 2
      =0.742678... >0.                                  (2.5)

This is twice the one-balanced-line Katz contribution of Note 984, while
the Pade balanced quotient is counted only once.

## 3. Intrinsic formulation

In Smith coordinates the factor `u_K` in (1.3) is a local generator of

    Q_mid(K)^tensor 2
      =[det(K) I_k(K)^(-2)]^tensor 2.                  (3.1)

Thus the basis-free target line for the cross-adjugate is

    Q_mid(K)^tensor 2 tensor C_mid(D),                 (3.2)

where `C_mid(D)=I_k(D)^2 det(D)^(-1)` is the dual Pade
compound packet of Note 988.  Formula (1.3) proves the identification after
Smith trivialization; determinantal-ideal transition functions glue it on
overlaps.

## 4. Why the window is not itself arithmetic

The ordinary complex entries of `adj(K)` can carry the product-formula
height which balances their finite divisibility.  They cannot simply be
deleted from (1.1).  A useful norm must be the intrinsic quotient norm on
(3.2), in which the two `Q_mid(K)` factors retain their finite degree while
the normalized complex representative is the Pade cross block `D` up to
`o(r^2)` distortion.

One might ask for the following statement:

> **MIDDLE CROSS-FITTING METRIC THEOREM.**  The all-rank algebraic bordered
> Katz--Pade complex supplies a global section of (3.2); its selected
> 7-adic norm is (1.5), its complex quotient norm is bounded by (2.4), and
> all chart, primitive-component, and specialization transitions are
> `o(r^2)`.

However, Note 990 shows that this statement is impossible in the displayed
form.  The factor contributing `4S` is the same algebraic scalar `u_K` at
all places.  Keeping its finite valuation while deleting its archimedean
size violates the product formula; dividing it out in the quotient metric
also removes the finite gain.  Thus (2.5) is not an adelic margin.

Note 970 still proves tensorial descent and the `O(r log r)` transition
budget, and Note 987 remains in force.  A viable replacement must obtain
smallness from a counterexample-dependent horizontal algebraic coefficient
after the principal Katz factor has cancelled, or use the Katz filtration
vectorially through a weighted subspace/exceptional-intersection theorem.

The checker `tools/check_middle_cross_adjugate_surplus.py` verifies (1.3),
the `4S` valuation, scalar invariance, and the strict constant (2.5) in
exact diagonal models.

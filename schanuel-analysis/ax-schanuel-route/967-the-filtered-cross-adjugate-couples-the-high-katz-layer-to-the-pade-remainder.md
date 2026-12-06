# The filtered cross-adjugate couples the high Katz layer to the Pade remainder

Status: THEOREM for the block-adjugate identity, DVR acceptance criterion,
and complex norm bound; TARGET for the all-rank primitive endpoint pairing.

Let `K` and `R` be `r` by `r` matrices and form the filtered block

    T_R=[ K 0 ; R K ].                                  (1.1)

Here `K` is the primitive-component Katz Gram block and `R` is intended to
be the square full-staircase Pade extension/remainder block.  The lower flag
is retained; ordinary Fitting ideals are not used.

## 1. Exact block adjugate

Over the fraction field, block inversion gives

    T_R^(-1)
      =[ K^(-1) 0 ; -K^(-1) R K^(-1) K^(-1) ].        (1.2)

Since `det T_R=(det K)^2`, multiplying (1.2) by the determinant yields the
polynomial identity

    adj(T_R)=
      [ (det K)adj(K)              0
        -adj(K) R adj(K)   (det K)adj(K) ].            (1.3)

The filtered cross-adjugate is therefore

    C_R=-adj(K) R adj(K).                              (1.4)

Unlike the full determinant, (1.4) depends on the extension block `R`.

## 2. Exact DVR criterion

Work over a DVR and put `K` in Smith coordinates

    K=diag(pi^a_1,...,pi^a_r),
    a_1<=...<=a_r.

Let

    A=sum_i a_i,
    J=Fitt_(r-1)(K)=(pi^(A-a_r)).                     (2.1)

Every entry of `C_R` is divisible by `J^2`.  After division by `J^2`, the
entry in the two highest Smith directions reduces to the corresponding
residual coefficient of `R`.  Consequently

    I_cross(C_R)=J^2                                  (2.2)

if and only if

    ell_high R r_high !=0 mod pi,                     (2.3)

where `ell_high,r_high` are residual left and right highest-Smith vectors.
In particular, `R=I mod pi` satisfies (2.3).

Under (2.3), the filtered quotient

    (det K)^2 J^(-2)                                  (2.4)

has valuation `2a_r`.  Thus the cross-adjugate retains two copies of the
highest Katz layer without choosing a scalar Smith generator.

## 3. Complex quotient norm

Give matrices their operator norm.  Since

    ||adj(K) R adj(K)||
       <=||adj(K)||^2 ||R||,                           (3.1)

the cross-adjugate after division by its two coordinate-ideal metrics has
norm at most

    ||C_R||_cross <= ||R||.                            (3.2)

Hence a simultaneous Pade-small remainder block remains small after the two
Katz adjugate factors are normalized away.  This is the filtered statement
that fails for the full determinant in Note 966.

## 4. Exact remaining endpoint test

The full-staircase construction supplies `r` simultaneous complex-small
rows, and the complete cofactor Hasse simplex of Note 779 supplies an
integral unimodular carrier.  What is not yet proved in all ranks is (2.3)
for the actual transported square remainder block.  The required finite
test is only

    ell_high R_N r_high is a 7-adic unit.              (4.1)

It is weaker than `R_N=I mod 7` and does not require the whole first graded
Katz Gram to be invertible.  If (4.1) holds, (1.4) defines the local filtered
cross-Fitting morphism sought in Note 966.  Global descent and the
specialization-sensitive horizontal consequence remain separate targets.

The checker `tools/check_filtered_cross_adjugate.py` verifies (1.3), the
valuation criterion, and the norm inequality in exact finite models.

# The full-staircase remainder is invertible on the denominator-flag quotient

Status: THEOREM in every rank.

Let `A,B` be the `r` by `2r` numerator and denominator row blocks of Note
951, and let `S` be the unimodular flag completion of Note 957, normalized
so that

    B S^(-1)=[I_r,0].                                    (1.1)

Write

    A S^(-1)=[A_0,P_r].                                  (1.2)

Then `P_r` is exactly the restriction of the Padé remainder to the quotient
kernel of the denominator flag, and it is invertible.

## 1. Exact block determinant

For any scalar `z`, put `R_z=A-zB`. Equations (1.1)--(1.2) give

    R_z S^(-1)=[A_0-zI_r,P_r].                           (1.3)

In particular the second block, which is the restriction to `ker(B)`, is
independent of `z`. Moreover

    [A;B]S^(-1)=[A_0 P_r; I_r 0].                        (1.4)

Swapping the two block columns in (1.4) yields a block triangular matrix,
so

    det[A;B]=(-1)^r det(S) det(P_r).                      (1.5)

Since `det(S)=1` and Note 958 proves `det[A;B]!=0`,

    det(P_r)=(-1)^r det[A;B] !=0.                         (1.6)

Thus the all-rank determinant of Note 958 is not merely related to the
needed quotient map: after the explicit Note 957 completion it is exactly
its determinant, up to the displayed sign.

## 2. Compatibility with the Katz quotient block

In the same `S`-coordinates, every flag-preserving relative column map has
the form

    [C 0; D E].                                          (2.1)

Its action on `ker(B)` is exactly `E`. Taking `E=K_r` therefore places the
Katz map and the complex remainder restriction `P_r` on the same rank-`r`
quotient coordinate space. The off-diagonal `D` records nonsplitting, while
the quotient evaluation itself is the invertible map (1.2).

This closes the evaluation-map identification left open in Note 973. It
does not by itself prove the adelic twisted-height inequality: the local
row factors of `K_r` must still be used through their normalized slope
polygon, as corrected in Note 976.

The checker `tools/check_full_staircase_quotient_evaluation.py` verifies
(1.3)--(1.6) in exact symbolic block models and against the explicit Note
951 matrices through rank five.

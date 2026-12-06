# Same-line elimination commutes with the cofactor wedge

## Status

THEOREM for the residual-compatible elimination criterion; TARGET for proving
that the actual Farey/Hermite elimination satisfies it.

## 1. Residual-compatible data

Let P and nu be two channel vectors over an integral etale chart and let

    s = nu + P mu

be the marked-period identity. Let A be an integral matrix independent of the
analytic residual mu. We call A residual-compatible if it acts on the two
channel vectors by the same left action:

    P -> A P,   nu -> A nu,   s -> A s.                 (1.1)

This is the exact condition that an elimination step stays on one
determinant line rather than becoming a direct sum of unrelated channel
determinants.

## 2. Exterior cancellation survives elimination

The two-channel determinant satisfies

    det[P,s] = det[P,nu],                                 (2.1)

because the second column changes by mu times the first. After the common
elimination A one has

    det[A P,A s]
      = det(A) det[P,s]
      = det(A) det[P,nu]
      = det[A P,A nu].                                   (2.2)

Thus every residual-compatible elimination commutes with the cofactor wedge.
If A is unimodular, it preserves primitive content exactly; if A has a
controlled Smith determinant, that determinant is the only finite-place factor
introduced.

Differentiating (2.2) shows the same statement for every Hasse/Hermite jet:
the eliminated algebraic wedge and the eliminated small-period wedge have
identical jets, with no derivative of mu left over.

## 3. Application to the Farey/Hermite complex

The cofactor Hasse map of Note 915 is already residual-compatible. Therefore
the missing global chain map can be stated sharply:

Every Farey edge and every certificate-elimination step must descend to one
common integral matrix A on the two recovered Hasse channels before taking the
boundary Plucker coordinate.

Under this condition, the separated resultant block contributes its
determinant to the same cofactor wedge, and the Airy Smith factor is read on
the chosen Plucker coordinate. No independent direct-sum determinant remains.

If the two Farey channels are eliminated by unrelated maps A_1 and A_2, the
identity (2.2) is unavailable. The resulting determinant is then an external
comparison product, and saturation can cancel it exactly as in Notes 764 and
776. This is the precise algebraic form of the old same-line obstruction.

## 4. A finite verification target

For a fixed Farey packet, form the two recovered channel coefficient
matrices U and V after the Hasse splitter. The required check is:

1. construct one integral elimination matrix A with AU and AV equal to the
   selected Hermite channel rows;
2. verify det(A) is a unit after the fixed cofactor pole twist;
3. verify that the resulting boundary Plucker coordinate is the selected
   Hermite minor, with the grouped column order; and
4. record the finite determinant of the Airy return separately as the Smith
   factor, not as a scalar principalization.

This is now a finite matrix identity for every packet size, not an
unspecified categorical compatibility assertion. The exact symbolic
criterion is checked in tools/check_same_line_elimination_criterion.py.

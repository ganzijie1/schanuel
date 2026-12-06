# Filtered determinant lifting despite exponential tails

## Lemma

Let A(t) be an N by N matrix over K[[t]], and suppose its entries have a
finite filtration by t-order. Let A_0 be the first nonzero associated-graded
matrix after choosing compatible row and column orders. If

    det(A_0) != 0,

then det(A(t)) is nonzero in K[[t]]. Its lowest t-order term is the determinant
of A_0 times the product of the chosen leading powers of t.

### Proof

Factor the leading t-power from each row and column. The resulting matrix has
constant term A_0. The determinant is a power series whose constant term is
det(A_0), hence it is nonzero. Restoring the row and column powers gives the
claimed lowest order. \(\square\)

## Application to the boundary blocks

The exponential tails in Note 657 raise the rank of the full t-only matrix,
but they occur at strictly higher filtration than the leading binomial/Hahn
symbol. On a square Casimir/Ferrers block whose associated-graded matrix is
the nonzero determinant of Notes 630 and 648, the lemma gives a genuine
characteristic-zero nonzero determinant for the full block.

Thus the correct use of the symbol is not to assert equality of the complete
relation spaces. It is to choose a square filtered block, prove its strict
leading symbol, and lift its nonvanishing determinant. Extra exponential tail
columns may create additional rank, but cannot cancel the lowest nonzero
determinant term.

## Required hypotheses

The argument requires:

1. a square block with compatible finite row/column filtrations;
2. strictness, so the selected leading block is not lost to a hidden higher
   filtration relation;
3. the Casimir/Ferrers determinant computed after the cone/Koszul quotient;
4. a nonzero diagonal for the finite Hahn/Gorenstein transformations.

Notes 642, 648, and 649 address items 1, 3, and 4 at the model level. Item 2
remains the actual centered-Stirling filtered-chain comparison target.

## Status

`THEOREM`: nonzero associated-graded determinant lifts through higher
exponential tails.

`REDUCTION`: t-only tail rank gain does not threaten a selected nonzero
Casimir/Ferrers minor.

`TARGET`: prove strictness for the actual cone/Koszul quotient and identify
the pointed minor required by the Ax--Schanuel closure.

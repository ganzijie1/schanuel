# The endpoint transpose is not a row permutation

## Row-shape obstruction

For the centered-Stirling matrix at degree L, the natural row labels are
(q,n), where q is jet order and n is the centered exponent. The exact row
generator gives

    -(q+L) <= n <= q+L

so the q-slice has exactly 2(q+L)+1 rows.

The source complement

    (i,j,u,v) -> (L-i,L-j,2L-u,2L-v)

cannot therefore induce the endpoint transpose by a permutation
(q,n) -> (q',n'): complementary jet slices have different cardinalities.
For L=2 the slice sizes are 5,7,9,...,33; for L=1 they are 3,5,7,9,11,13.

## Correct form of the transpose

The endpoint map must first pass from raw exponent rows to a finite Hahn row
basis. In that basis the transpose has the form

    T_Hahn^(-1) J_row^(-1) A_(L-2)^t J_col T_Hahn,

where T_Hahn is block-triangular in jet order and performs the finite normal
ordering of Notes 636--638. The row-shape obstruction explains why both the
direct P^(L+2) candidate and the scalar P^L substitution fail in Note 647:
they omit T_Hahn.

Because T_Hahn is triangular with nonzero diagonal, it changes neither
nonvanishing nor determinant sign except by the product of its diagonal
entries. This is the finite transform needed to realize the endpoint
Casimir determinant of Note 648.

## Status

THEOREM: a pure row permutation cannot implement the endpoint transpose.

TARGET: construct the finite Hahn row transform and prove its triangular
diagonal and compatibility with the centered-Stirling differential.

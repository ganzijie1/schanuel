# The flattening quotient must have positive Ferrers area

Note 2349 shows that bare confluence cannot repair the resonance Cauchy
deficit.  A chain quotient can repair it only if its rank is large enough.

For the `M by M` power grid, a cell `(i,j)` has leading height
\[
 h_{ij}=i\log2+j\log3.                               \tag{1}
\]
The unresolved Cauchy loss is
\[
 D_M={\log6\over6}M^3+O(M^2).                       \tag{2}
\]

## 1. A border of linear rank is asymptotically invisible

Every cell has height at most `M log 6`.  A quotient that removes only
`q_M` independent cell denominators can improve the ledger by at most
\[
 q_M M\log6.                                        \tag{3}
\]
If `q_M=O(M)`, this is only `O(M^2)` and cannot change the cubic coefficient
in (2).  This includes:

- two global flattening columns;
- a fixed number of columns at each of `M` levels;
- an ordinary graph boundary with only `O(M)` independent axis vertices.

The checker maximizes the possible gain by deleting the `2M` heaviest cells;
the ratio of that gain to (2) still tends to zero.

## 2. Required scale

To alter the sign of the leading energy one needs
\[
 q_M=\Omega(M^2).                                   \tag{4}
\]
More precisely, since the full weighted cell mass is asymptotic to
`(log 6)M^3/2`, the missing amount in (2) is one third of that mass.  A
candidate quotient must therefore contract a positive-area, positively
weighted Ferrers region, not merely its boundary.

This corrects the interpretation of the two-column construction.  The two
columns from Notes 2341--2342 are **local edge types**; they must be replicated
over a two-dimensional family of Hermite levels.  The resulting differential
must have rank proportional to the number of cells.

## 3. Revised finite target

The next complex should have:

1. a cell module indexed by a Ferrers region `F_M subset [1,M]^2`;
2. two local edge generators at every cell, carrying the coefficients
   `-2 eta_2` and `-2 eta_3`;
3. a square differential whose mixed boundary maps to the local Tate anchor;
4. a contractible subcomplex occupying at least one third of the weighted
   cell mass;
5. a surviving quotient that still contains one global cusp/deck class.

Only after constructing such a positive-area contraction is it meaningful
to recompute Smith content.  Any model with only `O(M)` extra columns is now
rigorously too small, regardless of its low-order minors.

Checker: `tools/check-note2350-positive-area-quotient-required.py`.

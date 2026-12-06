# The critical contact order is sharp

## Exact rank jump

For the full centered-Stirling matrix, let

    T=(L+1)(2L+1).

Exact rank computations over the prime field of order 1000003 give:

```text
L   cutoff T-1   columns   rank at T-1   rank at T
1       5           36         27          36
2      14          225        208         225
3      27          784        761         784
```

Thus the first T coefficient rows are needed for full column rank in these
cases. The finite contact bound is not a loose Wronskian estimate: the
preceding cutoff still has a nonzero relation space.

## Interpretation

The last jump is carried by the terminal coupled layer of the finite source
complex. It includes the reflected endpoint classes and their attached
Koszul/jet descendants; it is not merely a two-dimensional endpoint jump.

This is consistent with the defect filtration of Notes 661--665 and provides
an exact test for any proposed general determinant formula: it must predict a
rank jump of the full remaining nullity at the final cutoff.

## Status

`EVIDENCE`: exact sharp-threshold rank jumps for L=1,2,3.

`TARGET`: prove the universal final-layer contact determinant and its
Gorenstein endpoint factor.

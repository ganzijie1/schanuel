# The all-bottom minor misses only a paired terminal staircase

Apply the consecutive low-degree normalization of Note 1239 independently
in every `lambda` slice.  Give its `r`-th normalized column the bottom row
label determined by its least degree, and reserve the explicit interior
rows of Note 1236.

This all-bottom choice is nearly a square minor, but not quite.  Its exact
capacity defect has a second closed form.

Put

\[
                         a=\left\lfloor{s-1\over2}\right\rfloor.
\]

There are `2a` deficient consecutive labels.  Their shortages are

\[
                         1,1,2,2,\ldots,a,a.         \tag{1}
\]

Consequently the total residual defect is

\[
 \boxed{
                         \Delta_{\mathrm{splice}}=a(a+1).}          \tag{2}
\]

For example:

\[
\begin{array}{c|c|c}
s&a&\text{shortages}\\ \hline
3,4&1&1,1\\
5,6&2&1,1,2,2\\
7,8&3&1,1,2,2,3,3.
\end{array}
\]

This is substantially smaller than the `2sL`-column prefix: it has order
`s^2/4` and is a pair of identical triangular staircases.  The direct
top-degree normalization of Note 1238 and the all-bottom normalization of
this note fail on complementary sides.  The remaining theorem must splice
them across exactly the cells (1).

The appropriate proof object is a planar two-face network.  Polynomial
edges are multiplication by `z`, `1+z`, and `2+z`; radial edges carry the
reciprocal-factorial Hankel weights.  A noncrossing path family which moves
the cells (1) from their bottom pivots to their available top pivots would
give one nonzero minor by Lindstrom--Gessel--Viennot, with no cancellation.

The capacity audit is

```text
python tools/check-missing-bottom-hankel-capacities.py 2 3 4 5 6 7 8 9 10
python tools/check-missing-bottom-hankel-capacities.py 11 12 20 30
```

The next step is to write the explicit noncrossing splice matching and its
two staircase Hall inequalities.  Until that is done, the missing-chart
all-order prefix theorem remains open.

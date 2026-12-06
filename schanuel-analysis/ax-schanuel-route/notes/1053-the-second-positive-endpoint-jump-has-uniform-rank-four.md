# The second positive endpoint jump has uniform rank four

Note 1052 reduced the depth-five positive endpoint fan to a saturated
eighteen-generator local module with Smith memory eleven.  This note performs
the complete boundary calculation.  The word *complete* is important: on the
intermediate page we retain all sixteen old rows (d=2,\ldots,17), not merely
the two outermost endpoint rows.

Write (B=2L+1).  In the universal eleven-jet state, impose

1. every normalized row ((q,d)) with (0\le q<B) and (0\le d<18);
2. every old boundary row ((B,d)) with (2\le d<18).

The first group has rank (128); after the second group the rank is (144),
leaving a (54)-dimensional boundary state.  Restore the removed unit

\[
 (1+tw)^L
\]

exactly, substitute (t=\log(1+T)), and restrict to this state.  The complete
old intermediate boundary

\[
 (B+1,d),\qquad d=2,\ldots,17,
\]

has rank (16).  The four new positive endpoint rows

\[
 (B+2,d),\qquad d=2,3,4,5,
\]

raise the rank from (160) to (164).

This is certified uniformly in (L) by one (20\times20) minor.  In the
rational nullspace basis produced by the exact row reduction, use quotient
columns

\[
 0,1,\ldots,17,22,24.
\]

The determinant is the constant

\[
 \frac{1687485654277588083732497}
 {327005215081298928609734701620581959525308825600000000},
\]

independent of (L).  Hence there are no exceptional integer degrees.  This
single minor simultaneously proves independence of all sixteen old rows and
the rank-four increment of the current rows.  A smaller minor involving only
the two outer old rows is not sufficient for this conclusion.

The universal shift applies once (B\ge11), namely (L\ge5).  Direct exact
integer calculations close the remaining degrees:

\[
 L=2:\ 69\to73,\qquad
 L=3:\ 127\to131,\qquad
 L=4:\ 201\to205.
\]

The companion local-module checker also audits the higher (w)-rows.  The
first thirty-two rows give the same length-70 lattice modulo (t^{12}) as the
first eighteen.  Equivalently, no omitted high-deficit row shrinks the
eleven-jet state.  In the saturated chart the explicit recurrences for
(d=18,\ldots,24) are integral, vanish on the omitted low deficits, and have
minimum (t)-valuations (1,1,2,2,3,3,4); beyond this range the elementary
valuation bound on the exponential factor dominates the maximal Smith pole
eleven.

Run:

```text
python tools/check-second-endpoint-boundary-rank.py
```

The checker constructs the actual, unit-corrected rows, computes the exact
boundary kernel, verifies the constant minor, and performs the three small
degree checks.

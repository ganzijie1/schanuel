# The `(s,n)=(4,3)` three-branch is an exact second difference

The vanishing of the `branch_3x3` term in Note 1139 is not merely a
two-prime accident.  It is an identity over `Q`, visible directly in the
original endpoint coefficient formula after the level-1 and level-2 source
normalizations are subtracted.

## Exact matrix

Use the first three closed Ferrers quotient coordinates

\[
 (33,5),\qquad (32,4),\qquad (31,3),
\]

and interleave the three source columns as

\[
 (1,2,0,0),\qquad(1,1,0,1),\qquad(1,1,0,0).
\]

Put

\[
 X=\frac{99659662818147728886526015625}{247669456896},\qquad
 Y=\frac{11720699877885915578421348265625}{10319560704}.
\]

Exact rational evaluation of the original coefficient sum gives

\[
 A_3=
 \begin{pmatrix}
 4X&-X&Y\\
 -3X&X&-Y\\
 2X&-X&Y
 \end{pmatrix}.
\]

Thus there are two explicit descriptions of the singularity.  The rows obey

\[
 R_{(33,5)}+2R_{(32,4)}+R_{(31,3)}=0.
\]

The last two columns obey

\[
 2220055141093440532105\,C_{(1,1,0,0)}
 +6266270453335456431763032\,C_{(1,1,0,1)}=0.
\]

Either relation proves `det(A3)=0` over `Q`.  This is stronger than checking
the determinant modulo several primes: the checker constructs every entry
from the factorial--Stirling coefficient formula using exact fractions.

## Confluent finite-difference interpretation

Apply the alternating row gauge

\[
 \widetilde R_j=(-1)^jR_j\qquad(j=0,1,2).
\]

Then the displayed row relation becomes

\[
 \widetilde R_0-2\widetilde R_1+\widetilde R_2=0.
\]

So this packet is one affine confluent jet sampled at three consecutive
diagonal boundary positions.  The killed branch is exactly its second finite
difference.  The natural candidate for a general diagonal packet is:

> if the alternatingly gauged rows are values of a confluent jet of degree at
> most `r`, then
> \[
> \sum_{j=0}^{r+1}(-1)^j\binom{r+1}{j}\widetilde R_j=0,
> \]
> equivalently
> \[
> \sum_{j=0}^{r+1}\binom{r+1}{j}R_j=0.
> \]

Only the degree-one, three-row instance is proved here.  Extending the jet
degree bound uniformly is the next theorem, not something established by the
current finite calculation.

## Coordinate-domain repair

The closed Ferrers label formula first leaves the actual boundary at
`(s,n)=(5,5)`, where it asks for `(40,4,"old")`.  The corrected-WI checker now
reports that label explicitly.  With pivot fallback enabled it records
`actual_quotient_pivots_missing_closed_labels`; without fallback it raises a
clear coordinate-domain error rather than an uninformative list-index crash.

## Reproduction

```text
python tools/check-s4n3-exact-branch-relation.py
python tools/check-wi-interleaved-matchings.py --max-s 5
```

The first command is the exact `Q` certificate.  The second retains the
finite-field DM/matching audit and now survives the missing closed label by
using the actual quotient pivots.

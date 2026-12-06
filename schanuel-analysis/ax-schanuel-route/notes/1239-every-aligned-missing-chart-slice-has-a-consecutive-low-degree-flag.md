# Every aligned missing-chart slice has a consecutive low-degree flag

Fix a slope `lambda` in the source prefix `0<=u<=U`.  After the aligned
column change of Note 1237 and removal of the common factor

\[
                         C=z^{D-3}(1+z)^2,
\]

the columns in this slice are drawn from

\[
 Y^p,\qquad zY^p,\qquad (1+z)Y^p,
 \qquad Y=(1+z)(2+z).                                \tag{1}
\]

The last type occurs only at the right endpoint.  Every such finite slice
has an invertible coefficient matrix on consecutive rows beginning at its
least degree.

## 1. Slice classification

As `p` increases, the source intervals are nested by one step.  Therefore a
fixed `lambda` slice is one of the following.

1. A left prefix consisting of `h` complete pairs
   `(Y^p,zY^p)` beginning at `p=0`, followed by one extra odd column.
2. A complete interval of pairs `(Y^p,zY^p)`.
3. A right suffix beginning with one endpoint column `(1+z)Y^r`, followed
   by the complete pairs of depths `r+1,r+2,...`.

No other pattern is possible, because the even and odd slope intervals
differ by exactly one endpoint.

## 2. Exact low coefficient determinants

For a left prefix with `h>=1` complete pairs, the consecutive low-degree
determinant is

\[
                         3h.                         \tag{2}
\]

The initial one-column slice has determinant one.  Formula (2) is the odd
arm-prefix determinant: the complete pairs are triangular in degrees
`0,...,2h-1`, and the extra `zY^h` column has next coefficient `3h`.

A complete interval is reduced by factoring its lowest power of `Y`; the
remaining quadratic-monomial flag

\[
                         1,z,Y,zY,\ldots             \tag{3}
\]

has determinant one.  The factored `Y^r` has nonzero constant `2^r`, so it
only multiplies the determinant by a positive power of two.

For a right suffix, factor

\[
                         F=(1+z)Y^r.                 \tag{4}
\]

The endpoint column becomes `1`, and each following pair contributes the
next two monic degrees after division by `F`, because

\[
 {Y^{r+1}\over(1+z)Y^r}=2+z,
 \qquad {zY^{r+1}\over(1+z)Y^r}=z(2+z).             \tag{5}
\]

Thus the residual coefficient determinant is one.  If the slice has `N`
columns, the original determinant is

\[
                         2^{rN}.                     \tag{6}
\]

Equations (2)--(6) prove that every aligned slice has a consecutive
low-degree flag over `Q`, with a known positive content.

## 3. Global consequence and remaining splice

After an invertible column change inside each `lambda` slice, its columns
have distinct successive least degrees.  Columns of a common resulting
row label but different `lambda` form a reciprocal-factorial Hankel block,
so Note 1106 again controls its determinant and sign.

Using only these least-degree blocks almost supplies the entire prefix
minor.  The only shortage is a terminal two-row staircase described in the
next note.  Thus the large missing-chart determinant has been reduced to a
small mixed top/bottom splice; there is no longer any unclassified
same-slope polynomial dependence.

## 4. Verification

```text
python tools/check-missing-lambda-slice-monomial-flag.py 2 3 4 5 6 7 8 9 10
```

The checker evaluates the exact integer determinants.  The observed values
are precisely `1`, the left values `3h`, and the powers of two from (6).

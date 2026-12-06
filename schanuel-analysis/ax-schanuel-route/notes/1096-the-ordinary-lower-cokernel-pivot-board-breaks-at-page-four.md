# The ordinary lower-cokernel pivot board breaks at page four

Status: this note computes the actual left cokernel of the common lower
Toeplitz rectangle after the canonical source transport.  The ordinary
row-first RREF pivots form an interval Ferrers board through pages one to
three, but acquire an internal hole on page four.  Thus that RREF order
cannot supply the all-page initial module required by `WI(s,n)`.

## 1. The computed object

Let `P_s` be the square lower block with rows `(q,d)`,

\[
 0\le q<B=s^2+3s+1,
 \qquad 0\le d<R=2(s+1)^2.
\]

At Stirling level zero compute the left cokernel

\[
 \ker P_s^T.
\]

Order its ambient row coordinates lexicographically by `(q,d)` and take
ordinary RREF.  The nullity agrees with the proved Smith defect

\[
 F_s={s(s+1)(3s^2+8s+7)\over3}.
\]

This computation is only a diagnostic of this declared term order.  RREF
pivots are not intrinsic Smith data.

## 2. The first internal hole

For `s<=3`, at every occupied radial level `q`, the pivot deficits are a
single final interval

\[
 d_{\min}(q),d_{\min}(q)+1,\ldots,R-1.
\]

This makes the board look like the Ferrers initial module sought in Notes
1089--1093.  The pattern is false from page four onward.  At `s=4`,
`R=50`, and radial level `q=12` has 26 pivots with minimum 23 and maximum
49, but the coordinate

\[
 \boxed{(q,d)=(12,24)}
\]

is not a pivot.  All other coordinates in the interval `23,...,49` are.
Thus one pivot has exchanged across the apparent Ferrers boundary.

The same page is the first one where the actual residual shell in Note
1084 exchanges a naive triangular/half-staircase pivot at distance four.
The agreement is structural evidence that the exchange is caused by the
old-image elimination, rather than by a numerical accident in the final
shell.

## 3. Consequence for `WI`

The result rules out the following proposed shortcut:

1. take ordinary row-first RREF of the lower block;
2. read its pivots as a monomial Ferrers ideal;
3. prove the wall monomials avoid that ideal by support alone.

Step 2 already fails at `s=4`.  A successful initial-module proof must use
a weight/order compatible with the wall variables `deg Q=1`, `deg P=2`
and must prove flatness of that degeneration.  Alternatively one must
evaluate the relative Schur complement of Note 1093 directly.  The Smith
length remains correct, but it does not restore the missing pivot position.

## 4. Verification

Run

```text
python tools/check-lower-cokernel-pivot-board.py 1 2 3 4
```

The checker constructs the actual coefficient matrices over `F_1000003`,
computes `ker(P_s^T)`, verifies the all-page defect formula on the requested
finite pages, and asserts that page four has exactly the internal hole
`(12,24)`.

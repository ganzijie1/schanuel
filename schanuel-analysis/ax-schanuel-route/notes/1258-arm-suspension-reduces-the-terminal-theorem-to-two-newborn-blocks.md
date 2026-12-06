# Arm suspension reduces the terminal theorem to two newborn blocks

The exact terminal Schur blocks of Note 1257 satisfy a factor-four
recurrence.  This is forced by a one-line generating-function identity,
not merely suggested by the first pages.

## 1. Rational arm symbol

For a rational (`v=0`) chart type `(a,r,0)`, the active coefficient is
supported on `d=a+k` and equals

\[
 c_{a,r}(k)=[z^k]\,
 F_{a,r}(z),\qquad
 F_{a,r}(z)=\frac{z^r(2+z)^r}{(1+z)^a}.             \tag{1}
\]

Raising both arm indices gives

\[
 F_{a+1,r+1}(z)
 =H(z)F_{a,r}(z),\qquad
 H(z)=\frac{z(2+z)}{1+z}.                           \tag{2}
\]

Since

\[
 H(z)=2z-z^2+z^3-z^4+\cdots,                       \tag{3}
\]

the exact coefficient recurrence is

\[
 c_{a+1,r+1}(k+1)
 =2c_{a,r}(k)+
 \sum_{m=2}^{k+1}(-1)^{m-1}c_{a,r}(k+1-m).         \tag{4}
\]

## 2. Compatibility with the terminal labels

From page `s` to page `s+1`, a block at a fixed distance from the upper
replacement has

\[
 u' =u+2s+3,\qquad Q'=Q+2s+4,
\]

so `k'=Q'-u'=k+1`.  Its arm indices become `(a+1,r+1)`, while its matched
deficit becomes `d'=d+2`.  Thus (2) is exactly the page-suspension map on
every persistent arm block.

Filter the terminal tail by distance from the upper replacement.  The
first term `2z` in (3) preserves the associated-graded block, while every
higher term lands strictly earlier in that filtration.  Consequently the
associated-graded two-column map is multiplied by `2`, and its `2 x 2`
determinant is multiplied by

\[
                              2^2=4.                \tag{5}
\]

The exact Schur computations through `q=5` verify (5) for every block
shared by two consecutive pages.

To turn this associated-graded argument into the terminal theorem, one
still has to state the low-row Schur elimination in the same distance
filtration and prove that it is unitriangular.  This is precisely the
support half of Note 1257; equation (4) supplies its scalar transition.

## 3. Only two new blocks remain

Page growth retains every old distance and introduces exactly two new
leftmost distances.  Therefore, once filtered Schur compatibility is
proved, induction reduces all terminal block nonvanishing to two newborn
`2 x 2` blocks on each page.

The existing reciprocal-factorial theorem of Note 1106 is the appropriate
certificate for those two blocks: after clearing positive factorial
weights and reversing one column order, a newborn block should be a strict
`2 x 2` Pascal minor.  Its determinant then has the fixed negative sign.
This agrees with every exact newborn determinant through `q=5`.

The remaining local proof has now been narrowed to:

1. prove filtered unitriangularity of the low-row Schur elimination under
   (4);
2. identify the two newborn blocks with the two boundary `2 x 2` minors of
   the reciprocal-factorial/Pascal network.

No determinant of growing size remains in the base terminal packet.

## 4. Verification

```text
python tools/check-v0-arm-suspension-identity.py
python tools/check-base-terminal-schur-exact.py 1 2 3 4 5
```

The first command checks (4) directly from the Hermite coefficient formula
over `Q`.  The second performs the complete exact Schur calculation and
checks the factor-four recurrence between consecutive pages.


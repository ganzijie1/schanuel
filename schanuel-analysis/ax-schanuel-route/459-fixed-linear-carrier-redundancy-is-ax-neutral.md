# Fixed linear carrier redundancy is Ax-neutral

## Status

`THEOREM` for the separation between the rectangular moment carrier and
the ordered-word interpolation space.  `BARRIER` for a skew enlargement
which raises theta degree without adding the corresponding Hilbert
directions.

## 1. Three ledgers must not be identified

Let the checkerboard moment map have `n` rows and

\[
 M=(1+c)n+O(1)
\]

columns, where `c >= 0` is fixed.  Its image and maximal Fitting line
still have rank `n`.  Separately, let `D` be the truncation degree of the
three-variable ordered-word simplex.  Extra source columns of the moment
map are not automatically extra monomials in that simplex.

This distinction corrects the capacity warning in Notes 455 and 456:
fixed linear carrier redundancy, including `M=2n`, is not by itself an
Ax-dimension cost.

## 2. The rectangular moment ledger

Note 454 gives, uniformly in `M`,

\[
 \log\|\wedge^n A_{n,M}\|_2
 \le -\left(3+\frac\kappa2\right)n^2\log n+O_c(n^2),
 \qquad K=\kappa n+O(1).
\]

Undoing a fixed node dilation costs at most

\[
 n(M-n)\log R+O(n^2)=O_c(n^2),
\]

so it does not alter the `n^2 log n` coefficient.

For a Kummer period `t`, take any `n` selected columns and let `l_a` be
their residue counts modulo `t`.  Convexity gives

\[
 \sum_a {l_a\choose2}\ge E_t(n),
 \qquad
 E_t(n)=t{q\choose2}+sq,
 \quad n=qt+s,
\]

because the balanced residue distribution minimizes the pair count.
The fixed `n` rows contribute a second `E_t(n)`.  Thus every maximal
minor, not merely one preferred minor, retains the double-Kummer lower
bound `2E_t(n)`.  After aggregation its formal leading coefficient is

\[
 4n^2\log n+O_c(n^2).
\]

The required finite-difference order depends on the number of selected
rows and columns, not on the span of the reservoir.  It remains at most
`2n-2`; hence `K >= 2n-1`, or `kappa >= 2`, suffices independently of
`c`.

Consequently the leading moment margin is

\[
 \left[4-\left(3+\frac\kappa2\right)\right]n^2\log n
 =\left(1-\frac\kappa2\right)n^2\log n.
\]

It would be strict for `kappa<2`, but the transfer depth forces
`kappa>=2`.  The realizable endpoint `kappa=2` is an exact leading
equality.  Rectangular redundancy can preserve the coefficient four by
allowing local Fitting generators; it does not increase that coefficient.

## 3. The ordered-word ledger is unchanged

For the complete three-variable simplex,

\[
 N_D={D+3\choose3}=\frac{D^3}{6}+D^2+O(D),
\]

and

\[
 E_D=\sum_s s(D-2s+1)^2
     =\frac{D^4}{48}+O(D^3).
\]

The exact critical deficit from Note 401 is

\[
 \Delta_D=\frac{DN_D}{4}-2E_D
          =\frac{D^3}{12}+O(D^2).
\]

If the extra moment columns live only in the source reservoir and the
output remains the same rank-`n` Fitting quotient, neither `N_D` nor
`E_D` changes.  Therefore any genuine source-saturated positive term

\[
 \sigma D^3\log D,\qquad \sigma>0,
\]

still eventually crosses the `D^3/12+O(D^2)` wall.  In particular,
`c=1` is compatible with the Ax ledger.

## 4. The skew-enlargement barrier

Suppose instead that the added carrier columns raise the effective
theta/interpolation degree from `D` to

\[
 L=D+3cn,
\]

without adding new ordered-word Hilbert directions.  If
`n=lambda D+o(D)`, then

\[
 \frac{LN_D}{4}-2E_D
 =\frac{c\lambda}{8}D^4+\frac{D^3}{12}+O(D^3).
\]

This quartic loss cannot be repaired by `D^3 log D`.  The obstruction is
therefore not linear redundancy itself, but a skew enlargement which
charges degree while leaving rank and relation order fixed.

For comparison, a genuine isotropic enlargement of the full simplex to
`N_{D'}=(1+c)N_D` has

\[
 D'=(1+c)^{1/3}D+O(1),
\]

and scales `E` by `(1+c)^{4/3}`.  The quartic critical equality is then
preserved and only the cubic deficit remains.

`LIVE INTERFACE.`  A rectangular construction must prove that its
contractive moment metric and local Fitting generators belong to the
same source-saturated adelic map while its kernel reservoir does not
raise the ordered-word weighted degree.  Under that separation, fixed
linear width is free at every leading scale; without it, the construction
fails by a quartic term.


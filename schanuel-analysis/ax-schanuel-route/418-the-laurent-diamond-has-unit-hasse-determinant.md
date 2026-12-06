# The Laurent diamond has unit Hasse determinant

## 1. Newton rows

Retain the commuting integral Euler fields (L,\delta,\eta) and the diamond
columns of Note 417.  For a polynomial operator (T), use

\[
 \binom{T}{j}=\frac{T(T-1)\cdots(T-j+1)}{j!}.
\]

Fix one (H)-adic level (s), and put (d_0=m-2s).  For

\[
 0\le u\le d_0,
 \qquad 0\le v\le2(d_0-u),
\]

define the tangential divided-power row

\[
 \mathcal N_{u,v}
 =\binom{L}{u}\binom{\delta+d_0-u}{v}.                  \tag{1.1}
\]

On the quotient monomial (U_{i,r}), equation (2.4) of Note 417 gives

\[
 \mathcal N_{u,v}U_{i,r}
 =\binom{i}{u}\binom{r+d_0-u}{v}U_{i,r}.                \tag{1.2}
\]

## 2. Exact unit determinant

### THEOREM 2.1

The square integer matrix

\[
 \mathcal B_{d_0}
 =\left(
 \binom{i}{u}\binom{r+d_0-u}{v}
 \right)_{
 (u,v)\in\mathcal P_{d_0},
 (i,r)\in\mathcal D_{d_0}}
\]

has determinant (\pm1).

### Proof

Order column blocks by increasing (i), and row blocks by increasing (u).
If (i<u), then (\binom{i}{u}=0), so the matrix is block triangular.

On the diagonal block (i=u), put (n=d_0-u).  The column coordinate (r)
runs through

\[
 -n,-n+1,\ldots,n,
\]

and the row coordinate (v) runs from (0) to (2n).  Since
(\binom{u}{u}=1), this block is

\[
 \left(\binom{r+n}{v}\right)_{
 0\le v\le2n, -n\le r\le n}.
\]

After writing (x=r+n), it is the transpose of the lower-triangular Pascal
matrix ((\binom{x}{v})_{0\le x,v\le2n}), whose diagonal entries are all one.
Every diagonal block therefore has determinant one. \(\square\)

## 3. Adding the balanced carrier

Multiplication by (w_s(\lambda)) changes

\[
 \binom{L}{u}(\lambda^iw_s)
\]

from (w_s(\lambda(b))\binom{i}{u}\lambda(b)^i) only by terms of degree
less than (u) in (i).  When such a lower-(u) term is moved to its row
block, the shifted binomial polynomial

\[
 \binom{r+d_0-u}{v}
\]

is a combination of
(\binom{r+d_0-u'}{j}), (j\le v), for every (u'<u).  The complete row
change is therefore triangular, with diagonal
(w_s(\lambda(b))).

By Note 416 this diagonal is nonzero.  Hence the tangential determinant with
the carrier inserted is exactly

\[
 \pm w_s(-1/2)^{(d_0+1)^2}                              \tag{3.1}
\]

times the column-evaluation product already computed in (5.1) of Note 417.

## 4. Normal divided powers

For the integral relation

\[
 \mathscr H=dAC-a,
\]

Note 417 gives

\[
 \left.\eta^s\mathscr H^t\right|_b=0\quad(s<t),
 \qquad
 \left.\eta^s\mathscr H^s\right|_b=s!(2a)^s.           \tag{4.1}
\]

Thus the normalized normal row

\[
 \frac{\eta^s}{s!(2a)^s}                                \tag{4.2}
\]

has unit diagonal on the (s)-th relation block.  Its factorial and rational
denominator are precisely the usual Hasse-jet normalization and the cleared
relation factor; they are not a new theta-carrier height.

## 5. Consequence for the metric ledger

The ordinary-power Vandermonde in Note 417 has logarithmic size of order
(d_0^3\log d_0) in one block.  Theorem 2.1 proves that this entire quantity,
together with the corresponding tangential derivative factorials, cancels
**exactly** after the divided-power normalization used by interpolation
determinants.

### COROLLARY 5.1 (unit tangential lift)

The explicit integral carrier splitting introduces no tangential
Vandermonde or factorial covolume.  Its only nonunit diagonal data are:

1. the rational relation and target-coordinate factors already displayed in
   (4.1)--(5.1) of Note 417; and
2. the primitive carrier values and coefficient norms controlled in Notes
   410--412.

Consequently the feared additional (m^4\log m) interpolation cost is zero.
The positive carrier surplus

\[
 \frac16m^3\log m+O(m^3)
\]

is not consumed by the separated-jet change of basis.

What remains is to insert the explicit rational factors from Note 417 into
the full arithmetic lower/analytic upper comparison of Note 401.  The
rank, field-of-definition, and extra tangential-height parts of the strict
carrier lift are now closed.


# Note 1760. Rowwise Casoratian division leaves only one degree per layer

## 1. Result

This note isolates a theorem needed to turn the one-row calculation of
Notes 1754--1757 across the two-dimensional economic grid.

Let

\[
 S(x)=\begin{pmatrix}A(x)&B(x)\\ C(x)&D(x)\end{pmatrix}
\]

be a `2 by 2` polynomial matrix obtained after eliminating `N=2k`
grid columns.  Assume

\[
 \deg A,\deg D\le k,\qquad \deg B,\deg C\le k-1,       \tag{1.1}
\]

and that the eliminated labels are a union of `s` horizontal intervals

\[
 \Lambda=\bigcup_{j=0}^{s-1}
 \{(i,j):a_j\le i\le a_j+\ell_j-1\},
 \qquad \sum_j\ell_j=N.                                \tag{1.2}
\]

At `(i,j)` the column is

\[
 (1,y_{i,j})^t,\qquad y_{i,j}=b^i\Theta^j,
 \qquad x_{i,j}=i+\alpha j,                             \tag{1.3}
\]

and suppose

\[
 S(x_{i,j})(1,y_{i,j})^t=0\quad((i,j)\in\Lambda).      \tag{1.4}
\]

Define the top-row Casoratian

\[
 F_S(x)=bA(x)B(x+1)-B(x)A(x+1).                       \tag{1.5}
\]

Then

\[
 \boxed{
 \prod_{j=0}^{s-1}\prod_{i=a_j}^{a_j+\ell_j-2}
 (x-i-\alpha j)\ \mid\ F_S(x).}                      \tag{1.6}
\]

If `b!=1`, then `F_S` is not identically zero.  Consequently

\[
 F_S(x)=R_s(x)
 \prod_{j=0}^{s-1}\prod_{i=a_j}^{a_j+\ell_j-2}
 (x-i-\alpha j),qquad \deg R_s\le s-1,               \tag{1.7}
\]

with `R_s!=0`.

Thus processing a whole horizontal interval consumes all but **one** of
the available Casoratian degrees.  The unexplained boundary state grows by
at most one degree per completed layer, not by the number of columns.

## 2. Divisibility and nonvanishing

At two consecutive eliminated labels in the same row, (1.4) gives

\[
 A(x)=-B(x)y,\qquad A(x+1)=-B(x+1)by.
\]

Substitution in (1.5) gives `F_S(x)=0`, proving every factor in
(1.6).  Irrationality of `alpha` makes the displayed roots belonging to
different layers distinct, although divisibility with multiplicity is not
needed for the degree estimate when the intervals themselves are disjoint
in abscissa.

The degree bound (1.1) gives

\[
 \deg F_S\le 2k-1=N-1.                                \tag{2.1}
\]

The divisor in (1.6) has degree

\[
 \sum_j(\ell_j-1)=N-s,                                \tag{2.2}
\]

so (1.7) follows once `F_S` is nonzero.

Neither `A` nor `B` can vanish identically: otherwise (1.4) would force a
nonzero polynomial of degree at most `k` or `k-1` to vanish at all
`2k` eliminated abscissae.  If `F_S=0`, the nonzero rational function
`A/B` would satisfy

\[
 {A(x+1)/B(x+1)\over A(x)/B(x)}=b.                    \tag{2.3}
\]

The left side tends to one at infinity for every nonzero rational
function, forcing `b=1`.  This contradiction proves `R_s!=0`.

## 3. Exact terminal high-wedge formula

Take two unused adjacent columns in one new layer,

\[
 (x,c\tau),\qquad(x+1,bc\tau),                        \tag{3.1}
\]

where `tau` records that layer.  Apply `S` and form the homogeneous
three-row quotient columns

\[
 H_0=(\sigma_0,x\sigma_0,\sigma_1)^t,qquad
 H_1=(\sigma'_0,(x+1)\sigma'_0,\sigma'_1)^t.          \tag{3.2}
\]

Let `W=H_0 cross H_1`.  Regarding its three coordinates as quadratic
polynomials in `tau`, their coefficient determinant is

\[
 \boxed{
 \det_{\tau}(W_0,W_1,W_2)
 =-bc^3\det S(x)\det S(x+1)F_S(x).}                   \tag{3.3}
\]

Indeed, write

\[
 \begin{aligned}
 \sigma_0&=A(x)+cB(x)\tau,&
 \sigma_1&=C(x)+cD(x)\tau,\\
 \sigma'_0&=A(x+1)+bcB(x+1)\tau,&
 \sigma'_1&=C(x+1)+bcD(x+1)\tau.
 \end{aligned}
\]

The universal three-quadratic wedge identity of Note 1754 factors the
coefficient determinant into three `2 by 2` determinants.  The first and
third are `c det S(x)` and `bc det S(x+1)`; the middle one is
`cF_S(x)`, proving (3.3).

Suppose the new layer offers `r-1` adjacent starting positions and none of
their abscissae is an old determinant root.  Since `R_s` has degree at
most `s-1`, at most `s-1` starts can kill (3.3).  Therefore, whenever
`s<r`, at least

\[
 \boxed{r-s}                                           \tag{3.4}
\]

adjacent starts have a nonzero terminal high-wedge coefficient minor.
This is an exact chart-selection statement, not a positivity heuristic.

## 4. What remains for a row-to-row induction

Equations (1.7) and (3.4) solve the **terminal transversality** part of a
row transition: after `s` rows, only a degree-`s-1` boundary polynomial
can exclude starts in the next row.

They do not yet construct the next canonical factor.  To continue the
induction one must also choose two transformed pivot columns which are
linearly independent, so that a degree-one matrix factor can annihilate
them, and control the height of that factor.  In symbols, one still needs

\[
 \det\bigl(S(x)(1,c)^t,
            S(x+1)(1,bc)^t\bigr)\ne0                 \tag{4.1}
\]

at a compatible start.  Formula (3.3) concerns the coefficient wedge of
two high columns with a new layer variable and does not imply (4.1) after
specialization.  A simultaneous zero-count theorem for (3.3) and (4.1),
or a larger interface state covering both, is the next row-to-row lemma.

Nor does this note prove the general `m>1` block theorem.  Its contribution
is to show that the layer boundary complexity is linear in the number of
completed layers and hence compatible with an `O(r)` interface at economic
depth, rather than exploding with the `O(r^2)` processed columns.

## 5. Checker

`tools/check-rowwise-casoratian-division.py` constructs the unique
row-Pade matrix for exact rational samples, verifies all annihilation and
determinant identities, divides `F_S` by every internal row factor, checks
the degree `s-1` bound through three processed rows, and independently
verifies the universal high-wedge identity (3.3).


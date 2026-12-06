# The boundary quotient has a Gram square but not naive total positivity

Status: this note rules out a tempting total-positivity shortcut for the
all-page boundary determinant of Note 1069.  It then gives an exact Gram
and Cauchy--Binet reformulation in which cancellation **between** maximal
Pluecker coordinates is impossible.  This separates the remaining problem
into a single associated-graded nonvanishing statement.  That statement is
not yet proved for arbitrary `s`.

## 1. The honest polynomial block is not signable totally nonnegative

Fix `v`, put `n=2(s-v)+1`, and clear the common Laurent denominator as in
Note 1064.  The honest source column `(a,r)` becomes

\[
 P_{a,r}(x)=x^{a+r}(x+2)^r(x+1)^{n-a},
 \qquad 0\le r\le a,\quad a+r\le n.              \tag{1}
\]

Every coefficient of (1) is nonnegative.  This makes a planar-network or
total-positivity proof look plausible, but coefficientwise positivity is
not enough.  Already at `n=3`, consider coefficient rows numbered by the
power of `x`.  The following five exact two-by-two minors occur:

\[
\begin{array}{c|c|c}
\text{rows}&\text{columns }(a,r)&\det\\ \hline
(0,2)&(0,0),(1,0)&2\\
(0,2)&(0,0),(1,1)&2\\
(0,2)&(0,0),(2,0)&1\\
(0,3)&(0,0),(1,0)&1\\
(2,3)&(1,1),(2,0)&-3.
\end{array}                                      \tag{2}
\]

Their product is `-12`.  In that product every row and every column occurs
an even number of times.  Therefore independent sign changes on rows and
columns leave the sign of the product unchanged.  If one signing made all
nonzero two-by-two minors positive, the product would be positive, a
contradiction.

Thus the full honest coefficient matrix is not totally nonnegative under
any row/column signing.  A direct invocation of the Lindstrom--Gessel--
Viennot lemma for all its columns cannot prove the desired determinant.
Any valid path model must first pass to a more selective Schur or compound
matrix; it cannot identify (1) itself with a compatible planar path matrix.

## 2. Orthogonal quotient coordinates

Let `P` be any full-row-rank matrix whose rows form the old prefix in Note
1069, and let `C` be the next layer (`L_j` or the current layer).  Work over
the ordered real field.  The orthogonal projection onto the right kernel of
`P` is

\[
 \Pi_P=I-P^T(PP^T)^{-1}P.                        \tag{3}
\]

The quotient rows have the Gram matrix

\[
 \boxed{\Gamma(P,C)=C\Pi_PC^T}.                  \tag{4}
\]

Since `Pi_P` is positive semidefinite with image `ker P`,

\[
 \operatorname {rank}\Gamma(P,C)
 =\operatorname {rank}\bigl(C|_{\ker P}\bigr).  \tag{5}
\]

In particular, for `m=#rows(C)`, the desired full quotient rank is
equivalent to

\[
 \det\Gamma(P,C)>0.                              \tag{6}
\]

The Schur-complement identity gives

\[
 \det\Gamma(P,C)=
 {\det\left(\begin{bmatrix}P\\C\end{bmatrix}
             \begin{bmatrix}P\\C\end{bmatrix}^{T}\right)
  \over \det(PP^T)}.                             \tag{7}
\]

Both denominator and numerator in (7) have canonical positive signs; the
column-sort sign from Note 1069 has disappeared because it is squared.

## 3. Cauchy--Binet removes inter-minor cancellation

For `A=[P;C]`, Cauchy--Binet says

\[
 \det(AA^T)=
 \sum_{|K|=\operatorname {rows}(A)}\det(A_K)^2.  \tag{8}
\]

Consequently different maximal minors can never cancel.  This is a genuine
improvement over expanding one arbitrary rectangular determinant, where
equal-weight Ferrers matchings carry competing signs.

The same observation works with the Rees parameter.  Clear common powers
of `t`, regard every entry as a real polynomial in `lambda=t^{-1}`, and
write

\[
 \det A_K(\lambda)=c_K\lambda^{e_K}+\cdots.
\]

If `E=max e_K`, then

\[
 [\lambda^{2E}]\det(AA^T)
 =\sum_{e_K=E}c_K^2>0                            \tag{9}
\]

as soon as one maximal leading Pluecker coordinate is nonzero.  Thus there
is no remaining cancellation **between** Ferrers matchings which land in
different Pluecker coordinates.

## 4. Interaction with the confluent Vandermonde

After the fixed-`v` Taylor transformation, every candidate leading
coordinate uses columns

\[
 y^j(e^y-1)^v.                                   \tag{10}
\]

Changing (10) to `y^j e^{vy}` is unitriangular on every Ferrers initial
interval.  For a fixed admissible multiplicity vector `mu`, its Hermite
factor is therefore

\[
 {\prod_v\prod_{j=0}^{\mu_v-1}j!
   \over\prod_{i=0}^{K-1}i!}
 \prod_{u<v}(v-u)^{\mu_u\mu_v}>0.                \tag{11}
\]

Equation (11) shows that the Hermite/exponential half of every admissible
leading coordinate is nonzero and has controlled sign.  Equations (8)--
(9) show that different coordinates then add as squares.

What remains is narrower than the signed sum in Note 1069, but it has not
vanished: one must prove that at least one maximal-degree **honest-source
Pluecker coordinate** survives the successive radial truncations.  Inside
one fixed coordinate, several source matchings may still cancel before the
square in (8) is taken.  The five-minor obstruction (2) shows why global
total positivity cannot simply prohibit that cancellation.

Define `AG(s)` to be the assertion that the maximal-Rees-degree associated
graded matrix of the stacked rows

\[
 L_-,L_0,\ldots,L_{s-1},C_s                     \tag{12}
\]

has the upper-bound rank from Note 1069.  Then (9)--(11) give the precise
remaining implication

\[
 \boxed{AG(s)\Longrightarrow
  \operatorname {rank}Q_j=R-2\ (j<s),\quad
  \operatorname {rank}Q_{\rm cur}=2s.}           \tag{13}
\]

`AG(s)` is a sufficient leading-term statement rather than a tautological
renaming of the final rank.  Note 1075 now shows that this sufficient
statement is actually too strong: the raw leading-level matrices lose rank
for `s=1,...,5`, while the full Newton/Stirling matrices have the desired
rank.  Thus every Hermite factor in (11) is explicit and positive, but the
missing directions live at subleading Stirling levels.  The Gram square
removes cancellation at any one fixed level; it does not permit those
levels to be discarded.

## 5. A saturated chart suffices, but does not yet give a literal square

There is an important simplification.  For a lower bound one may discard
every rejected honest column and retain only the `B R` columns obtained by
multiplying the decreasing-`a` saturated chart by the source coefficients
`u=0,...,B-1`.  These columns are an honest subset, so any nonzero minor on
them is already a nonzero minor of the rectangular matrix.  The lower block
still has rank `BR-F_s` by its Smith profile.

This observation has been checked on the whole boundary chain, not only on
the lower block.  For `s=1,...,5`, the chart-only ranks agree term by term
with the rectangular ranks of Note 1069.  In particular at `s=5` they are

\[
1732\to1802\to1872\to1942\to2012\to2082\to2092. \tag{14}
\]

Thus rejected-column relation tails are **not** a necessary obstruction to
the desired lower bound.  The earlier version of this note attributed the
parity coupling to those tails; (14) corrects that diagnosis.

Why does the square argument still not follow immediately?  In the Rees
coordinates of Notes 1064--1066, a chart column is

\[
 t^{-a} f_{a,r}(x)(e^{x^2/t}-1)^v.               \tag{15}
\]

After the individual factors `t^{-a}` are removed, a constant Taylor change
does split `f_(a,r)` into even and odd canonical Taylor columns.  But that
change mixes columns having different weights `a`.  Before removing the
weights it is a Laurent, rather than degree-zero unimodular, change at the
finite radial wall.  Equivalently, it shifts the source index `u` by
different amounts in different columns.  This is exactly the filtration
measured by the weighted-window lemma and the Smith defect `F_s`.

Therefore it would still be premature to claim that the boundary determinant
itself is the square of one confluent Vandermonde.  The rigorous square is
the Gram sum (8).  A future LGV proof may work entirely in the saturated
chart, but it must incorporate the `a`-weighted radial shifts before the
even/odd boards become identical.

## 6. Verification

Run

```text
python tools/check-boundary-gram-and-tp-obstruction.py
```

The first checker constructs (1) exactly, verifies all five minors in (2)
and their sign-invariant negative product, and audits (7)--(8) on an exact
rational full-rank example.  The second command below compares the
chart-only boundary chain:

```text
python tools/check-general-stable-boundary-symbol.py --chart-only 1 2 3 4
python tools/check-general-stable-boundary-symbol.py --chart-only 5
```

The identities (3)--(9) are general linear algebra; the finite calculations
guard the stated obstruction, sign conventions, and the chart-only
pressure test.  They do not replace an all-`s` proof of `AG(s)`.

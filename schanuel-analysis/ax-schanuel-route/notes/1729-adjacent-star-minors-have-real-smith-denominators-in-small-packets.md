# Note 1729. Adjacent-star minors have real Smith denominators in small packets

## 1. Question and normalization

For the six adjacent stars of Note 1725, let

\[
 M=( [\Theta^d]g_J)_{0\le d\le D,\ J\in S(J_0)}.
\]

The checker used row reduction to select the first \(D+1\) pivot columns.
Write the resulting square coefficient minor as \(P\).  The displayed
constant certificate is the solution of

\[
 Pa=e_0.                                                   \tag{1.1}
\]

To separate harmless column contents from genuine lattice index, write

\[
 P=P_{\rm prim}\operatorname {diag}(s_0,\ldots,s_D),       \tag{1.2}
\]

where every column of \(P_{\rm prim}\) is a primitive integer vector and
\(s_j\in\mathbf Q^*\).  We compute:

* \(\det P_{\rm prim}\);
* the Smith form of \(P_{\rm prim}\);
* a full-pivot fraction-free Bareiss elimination;
* the actual denominator of \(P_{\rm prim}^{-1}e_0\);
* the standard shift displacement rank
  \(\operatorname {rank}(ZP-PZ)\).

This audits the particular RREF-selected minor.  It does not optimize over
all full-rank minors of the star.

## 2. Exact six-packet data

All computations use \((\alpha,b)=(2/7,3)\), as in Notes 1723 and 1725.
Bit counts are maximum numerator/denominator bit lengths.

| \((r,T)\) | size | star input | certificate | primitive determinant | nonunit Smith factors | largest Smith | target denominator | shift displacement rank |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| \((3,1)\) | 3 | 7 | 5 | 10 | 2 | 7 | 7 | 3 |
| \((3,2)\) | 5 | 19 | 18 | 43 | 3 | 25 | 23 | 5 |
| \((3,3)\) | 7 | 31 | 54 | 94 | 5 | 46 | 40 | 7 |
| \((4,3)\) | 10 | 38 | 38 | 171 | 9 | 46 | 44 | 10 |
| \((4,4)\) | 13 | 60 | 102 | 391 | 11 | 104 | 103 | 12 |
| \((4,5)\) | 14 | 88 | 297 | 552 | 12 | 264 | 256 | 14 |

Here “target denominator” refers to the common denominator of
\(P_{\rm prim}^{-1}e_0\).  For the original rational system \(P\), the
corresponding denominator bit lengths are

\[
 5,\ 19,\ 39,\ 36,\ 85,\ 260.                             \tag{2.1}
\]

Thus the large invariant factors are not confined to directions irrelevant
to the constant target.  In the last two packets the primitive target
denominator nearly reaches the largest Smith factor.

Every selected primitive minor is nonunimodular.  The number of nonunit
Smith factors grows from \(2\) to \(12\); the observed matrices are not a
unimodular basis hidden by one global column content.

## 3. Bareiss does not expose a finite telescoping collapse

Using exact full pivoting and choosing a smallest available nonzero pivot,
the Bareiss pivot bit sequences are

\[
\begin{array}{c|l}
(3,1)&1,3,10\\
(3,2)&4,14,27,37,43\\
(3,3)&15,29,46,65,88,96,94\\
(4,3)&17,32,50,64,83,103,127,145,164,171\\
(4,4)&26,63,101,129,167,196,231,263,290,325,355,380,391\\
(4,5)&38,83,131,172,216,260,302,356,400,449,499,539,560,552.
\end{array}                                                \tag{3.1}
\]

Fraction-free exact divisions occur, but they do not keep the pivots at the
input-height scale.  The final pivots recover the large primitive
determinants.  Some small packets also have zero leading principal minors,
so a single no-pivot Neville/Bareiss chain is not uniformly available for
this ordering.

This is finite evidence against the idea that ordinary fraction-free
elimination automatically gives the desired additive height.  It is not a
lower bound for every possible structured elimination.

## 4. Three standard shortcuts fail for the selected minors

### 4.1 Total unimodularity

A square minor of a totally unimodular integer matrix has determinant
\(0,\pm1\).  All six primitive determinants have more than one bit and
nontrivial Smith factors.  Therefore the selected minors are neither
unimodular nor submatrices of a totally unimodular realization preserving
their primitive coefficient lattice.

Integer-unimodular Pascal or falling-factorial row transformations preserve
the Smith factors.  They may redistribute coefficient sizes but cannot
remove these denominators.

### 4.2 Standard Toeplitz displacement

For the lower shift \(Z\), the ranks of

\[
 ZP-PZ                                                     \tag{4.1}
\]

are \(3,5,7,10,12,14\), respectively: full rank in five packets and only
one below full rank in \((4,4)\).  Hence the RREF-selected minors do not
have the usual bounded Toeplitz/Hankel displacement under their natural
coefficient and pivot-column order.

This does not exclude a different pair of displacement operators derived
from the Ferrers labels, or a low-rank representation before pivot-column
selection.

### 4.3 Evaluation interpolation

Passing from coefficients of a degree-\(D\) polynomial to its values at
\(0,1,\ldots,D\) uses a Vandermonde matrix of determinant

\[
 \prod_{k=1}^{D}k!.                                       \tag{4.2}
\]

Thus ordinary evaluation interpolation imports its own large index.
The monomial-to-falling-factorial transform is integer unimodular, but by
Smith invariance it cannot erase the factors already present in
\(P_{\rm prim}\).  The normalized binomial basis divides by the factorials
and merely moves this cost into denominators.

## 5. What remains possible

The table does not disprove a bound

\[
 h(a_J)\le h(M)+\operatorname {poly}(r)\log(T+2).          \tag{5.1}
\]

Only six packets with \(r\le4\) were tested, and the polynomial in (5.1)
has not been specified.  In particular, the \(209\)-bit excess in the
\((4,5)\) certificate is finite counterevidence, not an asymptotic
contradiction.

A successful theorem must use structure absent from the four generic
mechanisms above.  Concrete possibilities are:

1. select a different \((D+1)\)-minor whose Smith factors avoid \(e_0\);
2. prove a Ferrers-labelled displacement identity with adapted, rather than
   ordinary shift, operators;
3. factor \(P=LDU\) so that the large diagonal factors cancel against the
   constant target and the original column scales;
4. construct the constants directly from Pluecker incidence without
   inverting a coefficient minor.

Any proposed factorization must reproduce (or deliberately avoid) the
nonunit Smith data in Section 2.  Merely citing Bareiss, Pascal, or
interpolation does not do so.

No asymptotic inverse-height theorem or Schanuel consequence is claimed.

## 6. Exact checker

tools/check-adjacent-star-structured-inverse.py reconstructs the six stars,
selects exactly the RREF pivot minors used by Note 1725, primitive-normalizes
their columns, computes their Smith forms and fraction-free pivot sequences,
checks the target denominators and standard displacement ranks, and verifies
the interpolation determinant (4.2).

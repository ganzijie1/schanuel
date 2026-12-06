# Note 1532. Central Pascal resonances have genuine one-column platforms

## 1. The global Newton correction to the principal-part formula

Note 1530 gives an all-parameter formula for the highest coefficients of
one local periodic Hermite interpolant (H_{s,r}).  That formula is valid,
but a central (v=0) coefficient of the **global** Newton interpolant is
not, in general, the coefficient of the first central (H_{s,r}) alone.

Write the central node order as (sigma_0,sigma_1,ldots), put

\[
 Q_j(K)=\prod_{k=0}^{\sigma_j}(K-k)^{D-\sigma_j+1},
 \qquad
 C_j(S)=\prod_{u<j}(S-\sigma_u),
\]

and define the Newton corrections recursively by

\[
 A_{j,r}(K)=
 {H_{\sigma_j,r}(K)-
   \sum_{u<j}A_{u,r}(K)C_u(\sigma_j)
  \over C_j(\sigma_j)}\pmod {Q_j(K)}.                 \tag{1.1}
\]

Then the actual central tail is

\[
 [K^qS^0]F_r=\sum_j C_j(0)[K^q]A_{j,r}.              \tag{1.2}
\]

Only indices with (deg Q_j>T) are needed.  Monic reduction modulo
(Q_j) never moves a coefficient upward, so (1.1)--(1.2) can be computed
using only coefficients of degree at least (T).  Combining this filtered
Newton recursion with Note 1530's principal-part--Toeplitz formula gives an
explicit (R\times h) central matrix without constructing a dense Hermite
inverse.

The checker compares this corrected tail with the original global
Newton--Hermite construction in the regression cases.  In particular it
reproduces the exact (D=21,p=23) relation of Note 1528.  Omitting the sum
over nearby active fibres does not reproduce that matrix.

## 2. Primitive reduction modulo (p)

Fix a prime (D<p<T).  Compute (1.1)--(1.2) modulo (p^2).  For row (r),
let

\[
 M_{D,T,r}=\prod_{\substack{D<q<T\\qr<T}}q .          \tag{2.1}
\]

If (pr<T), every entry in row (r) is divisible by (p) modulo (p^2),
so it may be divided by (p) before reduction modulo (p).  Division by
the remaining factors of (2.1) is multiplication by units modulo (p).
The common rational denominator has prime support at most (D), and hence
is also a common unit modulo (p).  Thus this procedure gives the actual
primitive central block over (mathbf F_p), up to one harmless common
unit.

Finally apply the integral Pascal-cardinal transformation

\[
 \Phi_\ell(K)=K^T\sum_{u=0}^{h-1-\ell}
 (-1)^u{T+u-1\choose u}(K-1)^{\ell+u}.                \tag{2.2}
\]

Let (P_w) be its first (w) columns.

## 3. Resonance polynomials and the exact nesting law

Put

\[
 {cal K}_w=\ker(P_w^t)\subseteq\mathbf F_p^R.         \tag{3.1}
\]

For (lambda=(\lambda_1,ldots,lambda_R)), record the left-kernel
polynomial

\[
 L_\lambda(Z)=\sum_{r=1}^R\lambda_rZ^{r-1}.           \tag{3.2}
\]

Every coefficient of (3.2) is a ratio of ((R-1))-minors, hence an
explicit subdeterminant of the principal-part--Toeplitz--Pascal matrix.
The maximal-minor ideal of (P_w) vanishes modulo (p) exactly when
({\cal K}_w\ne0).

There is an all-degree identity

\[
 {cal K}_{w+1}={\cal K}_w\cap
 \ker(\lambda\mapsto\lambda\cdot c_{w+1}),           \tag{3.3}
\]

where (c_{w+1}) is the new column.  Consequently a new column lowers the
left nullity by either zero or one.  Formula (3.3) does **not** imply strict
decrease: the new column can annihilate the entire surviving left kernel.

## 4. Finite scan through (D=40)

The exact modular scan covered every pair

\[
 5\le D\le40,
 \qquad D<p<T=\tau_D-(\lceil D^{2/3}\rceil+1),        \tag{4.1}
\]

namely 1036 ((D,p))-pairs.  This is a finite calculation, not an
all-(D) theorem.  Fourteen pairs have a singular first square prefix:

\[
\begin{array}{c|l}
D& p\text{ with positive prefix excess}\
\hline
6&7\\
9&23\\
12&23,29\\
21&23,109\\
24&37,73\\
27&37,59\\
32&73\\
33&73\\
37&59\\
40&73.
\end{array}                                           \tag{4.2}
\]

The prefix excess (w-R) is one in twelve cases and two in exactly

\[
 (D,p)=(21,23),\qquad(40,73).                          \tag{4.3}
\]

No excess larger than two occurs in the finite range (4.1).

At (D=21,p=23), the ranks for widths (R,R+1,ldots) are

\[
 4,4,5,5,5.                                           \tag{4.4}
\]

At the new resonance (D=40,p=73), they are

\[
 9,9,10,10.                                           \tag{4.5}
\]

Thus in both cases the first added column is a genuine platform: it does
not reduce the nullity.  The assertion that every added Pascal column
lowers the resonance order is false.

## 5. (T+1) is not a universal resonance parameter

The (D=21,p=23) kernel polynomial has a simple factor
(Z-(T+1)).  This does not extend to a rule relating root multiplicity to
prefix excess.

At (D=12,p=29), the unique last kernel polynomial is

\[
 22+Z+Z^2=(Z-14)^2\pmod {29},
 \qquad14\equiv T+1\pmod {29},                        \tag{5.1}
\]

but its prefix excess is only one.  Conversely, at (D=40,p=73) the
prefix excess is two while its last kernel polynomial

\[
 54+12Z+15Z^2+71Z^3+50Z^4+Z^5
 +24Z^6+2Z^7+53Z^8+Z^9                              \tag{5.2}
\]

has no root at (T+1) (indeed it has no linear factor over
(mathbf F_{73})).  Hence neither

\[
 \text{prefix excess}=\operatorname{ord}_{Z=T+1}L(Z)
\]

nor either inequality suggested by that equality is valid.

## 6. What survives

The exact surviving mechanism is the nested-kernel law (3.3).  An
all-degree bounded-excess theorem would require a uniform observability
statement: among every bounded number of consecutive new columns, at least
one must pair nontrivially with every surviving resonance polynomial.
Neither the local truncated logarithm nor the single value (T+1) supplies
that statement.

The finite scan supports, but does not prove, excess at most two.  It cannot
exclude a later platform of arbitrary length, cannot prove an (R+O(1))
primitive prefix, and cannot replace a symbolic subresultant or recurrence
argument.

`tools/scan-central-pascal-resonances.py` implements (1.1)--(3.2), performs
the finite scan, and contains regressions for (4.4), (4.5), and (5.1).


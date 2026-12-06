# Note 1515. The split primitive-normal complete-tail map is unit, but the raw first leaf shell is not

## 1. Question and normalization

This note tests the abstract transfer of Note 1508 against the actual split
periodic-Hermite/Spencer matrix of Notes 1509--1512.  It never asks the raw
normal matrix to have a unit minor.  First extract the forced row content

\[
 M_{T,r}^{>D}=\prod_{\substack{p>D\\pr<T}}p,                \tag{1.1}
\]

and work over (R_D=\mathbf Z[1/D!]).  Only the resulting primitive
Bockstein quotient is eligible for the Rees transfer.

For (h=\lceil D^{2/3}\rceil), let (C_{D,T}) be the rational matrix
`reduced_matrix(D,h)` of Note 1512.  Its columns are the genuine Hermite
tail coordinates (q+v\geq T), and its rows are the first (R) pure-normal
symbols.  Clear the common denominator, divide row (r) by (1.1), and call
the resulting integral matrix (overline C_{D,T}).

## 2. The actual primitive normal quotient passes the finite unit test

Exact Smith calculation gives

\[
\begin{array}{c|c|c|c|c}
D&T&R&(M_{T,r}^{>D})_{r=1}^R&\operatorname {SNF}(\overline C_{D,T})\\ \hline
3&3&0&-&\text{vacuous}\\
4&6&1&(5)&(1)\\
5&9&1&(7)&(1)\\
6&12&1&(77)&(1)\\
7&16&1&(143)&(7)\\
8&21&2&(46189,1)&(1,102900)\\
9&25&2&(1062347,11)&(1,44100)\\
10&31&2&(30808063,143)&(1,6615).
\end{array}                                                \tag{2.1}
\]

All remaining factors in the last invariant divide a power of \(D!\).
Hence the maximal-minor ideal is the unit ideal over \(R_D\).  For the
nontrivial adjacent-extension cases in this range, \(D=8,9,10\) and
\(R=2\), the first Smith invariant is \(1\).  Therefore the ideal of
\((R-1)\)-minors already
contains \(1\) over \(\mathbf Z\).

This is a genuine finite certificate for the real primitive normal map,
not the formal matrix of Note 1508.  It says that after forced-content
extraction and Rees saturation of the complete tail, there is no finite
Smith obstruction through \(D=10\) to a unit adjacent extension.

## 3. Direct projection to the first leaf shell fails

Now retain only columns with \(q+v=T\), the first nonzero Hermite leaf
shell, and repeat exactly the same denominator clearing and rowwise forced
content extraction.  The Smith invariants are

\[
\begin{array}{c|c|c|c}
D&T&R&\operatorname {SNF}(\overline C^{(0)}_{D,T})\\ \hline
4&6&1&(7)\\
5&9&1&(11)\\
6&12&1&(91)\\
7&16&1&(2261)\\
8&21&2&(1,52067400)\\
9&25&2&(1,83128500)\\
10&31&2&(1,6185025).
\end{array}                                                \tag{3.1}
\]

After removing primes at most (D), the determinant-line indices are

\[
                 7, 11, 91, 323, 253, 377, 187          \tag{3.2}
\]

for \(D=4,\ldots,10\).  Thus the raw first-shell map is never primitive in
this range.  The earliest counterexample is \(D=4\).  At \(D=8\), the
residual index is \(253=11\cdot23\), even though the complete-tail primitive
map is a unit over \(R_8\).

The conclusion is precise: higher Hermite shells are not dispensable.
Their columns supply the Bezout combinations which make the complete
primitive normal Fitting ideal a unit.  Projecting to the first shell
before forming/saturating the Rees comparison destroys those combinations.

## 4. The Bockstein--Krylov chain supplies the adjacent unit

Put $Q=\delta^p-\delta$, so that

\[
                         \partial+Q=pC.                     \tag{4.1}
\]

The three operators commute.  If $F\in J_T$ and $pr<T$, binomial
expansion gives

\[
 {\partial^rF\over p}
 ={(-Q)^rF\over p}
  +rC(-Q)^{r-1}F
  +\sum_{k=2}^r {r\choose k}p^{k-1}C^k(-Q)^{r-k}F.          \tag{4.2}
\]

The first term restricts to zero on the leaf because $Q^rF|_V$ is a
linear combination of pure leaf derivatives of order at most $pr<T$.
Consequently

\[
 \left.{\partial^rF\over p}\right|_V
 \equiv r\left.C(-Q)^{r-1}F\right|_V\pmod p.               \tag{4.3}
\]

This uses exactly one forced factor $p$, not $p^r$.  In the large-prime
range of Note 1512, $p>D$ and $r\leq R\leq D$, so $r$ is a unit
modulo $p$.  Define the Krylov states

\[
                         e_r=C(-Q)^{r-1}F.                  \tag{4.4}
\]

Then $(-Q)e_r=e_{r+1}$.  In ordinary normal powers the Bockstein symbol
has coefficient $r$; after divided-normal normalization by $r!$, which
is legal over $R_D=\mathbf Z[1/D!]$, the adjacent transition coefficient
is $1$.  This is the genuine operator-theoretic source of the unit
superdiagonal in Note 1508.

It also explains the table in Section 3.  The $Q$-Krylov shift moves
through higher Hermite shells.  Deleting all columns $q+v>T$ deletes the
chain homotopy which realizes the adjacent unit and leaves the nonunit
indices (3.2).  The complete-tail primitive matrix retains the chain and
has unit Fitting ideal.

## 5. The real two-term complex and what is still missing

The finite two-term object actually certified here is

\[
 R_D^{N_{\rm tail}}
 \xrightarrow{\ \overline C_{D,T}\ }
 R_D^R,                                                    \tag{5.1}
\]

with the source filtered by Hermite excess $q+v-T$.  Its associated
graded degree zero is the nonprimitive matrix (3.1), while its saturated
complete-tail Fitting ideal is a unit by (2.1).  In particular, the unit
comes from a filtered Bezout combination across several leaf shells, not
from an invented unit superdiagonal.

What remains unproved is a chain-level statement: the Bezout combination
must lift from the periodic-Hermite presentation to the integral
Spencer/principal-parts differential, and its determinant-line
trivialization must agree with the geometrically selected first nonzero
leaf-jet/Fitting line.  The raw shell restriction has index (3.2), so that
agreement cannot be the naive projection.  It requires an explicit
filtered homotopy using the higher shells.

> **Revised transfer target.**  Construct an integral filtered chain map
> whose normal component is $\overline C_{D,T}$, whose higher-shell
> homotopies realize a Bezout certificate for its maximal-minor ideal, and
> whose induced map to the first leaf determinant line has unit index over
> $R_D$.  A map obtained by deleting all $q+v>T$ columns cannot satisfy
> this target, already for $D=4$.

Formula (4.3) proves the local adjacent-unit symbol for every $p>D$.
What remains is to lift the Krylov states (4.4), simultaneously in $p$,
to one integral Rees chain homotopy and to prove that its determinant-line
trivialization has no residual index beyond $D!$.  Tables (2.1) and
(3.1) are respectively positive and negative finite tests of those two
requirements.

The checker `tools/check-split-primitive-rees-to-first-leaf.py` recomputes
(2.1)--(3.2) from the actual matrices.

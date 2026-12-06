# The critical-width quotient peels one explicit tail pivot at a time

## 1. Closed block profile

Fix a clean page `s` and a critical width

\[
 L_0=\left\lceil\frac{s+2}{2}\right\rceil
 \le L\le2s+1.                                    \tag{1.1}
\]

After quotienting all old rows and splitting by reflection, the exact
finite certificates have three column blocks:

\[
 K_1\quad(j=1),\qquad K_2\quad(j=2),\qquad
 T_L\quad(j\ge3).                                 \tag{1.2}
\]

Their orders obey the closed law

\[
 \boxed{
 c=L-2,qquad
 a=\left\lfloor\frac{2s-L+2}{2}\right\rfloor,qquad
 b=\left\lceil\frac{2s-L+2}{2}\right\rceil,}      \tag{1.3}
\]

where `a=|K_1|`, `b=|K_2|`, and `c=|T_L|`.  In
particular `a+b+c=2s`.  The tail is the completely explicit set

\[
 \boxed{T_L=\{(0,j,1,s):3\le j\le L\}.}            \tag{1.4}
\]

The two reflection parities have the same `K_2` and `T_L`.  Their `K_1`
orbits are related termwise by

\[
                         (u,v)\longmapsto(u-1,v+1). \tag{1.5}
\]

After a row permutation, both quotient matrices have the same block-zero
pattern and are block triangular with diagonal orders `(a,b,c)`.

For page five the complete critical-width sequence is

\[
\begin{array}{c|cccccccc}
L&4&5&6&7&8&9&10&11\\ \hline
(a,b,c)&(4,4,2)&(3,4,3)&(3,3,4)&(2,3,5)&
(2,2,6)&(1,2,7)&(1,1,8)&(0,1,9).
\end{array}                                       \tag{1.6}
\]

Thus increasing `L` peels exactly one pivot from `K_1,K_2` alternately and
adds it to the explicit tail.  At the last anchor width `L=2s+1`, the
entire problem is one `K_2` scalar plus a `(2s-1)`-dimensional tail.

The law (1.3)--(1.5) is now asserted by the checker itself; it is not merely
read from printed output.  It passes all minimal widths through `s=10` and
every page-five width in (1.6), including two unrelated good primes where
recorded.  This is still finite evidence for the quotient law.

## 2. The tail determinant before old-row projection is a theorem

Put

\[
                         q=2L+1+s.
\]

For a positive endpoint row use the depth coordinate of Note 1051,

\[
                         D=q+L-n.
\]

For `c_j=(0,j,1,s)`, the two first-depth labels from Note 1051(4.1) are

\[
 w_+(c_j)=L+j+2s,qquad w_-(c_j)=L-j+2.            \tag{2.1}
\]

The first lies beyond the current endpoint band `2<=D<=2s+1`.  The
reflected column first appears at

\[
                         D=L-j+2.                  \tag{2.2}
\]

As `j=L,L-1,...,3`, these are exactly the distinct depths
`2,3,...,L-1`.  Formula 1051(4.2) gives the common nonzero diagonal

\[
 \boxed{q\,s!\,S(q-1,s),}                         \tag{2.3}
\]

up to the reflection-parity sign.  Therefore the raw endpoint restriction
on `T_L`, ordered by decreasing `j`, is triangular and has determinant

\[
                         \bigl(\pm q,s!S(q-1,s)\bigr)^{L-2}\ne0. \tag{2.4}
\]

This proves the tail nonvanishing for every `s,L`; no finite computation or
generic-normality assertion is used.

## 3. Why the quotient tail needs one more lemma

The columns `c_j` themselves need not annihilate all old rows.  They must be
corrected by an old-row right inverse.  To carry (2.4) into the actual
quotient, that correction must preserve the first-depth flag.  The exact
missing statement for the **tail** is:

> **FILTERED ENDPOINT PROJECTION.**  There is a projection onto the old-row
> kernel such that a column of first depth `D` is changed only by columns of
> first depth at least `D`.  On `T_L` its diagonal is a unit.

Given this statement, (2.4) proves the complete tail block in the quotient.
The zero patterns computed at every audited width are exactly the predicted
filtered block triangularity, but an RREF zero pattern is not an all-order
proof of the projection lemma.

Update: Note 1291 shows that this first-depth formulation must not be
extended to the `j=1,2` body.  Some body coordinates are raw-zero on the
whole current band and become nonzero only after old-row Padé elimination.
The body requires the Padé-remainder identification stated there.

## 4. The remaining body is only the first two logarithmic levels

After removing `T_L`, the remaining depths are

\[
                         D=L,L+1,\ldots,2s+1,      \tag{4.1}
\]

with cardinality `2s-L+2=a+b`.  Note 1051(3.11) writes every fixed-depth
symbol as

\[
 \sum_\ell \log(1+z)^\ell P_{D,\ell}(z).          \tag{4.2}
\]

The observed quotient chart says that, after the tail is removed, only the
`j=1` and `j=2` compatibility chains remain.  Ordinary Padé normality for
these logarithmic powers is controlled by the confluent exponential
Wronskian

\[
                         t^r e^{ut},               \tag{4.3}
\]

because `z=e^t-1`.  The Wronskian is a confluent Vandermonde and is nonzero;
this is the same all-multiplicity mechanism proved in Note 1064(8)--(11).

What is not automatic is that the global box compatibility map identifies
the actual `K_1,K_2` quotient blocks with the appropriate lower set in
(4.3).  Thus the remaining determinant theorem has been narrowed to:

1. prove FILTERED ENDPOINT PROJECTION;
2. identify its `j=1,2` body with the two-level confluent-Vandermonde lower
   set;
3. check the single source-wall exchange which implements (1.5).

No arbitrary high logarithmic power or growing dense Schur complement
remains in this formulation.

## 5. Mechanical audit

The parameterized checker now verifies the profile, orbit identities,
equal parity zero patterns, and nonzero diagonal-block minors:

```text
python tools/check-general-endpoint-reflection-blocks.py 5 4 --witness
python tools/check-general-endpoint-reflection-blocks.py 5 11 --witness
python tools/check-general-endpoint-reflection-blocks.py 10 6 --witness
```

The optional `--chain-scan` examines every available `i=0,j=1,2` orbit in
the old-row quotient.  It finds a particularly simple common `j=2` chart,

\[
                         (0,2,u,0),\quad3\le u\le b+2,                \tag{5.1}
\]

through the page-five critical range.  This supplies the candidate
two-level Wronskian chart; its all-parameter identification is not yet
claimed.

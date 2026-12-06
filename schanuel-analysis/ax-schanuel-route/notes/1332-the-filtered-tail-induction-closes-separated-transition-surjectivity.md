# The filtered tail induction closes separated-transition surjectivity

## 1. The pure-tail packet

Fix a clean pair in the separated-transition range

\[
                         2s+1<L<{s(s+3)\over2}.   \tag{1.1}
\]

The current positive endpoint rows have depth labels

\[
                         D=2,3,\ldots,2s+1.        \tag{1.2}
\]

For each such \(D\), put

\[
             j_D=L-D+2,\qquad c_D=(0,j_D,1,s).    \tag{1.3}
\]

Because \(L>2s+1\),

\[
                         3\le j_D\le L,            \tag{1.4}
\]

so all \(c_D\) are honest source columns.  They are exactly the last
\(2s\) tail cells

\[
                         j=L-2s+1,\ldots,L.        \tag{1.5}
\]

Note 1291 gives their two first depths:

\[
 w_+(c_D)=L+j_D+2s>2s+1,\qquad
 w_-(c_D)=L-j_D+2=D.                             \tag{1.6}
\]

Thus only the reflected orientation enters the current band.

## 2. Raw triangular current block

Order columns by increasing \(D\), equivalently decreasing \(j\), and
rows by increasing depth.  The first nonzero current entry of \(c_D\) is
on row \(D\).  Formula 1051(4.2), as recorded in Note 1289, gives the
common diagonal

\[
                         \delta_{L,s}
 =\pm q\,s!\,S(q-1,s)\ne0,\qquad q=2L+1+s.       \tag{2.1}
\]

Every later coefficient has larger depth.  Hence in each reflection
parity the raw \(2s\)-by-\(2s\) block is triangular with determinant

\[
                         \delta_{L,s}^{\,2s}\ne0. \tag{2.2}
\]

No stable source wall or all-height lift is used here.

## 3. Abstract filtered projection lemma

Let \(A\) be the old-row map and suppose there is a projection

\[
                         \Pi:V\longrightarrow\ker A               \tag{3.1}
\]

preserving the descending first-depth filtration:

\[
                         \Pi(F^DV)\subseteq F^DV. \tag{3.2}
\]

If \(c_D\) has first depth \(D\), then

\[
                         \Pi(c_D)-c_D\in F^DV.     \tag{3.3}
\]

Therefore its coefficient on the first depth-\(D\) current row is
unchanged, and it has no current coefficient of smaller depth.  Applying
this simultaneously to (1.3), the current restriction of
\(\Pi(c_D)\) remains triangular with the same diagonal (2.1).  It follows
that the current quotient map has rank \(2s\) in each parity.

Moreover its triangular inverse also preserves the depth filtration.
Subtracting the corresponding current right inverse extends \(\Pi\) to a
projection onto the kernel of old plus current rows, still satisfying
(3.2).  Thus filtered surjectivity propagates from one page to the next.

## 4. Induction across the separated transition

For fixed \(L\), order pages by increasing \(s\).

Before entering (1.1), the stable pages satisfy
\(L\ge s(s+3)/2\).  Notes 1267--1268 give a lower-unitriangular page
splitting: positive Hermite excess raises the deficit/depth flag, and the
pivot transition is

\[
                         (Q,d)\longmapsto(Q+2,d+2). \tag{4.1}
\]

Together with the initial central-band Newton splitting, this supplies a
projection satisfying (3.2) at the last stable page.

Apply Section 3 successively to every \(s\) satisfying (1.1).  Equations
(1.3)--(2.2) prove the next page and extend the filtered projection.  This
continues until \(L\le2s+1\), where the critical FACE decomposition takes
over.  Its predecessor properties and unit boundary exchanges are exactly
the same filtration compatibility used in Notes 1297, 1307, 1311, and
1314.

Consequently

\[
 \boxed{\operatorname {rank}M_{L,s}=4s
 \quad\text{throughout the separated-transition range}.}         \tag{4.2}
\]

This is SEPARATED-TRANSITION SURJECTIVITY from Note 1331.

## 5. Scope: this does not yet prove terminal global rank

The initial central band, stable clean pages, the pure-tail induction
above, and the critical FACE pages cover the complete **clean endpoint
band**.  The terminal central matrix, however, runs through

\[
 Q_L=2L^2+O(L),
\]

namely about \(L\) periods of length \(2L+1\).  The clean endpoint
parameterization describes only the early boundary band; it does not by
itself glue every later period in the terminal coupled Newton matrix.

Therefore (4.2) closes STS exactly as stated but does not prove the full
single-center Hilbert formula

\[
 \operatorname {rank}J_{L,T}
 =\min\left\{C_L,\sum_{q<T}w_L(q)\right\}.         \tag{5.1}
\]

That formula still requires the all-period coupled Pluecker/Schur
recurrence highlighted in Note 1177.  The pure-tail induction supplies
one formerly missing family of diagonal blocks for that recurrence.

## 6. Regression

The endpoint checker now treats the all-tail case explicitly and asserts
the correct moving interval (1.5), rather than the fixed interval starting
at \(j=3\).  It also asserts first-depth preservation for every reported
tail correction.

The first transition cases pass:

    python tools/check-general-endpoint-reflection-blocks.py 3 8 --witness
    python tools/check-general-endpoint-reflection-blocks.py 4 10 --witness

Both parities select precisely the packet (1.5), have identical triangular
zero patterns, and retain the candidate first depth under old-row
correction.

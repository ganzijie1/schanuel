# Note 1838. Ferrers Hall matching needs block carry elimination

## 1. Scope and verdict

Keep the factorially normalized endpoint matrix

\[
 C_{n,(i,j)}
 ={1\over i!j!}D^n\!\left(U^iV^j\right)(0),
 \qquad
 U=e^{2t}-1,\quad V=-\log(1-t).
\tag{1.1}
\]

For a componentwise lower Ferrers set \(S\subset\mathbf N^2\) of size
\(T\), use the consecutive jet rows \(0,\ldots,T-1\).  At an odd prime
\(p\), form the unit-support graph

\[
 (i,j)\sim n
 \quad\Longleftrightarrow\quad
 C_{n,(i,j)}\not\equiv0\pmod p.
\tag{1.2}
\]

This note tests the literal Hall statement left open in Note 1835.  The
answer has two distinct negative layers.

1. The raw unit-support graph need not have a full matching.  The first
   failure at \(p=3\) is the size-\(18\) Ferrers shape \((9,9)\).
2. Dividing every column independently by the smallest power of \(p\)
   occurring in that column does not repair the theorem.  At \(p=3\),
   the first failure of this stronger rule is the size-\(27\) shape
   \((12,9,6)\).

Thus a valid carry-lift theorem cannot require all columns to match at
each raw digit level, and it cannot lift columns independently.  It must
perform block elimination among columns at the same residual level and
then construct the next Bockstein matrix.

This is a support-graph result.  It is different from Note 1837, where a
full matching exists but the signed matching weights cancel in the
determinant.

## 2. Exact normalized entries

Let \(S(n,i)\) be a Stirling number of the second kind and
\(\left[{n\atop j}\right]\) an unsigned Stirling number of the first
kind.  The normalized entries are

\[
 C_{n,(i,j)}
 =
 \sum_{a=0}^n
 {n\choose a}2^a S(a,i)
 \left[{n-a\atop j}\right].
\tag{2.1}
\]

In particular, they are integers, vanish for \(n<i+j\), and begin with

\[
 C_{i+j,(i,j)}=2^i{i+j\choose i}.
\tag{2.2}
\]

Formula (2.2) gives the leading carry criterion of Note 1835, but the
counterexamples below depend on the whole column, not only its first
entry.

## 3. Minimal raw Hall failure

Take \(p=3\) and

\[
 S_{18}=\{(0,j),(1,j):0\le j\le8\},
\tag{3.1}
\]

the Ferrers partition \((9,9)\).  On rows \(0,\ldots,17\), the column
\((1,8)\) is identically zero modulo \(3\):

\[
 C_{n,(1,8)}\equiv0\pmod3
 \qquad(0\le n\le17).
\tag{3.2}
\]

It is therefore an isolated vertex.  The maximum matching has size
\(17\), and Hall's condition fails.

This failure has an exact digit explanation.  Change the local
coordinate from \(t\) to \(x=V\).  This is a lower-unitriangular
divided-power coordinate change.  Write

\[
 U=\Phi(x)
 =\exp\!\left(2(1-e^{-x})\right)-1
 =\sum_{m\ge1}\phi_m e_m(x),
\tag{3.3}
\]

where \(e_m(x)=x^m/m!\).  Since \(V^8/8!=e_8(x)\), the coefficient of
\(e_{8+m}(x)\) in \(Ue_8(x)\) is

\[
                  \phi_m{8+m\choose m}.
\tag{3.4}
\]

For \(1\le m\le8\), Lucas' theorem kills the binomial coefficient:
\(8=(22)_3\), so adding any positive \(m<9\) creates a carry.  At
\(m=9=(100)_3\), the addition is carry-free, but direct differentiation
of (3.3) gives

\[
                         \phi_9=2382\equiv0\pmod3.
\tag{3.5}
\]

Thus a carry-free digit position can still disappear because the
coordinate-change coefficient vanishes.  A unit linear term does not
make all higher digit coefficients units.

The checker exhausts every Ferrers partition of every size below \(18\)
at \(p=3\), and none fails.  Its extended mode proves more: for sizes
below \(18\), it factors every nonzero entry that can occur, obtains
exactly \(348\) relevant odd primes, and checks all of them.  Any other
odd prime preserves the characteristic-zero support graph.  Hence
\((p,T,S)=(3,18,(9,9))\) is the smallest raw unit-support Hall failure
over all odd primes, within the consecutive-row problem (1.2).

This minimality is a finite exhaustive certificate, not an all-size
classification.

## 4. Independent column lifting also fails

A natural attempted repair assigns each column its local depth

\[
 m_s=\min_{0\le n<T}v_p(C_{n,s})
\tag{4.1}
\]

and joins \(s\) to rows where equality holds:

\[
 s\sim_{\min}n
 \quad\Longleftrightarrow\quad
 v_p(C_{n,s})=m_s.
\tag{4.2}
\]

This is the unit graph after independently dividing column \(s\) by
\(p^{m_s}\).  It does repair (3.1): there \(m_{(1,8)}=1\), and after
division its neighbours are

\[
                         11,13,15,16,17.
\tag{4.3}
\]

Nevertheless (4.2) is false as a general Ferrers Hall theorem.  At
\(p=3\), take the partition

\[
                         S_{27}=(12,9,6).
\tag{4.4}
\]

All \(27\) column minima are already zero.  The two columns

\[
                         (1,8),\qquad(2,5)
\tag{4.5}
\]

have the same complete unit neighbourhood:

\[
 N(\{(1,8)\})=N(\{(2,5)\})=\{26\}.
\tag{4.6}
\]

Therefore

\[
 |N(\{(1,8),(2,5)\})|=1<2,
\tag{4.7}
\]

which is an explicit Hall witness.  The maximum matching has size \(26\).

Exact enumeration shows that every \(p=3\) Ferrers shape of size at most
\(26\) satisfies Hall for the independently normalized graph (4.2).
Thus (4.4) is the minimal \(p=3\) counterexample to that particular
repair.  No claim of global minimality over all odd primes is made for
the second counterexample.

## 5. What survives

There is a simple all-size restricted theorem.  For the horizontal and
vertical Ferrers chains

\[
 S_{\rm hor}=\{(0,j):0\le j<T\},\qquad
 S_{\rm ver}=\{(i,0):0\le i<T\},
\tag{5.1}
\]

the normalized matrices are lower triangular, with respective diagonals

\[
 1,\ldots,1,
\qquad
 1,2,2^2,\ldots,2^{T-1}.
\tag{5.2}
\]

For every odd prime they have a unique perfect matching and unit
determinants

\[
 1,\qquad 2^{T(T-1)/2}.
\tag{5.3}
\]

More generally, Note 1836's distinct-total-degree block is valid whenever
its leading additions are carry-free.  What fails is extending those
one-pivot-per-order blocks to arbitrary mixed Ferrers multiplicities by
Hall alone.

The correct higher-level object is not the graph obtained by scaling
each original column separately.  If several columns compete for too few
unit rows, one must:

1. choose a maximum unit block;
2. eliminate that block by an integral \(p\)-adic transformation;
3. divide the unresolved residual combinations by \(p\);
4. recompute the graph of the resulting combinations.

At every stage, Note 1837's signed noncancellation condition is still
needed in addition to Hall.  Therefore the remaining statement is a
blockwise, noncancelling Bockstein matching theorem, not a digitwise
Ferrers Hall theorem on the original columns.

## 6. Consequence for the Schanuel route

The divided-power decomposition remains useful: it explains valuations
of leading entries and organizes residual levels.  But it does not give
the minimum normalized Ferrers basis required by Note 1834 through a
static matching argument.

For the relation-adapted auxiliary construction, a successful local
theorem must explicitly control the integral elimination matrices of the
repeated-order blocks.  Even if that local theorem is found, Note 1836's
Archimedean short-lift problem remains separate.

## 7. Verification

Run:

    python tools/check-carry-lift-ferrers-hall.py

This verifies the two \(p=3\) minimal counterexamples, their Hall
witnesses, the coordinate-digit explanation, and the axis-chain theorem.
For the all-odd-prime minimality audit of the first counterexample, run:

    python tools/check-carry-lift-ferrers-hall.py --extended

The extended audit enumerates \(421428\) prime-shape pairs below size
\(18\).

# Note 1839. Prefix-saturated digit elimination needs continuous Archimedean reduction

## 1. Purpose and verdict

For the normalized endpoint jet matrix \(C_{D,T}\), Notes 1835--1837
organize local pivots by total order, prime digits, and Bockstein layers.
Note 1836 shows that local saturation does not by itself control the
last kernel minimum.  This note implements an exact integer elimination
that combines both structures.

1. Order the original columns \((i,j)\) by total degree \(i+j\).
2. At jet row \(r\), order the still-active columns by the vector of
   valuations of their row-\(r\) entries at primes \(p\le T+1\).
3. Use pairwise extended-gcd column operations to create the row gcd and
   clear that row in every other active column.
4. Optionally LLL-reduce the remaining active integer lattice before
   proceeding to row \(r+1\).

All transformations are integral and unimodular.  After row \(r\), the
active columns form a basis of the **full saturated integer kernel** of
the first \(r+1\) jet rows.  At the end, the \(D^2-T\) free columns are
a saturated basis of \(\ker_{\mathbf Z}C_{D,T}\).

The finite verdict is sharp.

* Without step 4, the deterministic digit-gcd order becomes enormous
  almost immediately: at \((D,T)=(4,8)\) its final basis height is
  \(59320040629307379250505783304\).
* With prefix-wise reduction, the same height is \(140\); at
  \((4,10)\) it is \(380\), and at \((5,12)\) it is \(1540\).
* The construction therefore gives a concrete Archimedean-compatible
  candidate and rigorous finite upper bounds.  Present LLL and
  determinant estimates do not prove that its height is \(\exp(o(T))\)
  when \(D\log D=o(T)\ll D^2\).  Their worst-case loss is already of
  order the kernel rank \(q\sim D^2\), larger than \(T\).

Thus continuous reduction is necessary for this explicit digit order,
but the standard worst-case reduction theorem is not sufficient for the
mesoscopic proof.

## 2. Exact layered algorithm

Let \(N=D^2\) and start with a column permutation \(Q_0\in
\operatorname {GL}_N(\mathbf Z)\) that orders \((i,j)\) by
\((i+j,i,j)\).  Maintain

\[
 A=CQ,
 \qquad Q\in\operatorname {GL}_N(\mathbf Z).       \tag{2.1}
\]

Suppose rows \(0,\ldots,r-1\) have been processed.  Every active column
vanishes on these rows.  Permute the active columns by the key

\[
 \left(\sum_{p\le T+1}v_p(a_{rj}),
       (v_p(a_{rj}))_{p\le T+1},|a_{rj}|,j\right), \tag{2.2}
\]

with zero entries last.  This makes the order explicitly digit-aware;
the absolute value and column position only break ties.

For a pivot entry \(a\) and another active entry \(b\), choose the
deterministic Euclidean coefficients

\[
 sa+tb=g=\gcd(a,b).
\]

Apply to those two columns the unimodular block

\[
 \begin{pmatrix}s&-b/g\\t&a/g\end{pmatrix},
 \qquad \det=1.                                    \tag{2.3}
\]

With the convention that old columns multiply this block on the right,
the new row entries are \((g,0)\).  Folding (2.3) over every active
column leaves one gcd pivot \(g_r\ne0\) and zeros elsewhere in row \(r\).

Inductively, an integral relation among all columns must have zero
coefficient on pivot \(0\), then pivot \(1\), and so on, because
\(g_r y_r=0\) in \(\mathbf Z\).  Hence the columns still active after
row \(r\) are exactly a basis of

\[
 \ker_{\mathbf Z} C_{[0,r]}.                       \tag{2.4}
\]

This proves saturation at every prefix; it is stronger than merely
finding enough independent short relations.

For the reduced version, transpose those active columns, apply an
integer LLL transformation \(R_r\), and replace the active block by

\[
 Q_{\rm act}\longmapsto Q_{\rm act}R_r^{\mathsf T}.
\tag{2.5}
\]

Since \(R_r\) is unimodular, (2.4) and all preceding zeros are preserved.
The checker verifies \(CQ=A\), \(|\det Q|=1\), and the final kernel
equation exactly.

## 3. Exact finite growth

The following heights use the coefficient sup norm.  The `raw` column
is the literal total-degree/digit-gcd algorithm; `reduced` applies (2.5)
after every row.

\[
\begin{array}{c|c|c|r|r|c}
D&T&q&\text{raw height}&\text{reduced height}
 &\log(\text{reduced height})/T\\ \hline
3&4&5&16&6&0.448\\
3&5&4&372&12&0.497\\
3&6&3&119648&60&0.682\\
3&7&2&38612130000&7500&1.275\\
3&8&1&531672&531672&1.648\\
4&6&10&435048&20&0.499\\
4&8&8&59320040629307379250505783304&140&0.618\\
4&10&6&\text{more than }10^{120}&380&0.594\\
5&8&17&17584803566848&70&0.531\\
5&12&13&\text{more than }10^{280}&1540&0.612
\end{array}                                        \tag{3.1}
\]

Every reduced entry is the height of an explicit saturated basis, hence
a rigorous upper bound for the best saturated-basis height.  It is not
an exact last successive minimum unless \(q=1\).  In particular, the
small values in the highly underdetermined rows are genuine evidence
for balancing, but not an asymptotic theorem.

The smallest displayed failure of the *unreduced* deterministic order is
already \((D,T)=(3,6)\):

\[
 {\log119648\over6}=1.9487\ldots
 >2\log(1+\sqrt2).                                 \tag{3.2}
\]

Therefore a proof cannot postpone Archimedean reduction until after all
digit eliminations while estimating the intermediate transformations
by their norms.  Enormous intermediate directions may later cancel, as
the rank-one row \((3,8)\) also demonstrates.

## 4. What can currently be proved uniformly

The normalized entries obey a simple all-degree bound.  From

\[
 D^r(U^i/i!)(0)=2^rS(r,i),
 \qquad D^s(V^j/j!)(0)=\left[{s\atop j}\right],
\]

use \(S(r,i)\le i^r\),
\(\left[{s\atop j}\right]\le s!\), and binomial convolution to get

\[
 |C_{n,(i,j)}|
 \le n!\sum_{r=0}^n{(2D)^r\over r!}
 \le n!e^{2D}.                                    \tag{4.1}
\]

Let \(L=\ker_{\mathbf Z}C_{D,T}\), of rank \(q=N-T\), and let
\(\Delta_T(C)\) be the full-row determinantal divisor.  The standard
kernel determinant identity and Hadamard give

\[
 \det L={\sqrt{\det(CC^{\mathsf T})}\over\Delta_T(C)}
 \le\left(D(T-1)!e^{2D}\right)^T.                 \tag{4.2}
\]

General successive-minimum and lattice-basis inequalities then provide
some saturated basis with a bound of the coarse shape

\[
 \log B_{D,T}
 \le O\!\left(T^2\log T+DT+q\log q\right).        \tag{4.3}
\]

Likewise, the usual worst-case LLL comparison introduces an exponential
factor in \(q\), i.e. an additive \(O(q)\) term in logarithmic height.

In the mesoscopic range

\[
 D\log D=o(T)\ll D^2,
 \qquad q=D^2-T\sim D^2,                           \tag{4.4}
\]

neither term in (4.3) is \(o(T)\): the determinant term is at least on
the generic \(T^2\) scale, while the reduction guarantee pays
\(q\gg T\).  Thus the currently provable bound is not enough, despite
the favorable finite rows in (3.1).

## 5. The new exact theorem needed

Because (2.4) is intrinsic, once a prefix is saturated its active
lattice no longer depends on the particular digit-aware gcd history;
different histories merely choose different bases of the same lattice.
The finite success of (2.5) is therefore evidence for a special
geometric property of the nested endpoint lattices

\[
 L_r=\ker_{\mathbf Z}C_{[0,r]},                    \tag{5.1}
\]

not evidence that one clever pivot permutation alone solves the problem.

The sufficient theorem is a **uniform prefix-reduction bound**:

\[
 \text{each }L_r\text{ has a primitive basis }B_r
 \text{ with }
 \log\|B_r\|_\infty=o(r),                         \tag{5.2}
\]

and the passage \(B_{r-1}\to B_r\) can be made by an integral
transformation with cumulative logarithmic norm \(o(T)\).  For the
weaker analytic target, replace \(o(r)\) by a constant strictly below
\(2\log(1+\sqrt2)r\).

Standard LLL does not prove (5.2), because its theorem is uniform over
all rank-\(q\) lattices and pays for \(q\).  A proof must exploit the
Stirling convolution and the nested one-row quotients in (5.1), for
example by showing that every quotient admits a bounded primitive
lift inside a block whose size grows with \(D^2/r\).

## 6. Reproducibility

Run

```text
python tools/check-archimedean-compatible-digit-elimination.py
```

The checker constructs every extended-gcd and reduction transformation
exactly, verifies unimodularity and prefix clearing, certifies that the
free columns are the saturated kernel, and reproduces the displayed
finite heights.  It does not promote the LLL observations to (5.2).

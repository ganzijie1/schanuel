# Note 1554. The (Q_p)-adic graded separates before, but not after, the high window

The split in Note 1553 suggests filtering the mixed family

\[
 \{C_pQ_p^{r-1}:pr<T\}\ \cup\ \{Q_p^r:pr\ge T\}
\]

by powers of (Q_p=K^p-K).  This is useful, but it does not by itself prove
high-window injectivity.  The obstruction can be seen exactly after complete
central-Newton reduction.

## 1. The associated graded before projection

Let (F^a=Q_p^a A) in the complete interpolation algebra (A) over
\(\mathbf F_p\).  Provided the class of (C_p) is not in (Q_pA), the two
parts of the mixed family have valuations

\[
 \nu_Q(C_pQ_p^{r-1})=r-1,\qquad \nu_Q(Q_p^r)=r.       \tag{1.1}
\]

If (m=\lfloor(T-1)/p\rfloor), the occurring values are therefore

\[
 0,1,\ldots,m-1\quad\hbox{and}\quad m+1,m+2,\ldots,R. \tag{1.2}
\]

They are distinct (with the unused value (m) between the blocks).  Thus the
unprojected associated graded has the desired formal separation.  The missing
point is strictness: the high-window projection is not known to preserve this
filtration, and low terms of a graded initial form can be discarded.

## 2. Universal local initial form of a hard Frobenius power

For every interpolation node (k<p), write (K=k+z).  Since (p>D), every
permitted multiplicity is at most (D+1\le p), and

\[
 Q_p(k+z)=(k+z)^p-(k+z)\equiv-z\pmod {z^{D+1}}.       \tag{2.1}
\]

Consequently

\[
                         Q_p^r\equiv(-z)^r             \tag{2.2}
\]

at every local fibre.  This gives a clean (Q_p)-adic initial form, independent
of (p).  In the central layer (s=s_0), putting
\(m_0=D-s_0+1\) and \(\lambda_0=(s_0+1)m_0\), the first division is

\[
 Q_p^r\bmod \prod_{k=0}^{s_0}(K-k)^{m_0}.
                                                               \tag{2.3}
\]

For (r<m_0), this is the periodic Hermite polynomial with common translated
jet \((-z)^r\).  Note 1534 implies that its nonconstant degree is

\[
                       s_0m_0+r=\lambda_0-m_0+r.       \tag{2.4}
\]

Hence the central remainder itself reaches the retained window exactly when

\[
                       r\ge m_0-h,                     \tag{2.5}
\]

where (T=\lambda_0-h).  When (2.5) fails, the first *retained* term can only
be determined after the off-diagonal (G_v) propagation.  The condition
\(pr\ge\lambda_0\) does not change this: it concerns the unreduced degree, not
the degree of the central Hermite remainder.

## 3. Complete Newton reduction and the first collision

The checker constructs the monic triangular relations

\[
 G_v=Q_{s_v}(K)N_v(S)+\sum_{w>v}c_{vw}(K)N_w(S)
\]

directly over \(\mathbf F_p\), then reduces (Q_p^r) through all (D+1)
layers and keeps only cells (q+v\ge T).  Thus it includes precisely the
coupling omitted by a central-fibre argument.

The hoped-for statement “different (r) have different first retained
Newton cells” is false.  The smallest collision in the exhaustive range
\(5\le D\le14\), over all (D<p<T) and all hard rows
\(pr\ge\lambda_0\), is

\[
 (D,p,T,\lambda_0)=(12,29,42,49),\qquad r=2,3.        \tag{3.1}
\]

Both reduced powers begin at the same high cell

\[
                              (q,v)=(42,0).             \tag{3.2}
\]

Their coefficients there are respectively (4) and (25) modulo (29).
The next cells on the same total-degree diagonal already show that the two
rows are not proportional: at

\[
 (42,0),(41,1),(40,2),(39,3),(38,4),(37,5),(36,6)
\]

the coefficient vectors are

\[
 (4,13,17,28,23,3,10),\qquad
 (25,22,26,22,5,14,26).                                \tag{3.3}
\]

Thus (3.1) refutes only a one-pivot-per-(r) proof.  It does not refute
injectivity of the full hard block.

## 4. Consequence for the mixed family

The (Q_p)-adic filtration remains a good organizational device: it separates
the two unprojected blocks and identifies their local symbols.  But the high
projection is non-strict, and complete Newton reduction can merge their first
visible cells.  Therefore an all-degree proof must retain at least an entire
total-degree diagonal (a block Popov/Schreyer initial matrix), not merely one
leading cell per row.  The forced (C_pQ_p^{r-1}) block must then be coupled to
that diagonal matrix; the present calculation handles only the power block.

`tools/check-frobenius-powers-after-full-newton-reduction.py` verifies the
local jet identity, performs the full modular Newton reduction, finds the
minimal collision (3.1), and prints boundary profiles through (D=14).

# Note 1706. Active-set Casoratians prove fixed-\(S\) colon support

## 1. The nonzero-specialisation theorem

Let the old Ferrers multiplicities be \(q_0,\ldots,q_{S-1}\), with
\(N=\sum q_n\), on the complete \(r\times r\) frequency grid.  Append
the first edge at any node.  Assume \(b>0,b\ne1\), \(\alpha\) irrational,
and

\[
 r(r-S+1)>N.                                                   \tag{1.1}
\]

For any \(N\)-column base \(B\), its determinant \(D_B\), and all
border determinants \(G_e\),

\[
 \tau\ne0,\quad D_B(\tau)\ne0
 \quad\Longrightarrow\quad (G_e(\tau):e\notin B)\ne0.         \tag{1.2}
\]

Hence every non-\(\Theta\) irreducible factor in
\(\operatorname{rad}\gcd_eG_e\) divides \(\operatorname{rad}D_B\).
This includes the fixed lowest-frequency base.

## 2. Active-set Casoratian

If all borders vanished, interpolation from the nonsingular base would
give on the whole grid

\[
 \sum_{n=0}^{S-1}b^{in}\tau^{jn}P_n(i+\alpha j)=0.            \tag{2.1}
\]

For the appended node \(a\), \(\deg P_a\le q_a\); for all other nodes
\(\deg P_n<q_n\), and the edge leading coefficient is nonzero.  Thus

\[
 \sum_n\deg P_n\le N.                                         \tag{2.2}
\]

Keep only the active indices \(A=\{n:P_n\ne0\}\), of size \(s\le S\),
and form

\[
 W_A(z)=\det\bigl(b^{kn}P_n(z+k)\bigr)_
              {0\le k<s,\ n\in A}.                            \tag{2.3}
\]

Its degree is at most \(\sum_{n\in A}\deg P_n\).  If \(d_n=\deg P_n\),
its leading coefficient is

\[
 \left(\prod_{n\in A}\operatorname{lc}P_n\right)
 \det(b^{kn})_{0\le k<s,n\in A}
 =
 \left(\prod_{n\in A}\operatorname{lc}P_n\right)
 \prod_{n<m\in A}(b^m-b^n),                                  \tag{2.4}
\]

which is nonzero.

For every \(0\le i\le r-s\), \(0\le j<r\), equations (2.1) at the
\(s\) horizontal shifts give a nonzero null vector
\((b^{in}\tau^{jn})_{n\in A}\).  Therefore

\[
 W_A(i+\alpha j)=0.                                           \tag{2.5}
\]

These \(r(r-s+1)\ge r(r-S+1)>N\) points are distinct, contradicting
(2.2)--(2.4).  This proves (1.2).  Notice that the proof automatically
adapts to a smaller active set.

## 3. The component \(\Theta=0\)

At \(\Theta=0\), every old row at nodes \(n\ge1\) is supported only on
the \(r\) columns with \(j=0\).  Put

\[
 Q_+=\sum_{n=1}^{S-1}q_n.
\]

Thus

\[
 Q_+>r\quad\Longrightarrow\quad D_B(0)=0                     \tag{3.1}
\]

for every base.  More sharply, if \(L_B\) is the number of \(j=0\)
columns in \(B\), then

\[
 Q_+>L_B\quad\Longrightarrow\quad D_B(0)=0.                   \tag{3.2}
\]

For the standard balanced shape, \(Q_+=(S-1)T\); in the actual
fixed-\(S\), \(r=O(\sqrt T)\) regime, (3.1) excludes \(\tau=0\) for all
large \(T\).

This cannot be extended to arbitrary Ferrers shapes.  For \(S=2\), take
\(q_0=1,q_1=r\), and choose \(\alpha>r\).  The lowest \(N=r+1\)
frequencies are all \(r\) columns \((i,0)\) and then \((0,1)\).
At \(\Theta=0\), the \(r\) node-one rows
\[
 i^t b^i,\qquad0\le t<r,
\]
form a nonsingular Vandermonde block on \(i=0,\ldots,r-1\), while the
node-zero constant row pivots on \((0,1)\).  Hence \(D_0(0)\ne0\).
But the next node-one jet \(i^rb^i\) is supported on those same \(r\)
columns and lies in their span.  Therefore every outside border vanishes
at zero.  So \(\Theta\) is a genuine exceptional support component for
unbalanced shapes, not a proof artefact.

The exact general statement is: (1.2) holds for every \(\tau\ne0\);
at zero, (3.2) is a sufficient exclusion, while shapes with
\(Q_+\le L_B\) require separate analysis and can genuinely fail.

## 4. Remaining multiplicity problem

The Casoratian proves radical support only.  It does not compare the
\(p\)-adic orders of \(G_e\) and \(D_B\).  The full colon theorem still
requires
\[
 \min_e v_p(G_e)\le v_p(D_B)
\]
for every supported irreducible \(p\), which is a local Smith-form or
valuation statement absent from the root-count proof.

The checker verifies the leading coefficient, root count, the
\(\Theta=0\) rank criterion, and the explicit unbalanced counterexample.

## 5. Lean verification boundary

The file
\[
 \texttt{lean\_checks/ActiveSetCasoratianCheck.lean}
\]
has been compiled with the pinned Mathlib toolchain.  It formally proves
the exact root-count implication used after (2.5): over an arbitrary
field, a nonzero polynomial of degree at most \(N\) cannot vanish at more
than \(N\) pairwise distinct points.  It also instantiates this statement
with the grid cardinality \(r(r-S+1)\).

Lean does not presently formalize the determinant expansion (2.3), the
Vandermonde leading coefficient (2.4), injectivity of the
\(i+\alpha j\) grid, or the passage from simultaneous border vanishing to
(2.1).  Those remain ordinary mathematical arguments in this note; the
formal check must not be read as verification of the whole colon theorem.

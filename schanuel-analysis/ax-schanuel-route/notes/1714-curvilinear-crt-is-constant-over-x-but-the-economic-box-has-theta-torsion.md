# Note 1714. Curvilinear CRT is constant over \(X\), but the economic box has \(\Theta\)-torsion

## 1. The easy explicit CRT basis

At node \(n\), the curvilinear germ is
\[
 s\longmapsto (b^ne^s,\Theta^ne^{\alpha s}),
\]
and \(X^iY^j\) restricts to
\[
 b^{ni}\Theta^{nj}e^{(i+\alpha j)s}.                          \tag{1.1}
\]
Thus its first \(q_n\) coefficients are the Euler jets
\((i+\alpha j)^t b^{ni}\Theta^{nj}\).

There is an explicit CRT basis with no \(\Theta\)-denominator: use only
\(X\).  The ideals
\[
 ((X-b^n)^{q_n})\subset K[X]
\]
are pairwise comaximal because every \(b^n-b^m\) is a nonzero constant.
Newton or confluent Lagrange interpolation gives
\[
 K[X]_{<N}\simeq\bigoplus_n K[s]/(s^{q_n}),\qquad N=\sum q_n. \tag{1.2}
\]
Replacing ordinary derivatives by \(X\partial_X\) is triangular with
nonzero diagonal at \(X=b^n\).  Hence all denominators in this natural
basis are products of constants \(b^n-b^m\), never powers of
\(\Theta\).

The difficulty is entirely the demand that monomials lie in the
economic box \(0\le i,j<r\), rather than in the long staircase
\(\{1,X,\ldots,X^{N-1}\}\).

## 2. The valuation obstruction in the box

For any \(N\) chosen box monomials, let their \(Y\)-levels be
\(j_1,\ldots,j_N\).  A row at node \(n\) and any jet order has
\(\Theta\)-valuation exactly \(nj_c\).  Therefore every determinant
term has valuation
\[
 \sum_{\text{rows }a}n_a j_{\pi(a)}.
\]
The rearrangement inequality gives the tropical lower bound
\[
 v_\Theta(D)\ge
 \kappa(\mathbf q,\mathbf j):=
 \min_\pi\sum_a n_a j_{\pi(a)},                               \tag{2.1}
\]
obtained by pairing the largest node labels with the smallest
\(Y\)-levels.  Cancellation can only increase this valuation.

Equivalently, the box evaluation map over \(K[\Theta]\) has a cokernel
whose total \(\Theta\)-primary determinantal length is at least
\(\kappa\).  Hence it is not an integral CRT isomorphism even though it
becomes one after localizing at \(\Theta\).

## 3. Balanced two-node lower bound

Take \(S=2,q_0=q_1=T\), so \(N=2T\).  Each \(Y\)-level occurs in at
most \(r\) box columns.  The \(T\) node-one rows must be paired with the
\(T\) smallest selected levels.  Even after optimizing over every
choice of \(2T\) box columns, these levels have sum at least
\[
 \kappa_{T,r}
 =r{q(q-1)\over2}+a q,\qquad T=qr+a,\quad0\le a<r.            \tag{3.1}
\]
Consequently
\[
 v_\Theta(D)\ge\kappa_{T,r}.
\]
When \(r=O(\sqrt T)\),
\[
 \kappa_{T,r}=\Omega(T^2/r)=\Omega(T^{3/2}).                  \tag{3.2}
\]

The same obstruction occurs for every fixed \(S\ge2\), already from
any \(T\) rows with node label at least one.

## 4. Meaning for Newton conversion and multilevel lifting

An integral change of basis from the long \(X\)-Newton staircase to an
economic box would have to remove the torsion in (2.1), which is
impossible by unimodular row or column operations.  A multilevel
\(\Theta\)-lift may distribute the Smith exponents among levels and is
potentially useful after saturation, but it cannot reduce their sum.

Thus there is no unsaturated \(K[\Theta]\)-CRT conversion with total
degree/content ledger \(O(ST\log T)\) in the balanced economic regime:
the visible \(\Theta\)-primary determinant content alone is
\(\Omega(T^{3/2})\).  This does not rule out a projective route which
first removes justified common \(\Theta\)-content, nor does it prove
that the largest individual Smith exponent is that large.  It says that
any claimed low-height box CRT must explicitly localize, saturate, or
cancel this content; treating the conversion matrix as unimodular is
false.

## 5. Relation to the colon problem

Note 1706 shows that away from \(\Theta=0\) the active-set Casoratian
has the required support property.  The present calculation explains
why \(\Theta=0\) is special and why powers of \(\Theta\) repeatedly
appear as visible common content in bordered minors.  Determinantal
divisors may remove that content in a saturated kernel basis, but the
removal must precede any height claim.

The checker verifies the rearrangement minimum by exhaustive matching,
formula (3.1), its \(T^{3/2}\) growth, and the constant-denominator
one-variable confluent Vandermonde.

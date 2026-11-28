# Width-one boundary band: height audit and maximal-packet obstruction

Date: 2026-11-28

## 0. Verdict

Let

\[
 \mathcal C_s=\langle z^r y^k:0\le r,k<s,\ k+r\le s\rangle_{\mathbf Z},
 \qquad N=\lfloor s^2/2\rfloor,
\]

and keep the coefficient of the external anchor \(y^s\) equal to one.
The first omitted antidiagonal has a particularly clean exact meaning.  An
integral Pascal change, separately at every \(z\)-degree, identifies the
carrier plus anchor with the exponential jets

\[
 z^r e^{jz},\qquad
 m_0=s,\quad m_j=s-j+1\ (1\le j<s),\quad m_s=1.       \tag{0.1}
\]

Thus the width-one repair adds exactly one highest jet at every nonzero old
node, together with the marked node \(s\).  Both directions of the basis
change increase logarithmic sup height by only \(O(s)\).  Consequently the
desired \(\log H=o(s^2)\) property is invariant under this conversion.

This reformulation separates two facts which finite grade computations do
not separate:

1. the added band restores the integral marked image through \(s=12\);
2. every integral marked solution in the width-one carrier satisfies

\[
 \log H\ge\frac12s^2-O(s\log s).                    \tag{0.2}
\]

More generally, the same dual construction proves

\[
 \log H\ge(1/2-o(1))s^2                              \tag{0.2a}
\]

for every bandwidth \(w=o(s)\).  Thus no sublinear boundary band can prove
the required subquadratic height, regardless of cross-row saturation,
Stirling/\(\theta\) lifting, Newton-tail transport, or choice of integer
basis.  A viable carrier must have bandwidth comparable to \(s\), or must
leave this total-degree band family altogether.

Deterministic HNF/LLL gives the following attainable integral heights.  They
are upper bounds, not shortest-vector claims.

\[
\begin{array}{c|rrrrrrrr}
s&2&3&4&5&6&7&8&9\\ \hline
H&1&1&12&153&17748&3446100&27480402900&64136503210320\\
\log H/s^2&0&0&.1553&.2012&.2718&.3072&.3756&.3925.
\end{array}                                                    \tag{0.3}
\]

The table gives no asymptotic lower bound, but it rules out reading grade
one as numerical evidence for small height.

```text
WIDTH_ONE_EXPONENTIAL_JET_NORMAL_FORM:              PROVED
HEIGHT_DISTORTION_OF_PASCAL_CHANGE:                 O(s)
WIDTH_ONE_INTEGER_HEIGHT_LOWER_BOUND:               s^2/2-O(s log s)
EVERY_SUBLINEAR_BANDWIDTH_HEIGHT_LOWER_BOUND:        (1/2-o(1))s^2
SINGLE_MAXIMAL_CONFLUENT_PACKET_HEIGHT:             exp((1/2+o(1))s^2)
INDEPENDENT_THETA_LEVELS_SUFFICE:                   FALSE
CROSS_PACKET_SATURATION_REPAIRS_SUBLINEAR_BAND:     FALSE
SUBQUADRATIC_INTEGER_MONIC_HEIGHT_IN_w=o(s):         IMPOSSIBLE
SCHANUEL_PROVED:                                    FALSE
```

## 1. Integral exponential-jet normal form

For fixed \(r\), use

\[
 z^r y^k=z^r(e^z-1)^k
 =\sum_{j=0}^k(-1)^{k-j}\binom kj z^r e^{jz}.       \tag{1.1}
\]

The signed Pascal matrix is integral unitriangular.  Its inverse is the
ordinary Pascal matrix, since \(e^{jz}=(1+y)^j\).  For \(r=0\), the
correction columns \(1,y,\ldots,y^{s-1}\), together with the marked
\(y^s\), give nodes \(0,\ldots,s\).  For \(r\ge1\), the allowed values
\(0\le k\le s-r\) give \(0\le j\le s-r\).  Counting the powers of \(z\)
at each node proves (0.1).

Each coefficient in either Pascal transform is at most \(2^s\), and at
most \(s+1\) terms enter a coordinate.  Therefore

\[
 |\log H_{\rm mon}-\log H_{\rm exp}|\le s\log2+O(\log s).       \tag{1.2}
\]

In particular, no hidden quadratic height is introduced by using the node
coordinates.  The total number of columns including the anchor is

\[
 M=\sum_{j=0}^s m_j=\frac{s(s+1)}2+s,
 \qquad M-N=\Theta(s).                              \tag{1.3}
\]

This is the exact narrow state on which a future marked PM recursion should
operate.

There is also a useful alternative normalization inside the degree-\(s\)
block:

\[
 y(y-z)^{s-1}=y^s+
 \sum_{k=1}^{s-1}(-1)^{s-k}\binom{s-1}{k-1}z^{s-k}y^k.          \tag{1.4}
\]

It changes the marked anchor with height at most \(2^{s-1}\) and gives it
contact order \(2s-1\).  This is a genuine linear-height gain, but it does
not by itself supply the remaining \(N-(2s-1)\) cancellations.

## 2. A universal dual obstruction

First take width one and put \(q=\lfloor s/2\rfloor\).  Define

\[
 P_s(X)=(X-1)^q\prod_{j=2}^{s-1}(X-j)^{s-j+1}.       \tag{2.1}
\]

Its degree is exactly \(N-1\).  For every exponential jet in (0.1), the
associated row functional is

\[
 P_s(D)(z^re^{jz})|_{z=0}=P_s^{(r)}(j).             \tag{2.2}
\]

All jets at nodes \(2\le j<s\) vanish.  Applying this functional to an
order-\(N\) marked contact polynomial leaves only

\[
 P_s(s)+\sum_{r<s}c_{0,r}P_s^{(r)}(0)
          +\sum_{r<s}c_{1,r}P_s^{(r)}(1)=0.         \tag{2.3}
\]

Logarithmic differentiation, or elementary symmetric sums of reciprocal
roots, gives uniformly for \(r<s\)

\[
 \max\{|P_s^{(r)}(0)|,|P_s^{(r)}(1)|\}
 \le |P_s(s)|\exp\{-s^2/2+O(s\log s)\}.             \tag{2.4}
\]

At node one, derivatives below \(q\) vanish; for the rest this follows by
writing \(P_s=(X-1)^qQ_s\) and applying Leibniz' rule.  The main term is

\[
 \sum_{j=2}^{s-1}(s-j+1)\log\frac{j}{s-j}
 =-\frac12s^2+O(s\log s),                           \tag{2.5}
\]

using

\[
 \int_0^1(1-x)\log\frac{x}{1-x}\,dx=-\frac12.      \tag{2.6}
\]

The triangle inequality in (2.3) proves (0.2) for every integral solution.

The same proof excludes every sublinear bandwidth.  For

\[
 \mathcal C_{s,w}=\langle z^ry^k:0\le r,k<s,
                         k+r\le s-1+w\rangle,
\]

the old exponential nodes have multiplicities

\[
 m_j=\min(s,s+w-j),\qquad 0\le j<s.                \tag{2.7}
\]

Put

\[
 R=N-1-\sum_{j=w+1}^{s-1}m_j
  =N-1-\frac{s(s-1)-w(w+1)}2                       \tag{2.8}
\]

and

\[
 P_{s,w}(X)=X^R\prod_{j=w+1}^{s-1}(X-j)^{m_j}.      \tag{2.9}
\]

For \(w=o(s)\), one has \(R\ge0\), \(R=o(s^2)\), and
\(\deg P_{s,w}=N-1\).  It annihilates every jet at every node \(j>w\),
leaving at most \(s(w+1)=o(s^2)\) terms.  Uniformly for \(j\le w\) and
\(r<s\), Leibniz' rule changes logarithms by only \(O(s\log s)\), while

\[
 \sum_{h=w+1}^{s-1}m_h\log\frac{h-j}{s-h}
 =-\frac12s^2+o(s^2).                              \tag{2.10}
\]

The omitted interval, the added \(w\) in the multiplicities, and the factor
\(X^R\) contribute only \(o(s^2)\); the last contribution is nonpositive
for \(0\le j\le w<s\).  A final triangle inequality proves (0.2a).

## 3. The maximal confluent packet

Take prefix multiplicities \(0\le n_j\le m_j\), require \(n_s=1\), and
put \(T=\sum_j n_j\).  Among

\[
 z^r e^{jz},\qquad 0\le r<n_j,
\]

there is a unique rational exponential polynomial, normalized to have
coefficient one on \(e^{sz}\), whose first \(T-1\) derivatives vanish.
It is the standard partial-fraction packet for

\[
 P(X)=\prod_{j=0}^s(X-j)^{n_j}.                    \tag{3.1}
\]

Indeed, write

\[
 \frac1{P(X)}=\sum_{j=0}^s\sum_{q=1}^{n_j}
                  \frac{A_{j,q}}{(X-j)^q}.         \tag{3.2}
\]

The expansion at infinity shows that

\[
 \sum_{j,q}\frac{A_{j,q}}{(q-1)!}z^{q-1}e^{jz}
\]

has zero derivatives through order \(T-2\).  Since

\[
 A_{j,n_j}=\prod_{h\ne j}(j-h)^{-n_h},             \tag{3.3}
\]

normalization by the marked coefficient \(A_{s,1}\) gives, at any retained
node \(i<s\), the top-jet coefficient

\[
 |c_{i,n_i-1}|=
 \frac1{(n_i-1)!}
 \frac{\prod_{j<s}(s-j)^{n_j}}
      {\prod_{j\ne i}|i-j|^{n_j}}.                 \tag{3.4}
\]

This exact formula is the obstruction.

## 4. Matching packet asymptotic

To meet exactly the target by one maximal packet, take \(T=N+1\).  Relative
to the full width-one carrier, the number of deleted jets is

\[
 L=M-(N+1)<\frac32s.                               \tag{4.1}
\]

If node zero remains, put \(i=0\).  If it is deleted completely, that uses
\(s\) deletions, so fewer than \(s/2\) further deletions remain; node one,
which initially also has multiplicity \(s\), then retains more than
\(s/2\) jets, and we put \(i=1\).

For the full multiplicities, (3.4) at \(i=0\) gives

\[
 \log |c_{0,s-1}|
 =\sum_{j=1}^{s-1}(s-j+1)
       \log\frac{s-j}{j}+s\log s-\log s-\log((s-1)!).          \tag{4.2}
\]

The Riemann-sum term satisfies

\[
 \frac1{s^2}\sum_{j=1}^{s-1}(s-j)
 \log\frac{s-j}{j}
 \longrightarrow
 \int_0^1(1-x)\log\frac{1-x}{x}\,dx=\frac12.      \tag{4.3}
\]

Changing from \(i=0\) to \(i=1\) changes the logarithm by
\(O(s\log s)\).  Deleting one jet changes (3.4) by \(O(\log s)\), including
a deletion at the distinguished node after accounting for the factorial.
By (4.1), every allowed deletion pattern therefore changes (4.2) by only
\(O(s\log s)\).  This proves (0.2) for every prefix-coordinate packet of
size \(N+1\).

This packet computation alone would not exclude a combination of packets.
The independent dual argument in Section 2 does exclude every such
combination while the bandwidth is sublinear.

## 5. Relation to theta, Newton tail, and Fitting saturation

The boundary normalization (1.4) is the top member of the integral
fixed-total-degree \(\theta_2=y-z\) block.  Higher levels obey

\[
 \theta_{m+1}=m\theta_m-z^m.
\]

Applying these levels independently has determinant \(m\), and a complete
level staircase has index \(((m-1)!)^{E_m(s)}\).  Thus independent theta
lifting merely moves the denominator visible in (3.4); it cannot remove it.

After a PM split, Newton row differences are unimodular and transport a jet
block by

\[
 \operatorname{NewtonTail}_a(A_j)=V(j-1)T_a(j),
 \qquad \det T_a(j)=j^{ad}.
\]

The node powers in this determinant are the local factors appearing in
(3.4).  Inverting each \(T_a(j)\) separately reproduces the quadratic
packet obstruction.  More importantly, the dual polynomial proves that
even perfect Fitting saturation cannot make a sublinear-band representative
short enough.

The next viable target is a linear-band phase transition: for
\(w=\alpha s+O(1)\), determine the best dual exponent \(c(\alpha)\), and
test whether it reaches zero before the full rectangle.  This replaces the
disproved width-one short-representative target.

## 6. Reproduction

Run

```powershell
python computations/check_t4_h3_boundary_band_height.py
```

The checker uses exact FLINT HNF arithmetic for \(2\le s\le9\), verifies
the displayed attainable vectors, constructs the partial-fraction packet
with exact rational arithmetic for \(2\le s\le5\), checks all its vanishing
moments, verifies the dual degree and vanished jets exactly, and reports
finite lower-bound ratios tending toward the constant \(1/2\).
It stays below the large scans used for the full rectangle.

# Note 1662. Maximal minors remove large contents, but not the kernel-degree scale

## 1. The question and the correct invariant

For the square box \(0\leq i,j<r\), put

\[
 M_{(n,t),(i,j)}=(i+j\alpha)^t b^{in}\Theta^{jn}
 \quad(n\in {\cal N},\ 0\leq t<T).                 \tag{1.1}
\]

Here θ has temporarily been replaced by an indeterminate \(\Theta\), and
the coefficient field contains \(b,\alpha\).  If an \((N-1)\times N\)
submatrix \(A\), \(N=r^2\), has full row rank, its signed maximal minors
\(c_u\) give a kernel vector.  Since \(k[\Theta]\) is a PID,

\[
 g=\gcd_u c_u                                      \tag{1.2}
\]

generates the maximal-minor Fitting ideal (equivalently, it is the product
of the nonzero Smith factors).  The primitive kernel is \((c_u/g)_u\).
Thus a large determinant factor is useful only to the extent that it occurs
in **every** maximal minor.  For more than one-dimensional kernel, the
corresponding invariant is the least polynomial minimal index, not the
degree of an arbitrarily chosen cofactor vector.

Column extraction must also be recorded.  If the least centre is \(n_0\),
column \((i,j)\) contains \(\Theta^{jn_0}\).  Replacing \(A\) by

\[
 \widetilde A=A\,\operatorname{diag}(\Theta^{-jn_0})              \tag{1.3}
\]

removes a boundary monomial, but this diagonal operation is not unimodular.
A kernel vector transforms in the opposite direction and denominators must
again be cleared.  Consequently the monomial common to the minors is a
row/column-scaling content, not a free reduction of the coefficient degree.

## 2. An exact theorem for the value-only block

There is one large block for which the Fitting content can be described
completely.  Let \(q_u\in k(\Theta)^\times\), \(u\in U\), \(|U|=N\), and

\[
 V=(q_u^n)_{0\leq n\leq N-2,\ u\in U}.                         \tag{2.1}
\]

For an irreducible polynomial \(f\), attach to each unordered pair an edge
of weight

\[
 w_f(u,v)=v_f(q_v-q_u).
\]

Write \(E_f=\sum_{u<v}w_f(u,v)\) and
\(d_f(u)=\sum_{v\ne u}w_f(u,v)\).  The minor omitting \(u\) is the
Vandermonde product on \(U\setminus\{u\}\).  Hence, exactly,

\[
 v_f(c_u)=E_f-d_f(u),\qquad
 v_f(g)=E_f-\max_v d_f(v),                                  \tag{2.2}
\]

and therefore

\[
 v_f(c_u/g)=\max_v d_f(v)-d_f(u).                            \tag{2.3}
\]

This is the required separation:

* \(E_f\) counts all pairwise resultant/collision factors;
* \(E_f-\max d_f\) is the genuine common Fitting content;
* the residual primitive degree is controlled by the **spread of incident
  collision weights**, not by the total discriminant.

For the orbit grid \(q_{ij}=b^i\Theta^j\), the factors come from

\[
 b^i\Theta^j-b^k\Theta^\ell
 =\hbox{monomial}\,(1-b^{k-i}\Theta^{\ell-j}).                 \tag{2.4}
\]

Assume \(b\) is not a root of unity.  Over an algebraic closure, group the
linear factors by primitive displacement direction.  For a fixed primitive
direction, a linear factor joins vertices lying on the same lattice-line
segment; including all multiples makes each such segment a complete graph.
Its largest incident weight is therefore
\(O(r/\max(|\Delta i|,|\Delta j|))\), while for either choice of sign many
corner vertices have incident weight zero.  Factors belonging to distinct
reduced slopes cannot coincide unless \(b\) is torsion.  Summing the degrees
and the preceding incidence bound over primitive directions

\[
 1\leq |\Delta i|,|\Delta j|<r,\qquad
 \gcd(\Delta i,\Delta j)=1                                  \tag{2.5}
\]

gives both

\[
 \sum_{(2.5)}|\Delta j|=\Theta(r^3),\qquad
 \sum_{(2.5)}|\Delta j|\frac r{\max(|\Delta i|,|\Delta j|)}
 =O(r^3).                                                       \tag{2.6}
\]

Choosing a corner component and a fixed positive-density cone of directions
which do not enter the grid from that corner, (2.3) gives a lower bound
\(c r^3\): for example take opposite-sign primitive displacements with both
coordinates in fixed positive-density subintervals of \([1,r]\); the corner
has incidence zero, some interior line has an edge, and the sum of the
\(|\Delta j|\) roots is \(\gg r^3\).  For the upper bound, group directions
by \(m=\max(|\Delta i|,|\Delta j|)\).  There are \(O(m)\) directions in the
\(m\)-th shell, each linear factor has incidence \(O(r/m)\), and summing its
\(|\Delta j|\leq m\) roots gives
\(\sum_{m\leq r}O(m\cdot m\cdot r/m)=O(r^3)\).
The monomial factor \(\Theta\) contributes another \(O(r^3)\): directly,
its incident weight at a vertex of level \(j\) is a sum of
\(\min(j,\ell)\) over \(r^2-1\) other grid vertices.  Thus it has the same,
not a larger, order.  Consequently the primitive kernel of the consecutive
value block \(n=0,\ldots,r^2-2\) has maximum coefficient degree

\[
 \Theta(r^3)=\Theta(rS),\qquad S=r^2-1.                        \tag{2.7}
\]

The large common Vandermonde/resultant content therefore changes constants,
not the scale required in Note 1659.  Formula (2.2), rather than a raw
discriminant degree, is the rigorous reason.

## 3. Small mixed-Hermite computations

Exact computations used \(b=2\).  The \(r=2\) cases retain symbolic
\(\alpha\); the \(r=3\) cases use \(\alpha=10\) only to avoid frequency
collisions and are evidence about polynomial-matrix structure, not a theorem
for algebraic irrational \(\alpha\).  Columns are ordered by \(i\), then
\(j\).

| \(r,S,T\) | centres | degree of \(g\) | raw minor degrees | primitive degrees |
|---|---:|---:|---|---|
| \(2,1,3\) | \(1\) | \(1\) | \(2,1,2,1\) | \(1,0,1,0\) |
| \(2,3,1\) | \(0,1,2\) | \(1\) | \(3,2,3,2\) | \(2,1,2,1\) |
| \(3,2,4\) | \(0,1\) | \(4\) | \(7,7,6\) repeated | \(3,3,2\) repeated |
| \(3,4,2\) | \(0,1,2,3\) | \(12\) | \(20,19,17\) repeated | \(8,7,5\) repeated |
| \(3,8,1\) | \(0,\ldots,7\) | \(32\) | \(45,43,38\) repeated | \(13,11,6\) repeated |

For example, the symbolic \(r=2,S=3,T=1\) block has

\[
 g=\Theta-1,\qquad
 (c_u/g)=(-2\Theta(\Theta-2),\ 2(2\Theta-1),
 \Theta(2\Theta-1),\ 2-\Theta),                              \tag{3.1}
\]

up to one scalar and signs.  The factor \(\Theta-1\) is genuine
multicentre collision content: at \(\Theta=1\), two pairs of orbit bases
collide and the rank falls by two.  With centres \(1,2,3\), an additional
factor \(\Theta\) enters \(g\), but after primitive normalization the
maximum degree rises from two to three.  This is precisely the non-unimodular
column-scaling warning of Section 1.

The mixed \(r=3\) gcds include non-obvious polynomials besides monomials and
simple collision factors.  They are genuine rank-drop divisors of that
particular Hermite pattern.  Nevertheless the primitive maximum degrees
\(3,8,13\) remain comparable to \(rS=6,12,24\) in these tiny examples.
They show no \(o(rS)\) mechanism; they are too small to establish an
asymptotic lower bound.

## 4. Why Smith content alone does not close the balanced packet

For a polynomial matrix with \(m<N\), row degrees \(\rho_a\), generic minimal
index heuristics place the smallest syzygy degree near

\[
 \frac{\sum_a\rho_a}{N-m}.                                    \tag{4.1}
\]

Here the row at centre \(n\) has degree \(n(r-1)\).  With \(S\) centres,
\(T\) derivatives and the Note 1659 slack \(N-m\asymp r^2\),

\[
 \sum_a\rho_a\asymp T rS^2,\qquad
 \frac{\sum_a\rho_a}{N-m}\asymp rS                           \tag{4.2}
\]

when \(r^2\asymp ST\) and \(S\) is treated as the eventual large constant.
Thus even the generic benchmark is exactly the existing \(O(rS)\) degree,
not \(o(rS)\).  This is only a benchmark: the orbit Hermite matrix is highly
structured, so generic polynomial-matrix theorems cannot be applied without
proving the needed genericity/minimal-basis hypotheses.

The precise missing statement is now:

> **Orbit-Hermite minimal-index problem.**  For every balanced sequence
> \(r^2\asymp ST\), determine the least degree \(\mu\) of a primitive nonzero
> vector in \(k[\Theta]^{r^2}\) killed by (1.1), after all Smith
> contents and boundary column monomials are treated correctly.  A useful
> breakthrough for Note 1659 requires \(\mu=o(rS)\), together with
> arithmetic-height control.  A lower bound \(\mu\geq c rS\) would rule out
> this escape completely.

Section 2 proves the lower-bound scale for the value-only near-square
extreme.  It does **not** prove it for mixed derivatives or for the
positive-dimensional kernel used in Note 1659.  No uniform low-degree
kernel has been found, and the currently proved facts do not reduce
\(q=O(\sqrt T)\) to \(o(\sqrt T)\) for fixed \(S\).

`tools/check-hermite-smith-content.py` verifies the exact \(2\times2\)-box
factorizations, the three recorded \(3\times3\)-box ledgers, and the
Fitting-valuation identity on finite weighted graphs.

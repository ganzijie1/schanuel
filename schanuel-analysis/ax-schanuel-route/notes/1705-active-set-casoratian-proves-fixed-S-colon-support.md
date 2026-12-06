# Note 1705. An active-set Casoratian proves fixed-\(S\) colon support

## 1. The theorem

Take the complete economical grid

\[
 \beta_{ij}=i+j\alpha,\qquad0\le i,j<r,
\tag{1.1}
\]

with \(\alpha\) irrational, and the orbit nodes
\(1,b,\ldots,b^{S-1}\), where \(b>0\), \(b\ne1\). Let

\[
 q_0+\cdots+q_{S-1}=N
\tag{1.2}
\]

be an arbitrary positive Ferrers shape. The old matrix is

\[
 A_{(n,t),(i,j)}
 =\beta_{ij}^{\,t}b^{in}\Theta^{jn},
\quad0\le n<S,\quad0\le t<q_n.
\tag{1.3}
\]

Fix the lowest-frequency base \(B_0\), put \(D_0=\det A_{B_0}\), and let
\(G_e^{(a,q_a)}\) append the first new row \((a,q_a)\).

If

\[
 r(r-S+1)>N,
\tag{1.4}
\]

then for every \(\tau\ne0\),

\[
 D_0(\tau)\ne0
 \Longrightarrow
 (G_e^{(a,q_a)}(\tau):e\notin B_0)\ne(0,\ldots,0)
\tag{1.5}
\]

for every node \(a\). If additionally

\[
 r<N-q_0,
\tag{1.6}
\]

then \(D_0(0)=0\), so (1.5) holds for every complex \(\tau\). Consequently

\[
 \boxed{\sqrt{\,((G_e^{(a,q_a)}):D_0)\,}=(1).}
\tag{1.7}
\]

This proves the support/radical part of Note 1703's fixed-chart colon
target for arbitrary fixed \(S\) and arbitrary Ferrers shape in the stated
range. It does not yet compare factor multiplicities.

For fixed \(S,\delta>0\), if

\[
 r^2\ge(1+\delta)N
\tag{1.8}
\]

and \(N-q_0\gg_S N\), then both (1.4) and (1.6) hold for all sufficiently
large \(N\): the losses \((S-1)r=O_S(\sqrt N)\) and \(r=O(\sqrt N)\) are
lower order. This is the project regime.

## 2. Common bordered zeros are a grid identity

Suppose \(D_0(\tau)\ne0\) and all bordered determinants for the edge
\((a,q_a)\) vanish. By Note 1703's row-span criterion, there are
polynomials \(P_n\) such that

\[
 \sum_{n=0}^{S-1}
 b^{in}\tau^{jn}P_n(i+j\alpha)=0
\tag{2.1}
\]

on the full \(r\times r\) grid, where

\[
 \deg P_a=q_a,\quad\operatorname{lc}(P_a)=1,\qquad
 \deg P_n<q_n\quad(n\ne a).
\tag{2.2}
\]

Signs may be absorbed into the \(P_n\). Let

\[
 J=\{n:P_n\ne0\},\qquad s=|J|.
\tag{2.3}
\]

The active set contains \(a\), so \(s\ge1\).

## 3. The active-set Casoratian

Fix a grid point \(z=i+j\alpha\), and put \(x=b^i\tau^j\). Since
\(\tau\ne0\), one has \(x\ne0\). Apply (2.1) at the \(s\) horizontal
shifts \(i+k\), \(0\le k<s\):

\[
 \sum_{n\in J}b^{kn}P_n(z+k)x^n=0.
\tag{3.1}
\]

Thus the nonzero vector \((x^n)_{n\in J}\) lies in the kernel of

\[
 C_J(z)=\bigl(b^{kn}P_n(z+k)\bigr)_{
 0\le k<s,\ n\in J}.
\tag{3.2}
\]

Define the Casoratian

\[
 W_J(z)=\det C_J(z).
\tag{3.3}
\]

It vanishes at

\[
 z=i+j\alpha,\qquad
 0\le i\le r-s,\quad0\le j<r.
\tag{3.4}
\]

These are \(r(r-s+1)\) distinct points.

## 4. Degree and nonzero leading term

Taking the highest term from every column of (3.2) gives

\[
 \operatorname{lc}(W_J)
 =\left(\prod_{n\in J}\operatorname{lc}(P_n)\right)
 \det(b^{kn})_{0\le k<s,\ n\in J}.
\tag{4.1}
\]

The last determinant is a Vandermonde in the distinct positive numbers
\(b^n\), \(n\in J\). Therefore

\[
 W_J\ne0.
\tag{4.2}
\]

Moreover,

\[
 \deg W_J
 \le\sum_{n\in J}\deg P_n
 \le q_a+\sum_{n\in J\setminus\{a\}}(q_n-1)
 \le N-(s-1).
\tag{4.3}
\]

Since \(s\le S\),

\[
 r(r-s+1)\ge r(r-S+1)>N\ge\deg W_J.
\tag{4.4}
\]

Equations (3.4) and (4.4) give more roots than the degree of the nonzero
polynomial \(W_J\), a contradiction. This proves (1.5).

For \(S=2\), \(s=2\), the determinant (3.3) is, up to sign,

\[
 P_a(z+1)P_n(z)-b^{\,n-a}P_a(z)P_n(z+1),
\tag{4.5}
\]

which is exactly the horizontal eliminant of the preliminary \(S=2\)
argument. The Casoratian is its correct general-\(S\) replacement.

## 5. The parameter value \(\tau=0\)

At \(\Theta=0\), every column with \(j>0\) vanishes on every old row block
with \(n>0\). Across all such blocks, only the \(r\) columns with \(j=0\)
can be nonzero. Hence, for any choice of \(N\) base columns,

\[
 \operatorname{rank}A_{B_0}(0)
 \le q_0+r.
\tag{5.1}
\]

If \(r<N-q_0=\sum_{n=1}^{S-1}q_n\), then

\[
 q_0+r<N,
\tag{5.2}
\]

so \(D_0(0)=0\). This proves the all-\(\tau\) statement.

Condition (1.6) is automatic for balanced or mildly unbalanced large jet
blocks. If almost every row lies at node \(0\), it can fail; no unsupported
\(\tau=0\) claim is made in that degenerate shape.

## 6. Why the short Casoratian succeeds

The naive shift annihilator

\[
 \prod_{n\ne a}(E-b^n)^{q_n}
\tag{6.1}
\]

has order \(N-q_a\), far longer than a grid row of length
\(r\asymp\sqrt N\). It cannot be applied.

The active-set Casoratian uses only \(s\le S\) shifts. The unused
\(j\)-coordinate then supplies \(r\) irrational translates, turning
\(O(\sqrt N)\) horizontal positions into \(O(N)\) distinct roots. This is
the exact tensor-grid mechanism requested in Note 1703.

The proof is algebraic over complex \(\tau\); it uses neither positivity
nor selected-place absolute values. It therefore controls polynomial
common-zero support rather than only the real evaluation.

## 7. What remains

The radical statement (1.7) says every irreducible common factor of the
\(G_e\)'s also divides \(D_0\). The one-step colon requires the stronger
valuation inequalities

\[
 \nu_g(\gcd_eG_e)\le\nu_g(D_0).
\tag{7.1}
\]

A confluent, transverse-jet version of the Casoratian, combined with Note
1703's double-border Desnanot--Jacobi identity, is the natural next target.

Even after (7.1), the additive \(B+q^2\log q\) Bezout-height estimate is a
separate problem. Neither that estimate nor the selected-place lemma is
claimed here.

## 8. Checks

tools/check-active-set-casoratian.py verifies the determinant leading term
and degree for many active sets and unbalanced shapes, its reduction to the
\(S=2\) horizontal eliminant, the irrational root count, the
\(\tau=0\) rank bound, and the fixed-\(S\) redundancy threshold. The proof
above, not the finite range, establishes the theorem.

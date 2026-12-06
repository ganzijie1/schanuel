# Note 2056. The third derangement digit has a universal four-feature block

## 1. Purpose

Put

\[
 D_n={!n},\qquad \mu_n(S)=(-1)^n(D_nS-n!).                 \tag{1.1}
\]

Note 2054 showed that the reduction of \(\mu_{mp+r}\) modulo \(p\)
forgets the block index \(m\), while the first correction modulo \(p^2\)
recovers the two block profiles \(m\) and
\(\mathbf 1_{\{m=1\}}\).  This note computes the next digit exactly.
It produces one new quadratic profile and, more importantly, a
parameter-free four-feature determinant equal to \(-6\).

Throughout, \(p\) is an odd prime, \(1\le m<p\), and \(0\le r<p\).

## 2. Lifted first correction and the quadratic correction

Define integral lifted corrections by

\[
 \widehat C_{p,0}=-D_{p-1},\qquad
 \widehat C_{p,r}=D_{r-1}+r\widehat C_{p,r-1}
 \quad(1\le r<p),                                      \tag{2.1}
\]

and write \(C_{p,r}\) for their reductions modulo \(p\).  Put

\[
 K_p=C_{p,p-1}.                                        \tag{2.2}
\]

Define two further sequences in \(\mathbf F_p\) by

\[
 \begin{aligned}
 E_{p,0}&=-K_p,&
 E_{p,r}&=rE_{p,r-1}+C_{p,r-1},\\
 J_{p,0}&=K_p,&
 J_{p,r}&=rJ_{p,r-1}.
 \end{aligned}                                        \tag{2.3}
\]

Thus \(J_{p,r}=r!K_p\).  The exact third-digit expansion is

\[
 \boxed{
 D_{mp+r}\equiv(-1)^m\left(
 D_r+mp\widehat C_{p,r}
 +p^2(m^2E_{p,r}+mJ_{p,r})
 \right)\pmod {p^3}.}                                 \tag{2.4}
\]

For \(r=0\), use

\[
 D_{mp}=mpD_{mp-1}+(-1)^m                              \tag{2.5}
\]

and apply Note 2054's modulo-\(p^2\) formula to
\(mp-1=(m-1)p+(p-1)\).  This gives

\[
 D_{mp}\equiv(-1)^m\left(
 1-mpD_{p-1}-m(m-1)p^2C_{p,p-1}
 \right)\pmod {p^3},                                  \tag{2.6}
\]

which is (2.4) at \(r=0\).  If (2.4) holds at \(r-1\),
the recurrence

\[
 D_{mp+r}=(mp+r)D_{mp+r-1}+(-1)^{m+r}                 \tag{2.7}
\]

shows that the coefficient of \(mp\) obeys (2.1), while the
coefficient of \(p^2\) obeys

\[
 m^2E_{p,r}+mJ_{p,r}
 =r(m^2E_{p,r-1}+mJ_{p,r-1})+m^2C_{p,r-1}.            \tag{2.8}
\]

This proves (2.4) by induction.

## 3. Exact mixed-moment expansion modulo \(p^3\)

Let

\[
 W_p={(p-1)!+1\over p}\pmod p,qquad
 H_r=\sum_{j=1}^r{1\over j}\pmod p.                  \tag{3.1}
\]

The factorial contribution has three cases:

\[
 (mp+r)!\equiv
 \begin{cases}
 -pr!+p^2r!(W_p-H_r)&m=1,\\
 2p^2r!&m=2,\\
 0&m\ge3
 \end{cases}
 \pmod {p^3}.                                         \tag{3.2}
\]

Indeed, the first line follows from

\[
 {(p+r)!\over p}=(p-1)!\prod_{j=1}^r(p+j),            \tag{3.3}
\]

and the second line follows after deleting the two multiples \(p,2p\))
from \((2p+r)!\).

Combining (2.4) and (3.2) yields the polynomial congruence

\[
\boxed{
\begin{aligned}
 \mu_{mp+r}(S)\equiv(-1)^r\bigl\{&
 [D_r+mp\widehat C_{p,r}
 +p^2(m^2E_{p,r}+mJ_{p,r})]S\\
 &-pr!\mathbf1_{\{m=1\}}\\
 &+p^2r![(W_p-H_r)\mathbf1_{\{m=1\}}
               -2\mathbf1_{\{m=2\}}]\bigr\}
 \pmod {p^3}.
\end{aligned}}                                        \tag{3.4}
\]

Thus the third digit adds the quadratic block profile \(m^2\).  The
apparent second-block exception does not add a new feature vector: both
the first- and second-block factorial exceptions multiply the same
feature \(r!\).

## 4. A universal four-feature determinant

The cumulative residue features through the third digit are

\[
                         D_r,\quad C_{p,r},\quad r!,\quad E_{p,r}. \tag{4.1}
\]

Write \(A=C_{p,0}\) and \(K=K_p\).  The recurrences give

\[
\begin{array}{c|rrrr}
r&0&1&3&4\\ \hline
D_r&1&0&2&9\\
C_{p,r}&A&A+1&6A+7&24A+30\\
r!&1&1&6&24\\
E_{p,r}&-K&A-K&11A-6K+5&50A-24K+27.
\end{array}                                            \tag{4.2}
\]

Direct elimination gives

\[
 \boxed{
 \det\begin{pmatrix}
  D_0&D_1&D_3&D_4\\
  C_{p,0}&C_{p,1}&C_{p,3}&C_{p,4}\\
  0!&1!&3!&4!\\
  E_{p,0}&E_{p,1}&E_{p,3}&E_{p,4}
 \end{pmatrix}=-6.}                                   \tag{4.3}
\]

The cancellation of both \(A\) and \(K\) is exact.  Therefore these
four features are linearly independent over \(\mathbf F_p\) for every
prime \(p\ge5\).  Under the hypothetical rationality \(S=a/b\), the
corresponding mixed block remains nonzero for every \(p\nmid ab\), after
the standard digit eliminations and the harmless nonzero powers of \(S\)
are removed.

This is stronger than a numerical finite-prime experiment: the same four
residue columns work for every \(p\ge5\).

## 5. The feature block lifts to an actual mixed-moment minor

The determinant (4.3) is not merely an abstract feature certificate.  It
occurs as the associated graded determinant of one fixed minor of the raw
mixed moments.

To state the integral version, suppose hypothetically that

\[
 S={A\over B},\qquad A,B\in\mathbf Z,\qquad (A,B)=1,  \tag{5.1}
\]

and put

\[
 \nu_n(A,B)=B\mu_n(A/B)=(-1)^n(D_nA-n!B).              \tag{5.2}
\]

For every prime \(p\ge5\), form the fixed \(4\) by \(4\) minor

\[
 \mathcal M_p(A,B)
 =\bigl(\nu_{mp+r}(A,B)\bigr)_
 {m\in\{1,2,3,4\},\ r\in\{0,1,3,4\}}.               \tag{5.3}
\]

Then

\[
 \boxed{
 \det\mathcal M_p(A,B)
 \equiv12p^4A^3B\pmod {p^5}.}                         \tag{5.4}
\]

In particular, if \(p\nmid AB\), then

\[
 v_p(\det\mathcal M_p(A,B))=4,                        \tag{5.5}
\]

so the raw mixed-moment minor is nonzero.

Here is the associated-graded proof.  After the harmless column signs
\((-1)^r\), the four block profiles at valuations \(0,1,1,2\) are

\[
 1,\qquad m,\qquad-\mathbf1_{\{m=1\}},\qquad m^2.     \tag{5.6}
\]

On \(m=1,2,3,4\), their profile determinant is

\[
 \det\begin{pmatrix}
 1&1&-1&1\\
 1&2&0&4\\
 1&3&0&9\\
 1&4&0&16
 \end{pmatrix}=-2.                                    \tag{5.7}
\]

The residue-feature determinant, with rows
\(D_r,C_{p,r},r!,E_{p,r}\), is \(-6\) by (4.3).  The three derangement
features carry \(A\), while the factorial feature carries \(B\).  Hence
the associated determinant is

\[
 (-2)(-6)A^3B=12A^3B.                                 \tag{5.8}
\]

The remaining third-digit terms cannot change (5.8): \(mJ_{p,r}\) has the
already-used profile \(m\) and feature \(r!\); the Wilson/harmonic term has
profile \(\mathbf1_{\{m=1\}}\); and the second-block exception has the
new profile \(\mathbf1_{\{m=2\}}\) but the already-used feature \(r!\).
Each therefore has zero contribution to the top exterior product.  The
valuation sum is \(0+1+1+2=4\), proving (5.4).

This is the first uniform prime-scale nonvanishing statement for a literal
minor of the exact \(e+\pi\) mixed-moment matrix, rather than for a reduced
feature table.

## 6. Exact beta-filter interface: the minor survives but cannot be isolated

Apply Note 1896's Pascal difference to one beta block,

\[
 h'_{r,a}=B(r+b+1,q+a+1).                              \tag{6.1}
\]

For \(R_0=\{0,1,3,4\}\) and the first four filtered columns, the exact
alternant formula gives

\[
 \det H'_{R_0}
 =72\,{b!(b+1)!(b+3)!(b+4)!\prod_{a=0}^3(q+a)!
 \over
 (b+q+4)!(b+q+5)!(b+q+7)!(b+q+8)!}.                  \tag{6.2}
\]

At Catalan scale \(b=7p\) or \(7p+1\), \(q=4p\), and \(p\ge13\), Legendre's
formula gives valuation \(44\) in both numerator and denominator.  Hence
(6.2) is a \(p\)-adic unit.  The raw pivot (5.4) therefore survives as a
nonzero term of order exactly \(p^4\) in the beta-filtered Cauchy--Binet
sum.

It cannot, however, be isolated by the present Pascal columns.  With

\[
 D_n(r)=(r+b+1)_{q+n},                                 \tag{6.3}
\]

their column space is exactly

\[
 \left\{{Q(r)\over D_n(r)}:\deg Q<n\right\}.          \tag{6.4}
\]

A column supported only on four Taylor indices would make \(Q\) vanish at
the other \(L-4\) indices.  In the current scaling \(L=59p\), \(n=48p\),
so \(L-4>n-1\); (6.4) then forces \(Q=0\).  Denominator clearing and a
moving-tail sign mask do not change this support obstruction.

Nor is \(R_0\) the unique lowest-order term.  For
\(R_1=\{0,1,2,3\}\), the feature determinant is

\[
 \det(D_r,C_{p,r},r!,E_{p,r})_{r\in R_1}
 =-(C_{p,0}+2),                                       \tag{6.5}
\]

and the same associated-graded computation gives

\[
 \det\mathcal M_p(A,B;R_1)
 \equiv2(C_{p,0}+2)p^4A^3B\pmod {p^5}.                \tag{6.6}
\]

Its beta alternant has Vandermonde \(12\) and is again a \(p\)-adic unit
for \(p\ge13\).  Thus other terms genuinely compete at the same valuation;
one cannot conclude noncancellation merely from (5.4).

The exact next finite-place target is consequently the compound sum

\[
 \boxed{
 \sum_{|R|=4}
 \left(p^{-4}\det\mathcal M_p(A,B;R)\right)
 \det H'_{R,A}\ne0\pmod p}                            \tag{6.7}
\]

for a specified four-column block \(A\), or an equivalent factorization of
the full residue compound matrix.  Equation (6.7), not another isolated
minor, is the filtered noncancellation gate.  The actual Chebyshev
\(P/D\)-row transform remains a second, independent compound-matrix gate.

## 7. Consequence and remaining gate

The prime-scale module now has the following exact staircase:

\[
 \begin{array}{c|c|c}
 \text{precision}&\text{new block profile}&\text{cumulative features}\\ \hline
 p&m\text{ is lost}&D_r\\
 p^2&m,\ \mathbf1_{\{m=1\}}&D_r,C_{p,r},r!\\
 p^3&m^2,\ \mathbf1_{\{m=2\}}&D_r,C_{p,r},r!,E_{p,r}.
 \end{array}                                           \tag{5.1}
\]

Equation (5.4) supplies a uniform raw four-by-four pivot and (6.2) proves
that its beta weight is a unit.  Equations (6.4)--(6.6) also prove that the
current filter cannot isolate it and that same-order competitors occur.
The remaining finite-place task is therefore the beta-weighted compound
noncancellation (6.7), followed by the actual Chebyshev-row compound map.
Real-place negative core-charged energy and paired-tail content remain
independent gates.

Run

```text
python tools/check-note2056-derangement-p3-blocks.py
```

to verify (2.4), (3.2), (3.4), and the universal determinant (4.3).

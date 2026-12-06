# Note 1521. The reflected parity rescue is not an adjacent Spencer--Rees homotopy

## 1. The local Spencer complex

Fix a Hermite fibre \(s\), a node \(k\), and

\[
 A_m=\mathbf F_p[N]/(N^m),\qquad K=k+N.
\]

On the homogeneous \((x,y)\)-degree-\(s\) block, the two original leaf
operators of Note 1496 are

\[
 D_1=s-K=s-k-N=:Y,\qquad D_2=K=k+N=:X,\qquad X+Y=s.       \tag{1.1}
\]

Their cochain Koszul--Spencer complex is

\[
 A_m\mathop{\longrightarrow}^{d_0}A_m^2
 \mathop{\longrightarrow}^{d_1}A_m,
 \quad
 d_0=\binom YX,
 \quad d_1=(-X\ \ Y).                                  \tag{1.2}
\]

Let \(c\) be contraction with the vector \((1,1)\).  In degrees \(1\) and
\(2\), respectively,

\[
 c_1=(1\ \ 1),\qquad c_2=\binom{-1}{1}.
\]

Direct matrix multiplication gives the exact Cartan identity

\[
                         dc+cd=(X+Y)I=sI.               \tag{1.3}
\]

Consequently, if \(s\ne0\pmod p\), multiplication by any \(h\in A_m\)
is null-homotopic:

\[
 H_h={h\over s}c,
 \qquad dH_h+H_hd=hI.                                  \tag{1.4}
\]

In particular, for

\[
 f_r=L^-Q^{r-1},\qquad g_r=L^+Q^r,qquad Q=-N,           \tag{1.5}
\]

the two multiplication chain maps are abstractly homotopic, with

\[
 H_{f_r-g_r}={f_r-g_r\over s}c.                         \tag{1.6}
\]

This is the strongest true chain identity supplied by the original
\(D_1,D_2\).  It uses only the Bezout identity \(D_1+D_2=s\).  Reflection
swaps \(X,Y\), fixes \(c\), and both \(f_r,g_r\) have character
\((-1)^r\), so (1.6) is reflection-equivariant.

## 2. Why (1.6) is not an adjacent Rees move

Give \(A_m\) its Hermite/Rees filtration

\[
                         F^qA_m=N^qA_m.                 \tag{2.1}
\]

The matrices \(d_0,d_1\) preserve this filtration.  For every noncentral
fibre \(s\ne0\), the reflected logarithms satisfy

\[
 \begin{array}{c|cc}
 &v_N(L^-)&v_N(L^+)\\ \hline
 0<k<s&1&2\\
 k=0\text{ or }s&1&1.
 \end{array}                                           \tag{2.2}
\]

The first entry follows from \([N]L_k=1\) at every nonzero node.  At an
interior node the linear terms of \(L_k(N)\) and \(L_{s-k}(-N)\) cancel in
the sum; at a boundary node one of the two logarithms is zero.
Therefore

\[
 v_N(f_r)=r,qquad
 v_N(g_r)\ge r+1                                      \tag{2.3}
\]

(and the second valuation is at least \(r+2\) at an interior node).
In particular

\[
          f_r-g_r\in F^r\setminus F^{r+1}.             \tag{2.4}
\]

If an adjacent-depth homotopy \(H\) were supported in \(F^{r+1}\), then
filtration preservation of \(d\) would imply

\[
                    dH+Hd\in F^{r+1}.                  \tag{2.5}
\]

This contradicts (2.4).  The explicit homotopy (1.6) accordingly has
valuation exactly \(r\): it cancels the direct symbol on the same Rees
page by the degree-zero unit \(s=D_1+D_2\).  It does not transfer that
symbol to the next \(Q\)-level and cannot supply the unit superdiagonal
required in Note 1508.

Thus local Spencer acyclicity and an adjacent Rees extension are different
statements.  The former is automatic off \(s=0\); the latter fails for the
proposed pair.

## 3. The endpoint used in Note 1518 is shifted out by \(Q^r\)

There is a second, independent defect.  Note 1518 proves complementarity
of

\[
 [N^{m-1}]L^-,\qquad [N^{m-1}]L^+.                    \tag{3.1}
\]

But the actual rescued row in (1.5) has endpoint

\[
 [N^{m-1}](L^+Q^r)
   =(-1)^r[N^{m-1-r}]L^+,                              \tag{3.2}
\]

not \([N^{m-1}]L^+\).  The nonzero coefficient furnished by (3.1) is
moved to degree \(m-1+r\) and is zero in \(A_m\).  Hence Proposition 2.1
of Note 1518 is a correct statement about the two unshifted parity
projections, but it does not prove nonvanishing of the two candidates
(1.5).

The smallest counterexample inside the intended large-prime window is

\[
 D=8,\quad p=11,\quad s=6,\quad k=3,\quad m=3,\quad r=1. \tag{3.3}
\]

Here the node is reflection-fixed and

\[
 L_3(N)=N-{N^2\over6},\qquad
 L_3(-N)=-N-{N^2\over6}.
\]

Thus

\[
 L^-=2N,\qquad L^+=-{N^2\over3},\qquad
 f_1=2N\ne0,\qquad g_1=L^+(-N)=0\quad\text{in }A_3.   \tag{3.4}
\]

The even endpoint \(-1/3\) is a unit before the extra \(Q\)-step and is
annihilated by that step.  Since for \(D=8\) the cutoff is
\(T=\tau_8-(\lceil8^{2/3}\rceil+1)=20\), the prime \(p=11\) satisfies
\(D<p<T\); this is not an irrelevant small-degree exception.

## 4. Consequence

The proposed one-step parity rescue cannot be inserted into the global
Ferrers matching as presently stated.  What remains valid is:

1. the two unshifted parity endpoints are complementary off \(s=0\);
2. the two candidate multiplication maps are abstractly, and
   reflection-equivariantly, homotopic by (1.6);
3. that homotopy is a same-level contraction, not an adjacent filtered
   extension; and
4. the extra \(Q\)-step can annihilate exactly the endpoint intended to
   rescue the row.

A viable replacement must change at least one ingredient: use a larger
target block before truncation, supply a genuine connecting morphism that
lowers the target index while multiplying by \(Q\), or construct the
adjacent extension globally before Hermite localization.  None of these
is provided by the original (D_1,D_2) differential alone.

`tools/check-reflected-rescue-spencer-no-go.py` verifies the Cartan chain
identity, the filtration valuations, the shifted endpoint formula, and
the explicit admissible counterexample (3.3)--(3.4).

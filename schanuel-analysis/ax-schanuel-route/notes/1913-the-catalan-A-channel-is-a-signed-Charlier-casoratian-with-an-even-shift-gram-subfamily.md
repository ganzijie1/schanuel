# Note 1913. The Catalan \(A\)-channel is a signed Charlier Casoratian with an even-shift Gram subfamily

## 1. Exact Chebyshev reduction

Fix

\[
 C\ge g+1,\qquad h\ge0,
\]

and put

\[
 P_d(t)=(1-t)^ht^{C-1}T_d(1/t),\qquad 0\le d\le g,
\]

\[
 R_d(t)=(1-t)^ht^{C-1-d}.
\]

The \(T_d\)-expansion is triangular from \(P_d\) to
\((R_d,R_{d-2},\ldots)\).  Its diagonal is \(1\) at \(d=0,1\), and
\(2^{d-1}\) for \(d\ge2\).  Therefore

\[
 \det\bigl(A(P_dt^{m_j})\bigr)_{0\le d,j\le g}
 =2^{\binom g2}
 \det\bigl(A(R_dt^{m_j})\bigr)_{0\le d,j\le g}.         \tag{1.1}
\]

Write \(!n\) for the derangement number and define

\[
 G_h(n)=\sum_{\ell=0}^h\binom h\ell !(n+\ell)
       =\int_0^\infty x^h(x-1)^ne^{-x}\,dx.             \tag{1.2}
\]

Since

\[
 A(t^mR_d)=(-1)^{m+C-1-d}G_h(m+C-1-d),
\]

row reversal, with

\[
 a=C-1-g,
\]

gives the exact Casoratian formula

\[
 \boxed{
 \det\bigl(A(P_dt^{m_j})\bigr)
 =(-1)^{\sum_jm_j+(g+1)(C-1)}
 2^{\binom g2}
 \det\bigl(G_h(a+k+m_j)\bigr)_{0\le k,j\le g}.}         \tag{1.3}
\]

Every entry \(G_h(n)\) is divisible by \(h!\).  Thus every \(A\)-minor has
the unconditional divisor

\[
 2^{\binom g2}(h!)^{g+1}.                              \tag{1.4}
\]

## 2. Constant sign fails

The Casoratian in (1.3) is not totally positive.  The smallest sign
counterexample is

\[
 g=1,\quad h=0,\quad C=2,\quad a=0.
\]

For Taylor sets \((0,1)\) and \((1,2)\), respectively,

\[
 \det(G_0(k+m_j))=1,\qquad
 \det(G_0(k+m_j+1))=-1.                                \tag{2.1}
\]

The failure is not confined to \(h=0\).  For

\[
 g=2,\quad h=1,\quad C=3,\quad a=0,
\]

the consecutive sets \((0,1,2)\) and \((1,2,3)\) give

\[
 24,\qquad -24.                                        \tag{2.2}
\]

Thus neither ordinary total positivity nor a fixed sorting sign can prove
all Ferrers minors nonzero.

The normalized sequence is a negative-parameter Charlier specialization.
With the normalization

\[
 \sum_{n\ge0}c_n^a(x)z^n=e^{-az}(1+z)^x,
\]

one has

\[
 \frac{G_h(n)}{h!\,n!}=(-1)^n c_n^{-1}(-h-1).           \tag{2.3}
\]

The parameter is \(a=-1\).  Positivity or admissibility theorems requiring
\(a>0\) therefore do not apply.

## 3. A fully proved consecutive Ferrers subfamily

Now take consecutive Taylor indices

\[
 m_j=b+j,\qquad 0\le j\le g,
\]

and put

\[
 q=a+b=C-1-g+b.
\]

The reduced Casoratian is the Hankel determinant

\[
 H_{g,h}(q)=\det\bigl(G_h(q+i+j)\bigr)_{0\le i,j\le g}. \tag{3.1}
\]

It is the Gram determinant of \(1,u,\ldots,u^g\) for

\[
 u=x-1,\qquad d\nu_q=u^q x^he^{-x}\,dx,\quad x\in[0,\infty).
\]

If \(q\) is even, \(d\nu_q\) is a positive measure with infinite support.
Consequently

\[
 \boxed{q\ {\rm even}\quad\Longrightarrow\quad
 H_{g,h}(q)>0.}                                        \tag{3.2}
\]

This supplies an all-order nonvanishing and sign theorem for an actual
Ferrers subfamily.

There is also an exact integral divisor.  Let

\[
 p_r(u)=(-1)^rr!L_r^{(h)}(u+1).
\]

These are monic integral polynomials, and

\[
 \int_0^\infty p_r(u)p_s(u)x^he^{-x}\,dx
 =\delta_{rs}\,r!(h+r)!.                               \tag{3.3}
\]

Multiplication by \(u\) has an integral tridiagonal matrix in this monic
Laguerre basis.  Hence

\[
 \int p_r(u)u^qp_s(u)x^he^{-x}\,dx
 =r!(h+r)!\,M^{(q)}_{rs},\qquad M^{(q)}_{rs}\in\mathbf Z.
\]

The monomial-to-\(p_r\) change is integral unitriangular.  Therefore, for
every \(q\ge0\),

\[
 \boxed{\prod_{r=0}^g r!(h+r)!\mid H_{g,h}(q).}         \tag{3.4}
\]

At \(q=0\), equality holds:

\[
 H_{g,h}(0)=\prod_{r=0}^g r!(h+r)!.                    \tag{3.5}
\]

Combining (1.3), (3.2) and (3.4), consecutive features with even \(q\)
satisfy

\[
 \boxed{
 v_2\det\bigl(A(P_dt^{b+j})\bigr)
 \ge\binom g2+
 \sum_{r=0}^g\bigl(v_2(r!)+v_2((h+r)!)\bigr).}          \tag{3.6}
\]

## 4. Positive factorial main term and the small negative tail

There is an exact decomposition sharper than the crude estimate
\(!n=n!/e+O(1)\).  Define

\[
 F_h(n)=\sum_{\ell=0}^h\binom h\ell(n+\ell)!.
\]

Then

\[
 \boxed{
 G_h(n)=e^{-1}F_h(n)+(-1)^nE_h(n),\qquad
 E_h(n)=\int_0^1e^{-t}t^h(1-t)^n\,dt.}                 \tag{4.1}
\]

In particular,

\[
 0<E_h(n)\le B(h+1,n+1)=\frac{h!\,n!}{(n+h+1)!}.       \tag{4.2}
\]

The matrix \(F_h(a+k+m_j)\) is a Stieltjes moment minor and is strictly
positive for arbitrary increasing \(m_j\); its exact alternant is a
factorial-Schur/Ferrers determinant.  Formula (4.1) shows that the only
obstruction is the factorially small, relative to the positive main term,
compact negative interval
\(u\in[-1,0]\).  For the actual Catalan parameters \(a\) is large, so this
is the correct route to an eventual arbitrary-Ferrers theorem.  A uniform
cofactor bound strong enough to prevent cancellation for every index set
has not yet been proved.

More intrinsically, let \(N=g+1\), and let \(\lambda\) be the partition
defined by the increasing exponent set \(m_0<\cdots<m_g\).  Andreief gives,
up to the explicit positive alternant-order constant,

\[
 \det\bigl(G_h(a+k+m_j)\bigr)
 =\frac1{N!}\int_{[-1,\infty)^N}
 \Delta(u)^2s_\lambda(u)
 \prod_{i=1}^Nu_i^a(1+u_i)^he^{-(1+u_i)}\,du_i.        \tag{4.3}
\]

The chamber \(u_i>0\) is strictly positive.  If \(q\) variables lie in
\([-1,0]\), write them as \(-v_i\).  Since Schur polynomials have
nonnegative monomial coefficients,

\[
 |s_\lambda(u)|\le s_\lambda(|u|),
\]

while every negative variable pays the beta weight

\[
 \int_0^1v^a(1-v)^h\,dv=B(a+1,h+1)
\]

instead of a positive-side gamma scale.  Cross-Vandermonde factors add at
most \(2g\) powers per negative variable.  Thus the sharp next lemma is a
sum-over-chambers estimate showing that all \(q\ge1\) chambers have total
absolute value smaller than the \(q=0\) chamber once \(a\) dominates \(g\).
In the intended Catalan scaling \(a=L-1\) is much larger than the row
width, so this route uses the actual support rather than an arbitrary beta
block.

## 5. Zero audit and the exact remaining gap

Exact enumeration found no zero Casoratian in the window

\[
 1\le g\le4,\quad 0\le h\le4,\quad 0\le a\le3,\quad
 \{m_0<\cdots<m_g\}\subset\{0,\ldots,10\}.              \tag{5.1}
\]

This is evidence only.  Sign changes (2.1)--(2.2) show that discreteness of
the indices can jump across zero without ever attaining it.

Thus the \(A\)-channel ledger is now:

1. exact Chebyshev and Charlier reduction in all orders;
2. a universal \(2^{\binom g2}(h!)^{g+1}\) divisor;
3. full nonvanishing and the stronger Laguerre divisor for consecutive
   features with even total shift;
4. no finite zero found for arbitrary Ferrers features;
5. arbitrary-Ferrers nonvanishing remains open because the Charlier
   parameter is negative and constant sign is false.

Run

    python tools/check-note1913-catalan-A-channel.py

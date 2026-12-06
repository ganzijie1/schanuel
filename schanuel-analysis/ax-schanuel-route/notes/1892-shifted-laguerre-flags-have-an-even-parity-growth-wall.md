# Note 1892. Fixed-overlap Laguerre flags reduce to a fixed spectral pencil

## 1. The genuine Laguerre double flag

Write

\[
 B(P)=Q_P(0),\qquad A(P)=Q_P(1),\qquad
 \Lambda_s(P)=sA(P)-B(P),                                \tag{1.1}
\]

and use the monic integral Laguerre polynomials

\[
 \ell_j(x)=j!L_j(-x),\qquad
 B(\ell_i\ell_j)=(j!)^2\delta_{ij}.                      \tag{1.2}
\]

Fix

\[
 I=\{0,\ldots,n-1\},\qquad
 J=\{q,\ldots,q+n-1\}.                                   \tag{1.3}
\]

When \(0\le q<n\), their overlap is

\[
 O=I\cap J=\{q,\ldots,n-1\},\qquad r=|O|=n-q.            \tag{1.4}
\]

This is different from the monomial subspace \(x^q\mathbf Q[x]_{<n}\).
The lower terms of \(\ell_{q+k}\) fill the degree gap and are essential;
Note 1891 is the case \(r=1\).

Define

\[
 \mathcal D_{n,q}(s)
 =\det\bigl(\Lambda_s(\ell_i\ell_j)\bigr)_
       {\,i\in I,\ j\in J}.                              \tag{1.5}
\]

## 2. Andreief and the Laguerre--Schur insertion

At \(s=e+\pi\), Note 1890 represents \(\Lambda_s\) by a positive measure
\(\mu\).  Since the first Laguerre flag is monic consecutive,

\[
 \det(\ell_i(x_a))_{i\in I,a}=\Delta(x).                 \tag{2.1}
\]

The second alternant has the form

\[
 \det(\ell_{q+k}(x_a))_{k,a}
 =\Delta(x)\,\mathcal S_{n,q}(x),                        \tag{2.2}
\]

where \(\mathcal S_{n,q}\) is a symmetric integral polynomial whose top
Schur term is \(s_{(q^n)}=\prod_a x_a^q\).  Andreief gives

\[
 \boxed{
 \mathcal D_{n,q}(e+\pi)
 ={1\over n!}\int_{\mathbf R^n}
       \Delta(x)^2\mathcal S_{n,q}(x)
       \prod_{a=1}^n d\mu(x_a).}                         \tag{2.3}
\]

Unlike the divisible monomial flag, \(\mathcal S_{n,q}\) is not generally
of one sign.  Positivity alone therefore proves neither the sign nor a
lower bound.  The useful structure comes instead from the finite overlap.

## 3. Translation matrix and endpoint blocks

Let

\[
 \ell_i(x+1)=\sum_{a=0}^i C_{ia}\ell_a(x),\qquad
 C_{ia}={i!\over a!}L_{i-a}^{(-1)}(-1).                  \tag{3.1}
\]

Put \(D=\operatorname {diag}((a!)^2)_{a\ge0}\).  Translation of the
\(B\)-measure gives

\[
 A(\ell_i\ell_j)=(CDC^t)_{ij}.                           \tag{3.2}
\]

Let \(K_0=\{0,\ldots,n-1\}\).  Because \(C\) is lower unitriangular, rows
in \(I\) use only columns in \(K_0\), and hence

\[
 A_{I,J}=C_{I,K_0}D_{K_0}C_{J,K_0}^t.                   \tag{3.3}
\]

Therefore

\[
 \boxed{
 \det A_{I,J}=F_n\alpha_{n,q},\qquad
 F_n=\prod_{a=0}^{n-1}(a!)^2,\qquad
 \alpha_{n,q}=\det C_{J,K_0}\in\mathbf Z.}               \tag{3.4}
\]

The contiguous Laguerre connection minor \(\alpha_{n,q}\) is nonzero.
This follows either from strict sign regularity of the Laguerre translation
matrix or directly from its nonintersecting-path minor.  In particular,

\[
                         |\det A_{I,J}|\ge F_n.           \tag{3.5}
\]

At the other endpoint,

\[
 B_{I,J}=\bigl((i!)^2\delta_{ij}\bigr)_{i\in I,j\in J},
 \qquad \operatorname {rank}B_{I,J}=r.                  \tag{3.6}
\]

Thus the overlap, not the ambient determinant size, is the exact rank of
the subtractive endpoint.

## 4. Exact fixed-rank determinant lemma

Let \(X\) and \(Y\) be the row and column selector matrices for the common
indices \(O\), and let

\[
 D_O=\operatorname {diag}((a!)^2)_{a\in O}.
\]

Then

\[
 B_{I,J}=XD_OY^t.                                        \tag{4.1}
\]

Assuming \(A_{I,J}\) is ordered as in (1.3), define the explicit rational
overlap matrix

\[
 K_{n,r}=D_OY^tA_{I,J}^{-1}X\in M_r(\mathbf Q).          \tag{4.2}
\]

The matrix determinant lemma gives the exact all-order identity

\[
 \boxed{
 \mathcal D_{n,n-r}(s)
 =s^{\,n-r}\det(A_{I,J})\det(sI_r-K_{n,r}).}             \tag{4.3}
\]

For \(q\ge n\), the overlap is zero and (4.3) reduces to
\(\mathcal D_{n,q}(s)=s^n\det A_{I,J}\).

Equation (4.3) is the requested finite-rank representation.  It is stronger
than expanding an \(n\)-fold Andreief integral: for fixed overlap \(r\), all
possible cancellation is carried by one \(r\times r\) rational pencil.

## 5. Sign and roots

Formula (4.3) gives the exact sign:

\[
 \operatorname {sgn}\mathcal D_{n,n-r}(s)
 =\operatorname {sgn}(\alpha_{n,n-r})
  \operatorname {sgn}\det(sI_r-K_{n,r})\quad(s>0).       \tag{5.1}
\]

There is no general positivity argument for the second factor because
\(A_{I,J}\) is a cross Gram block, not a principal Gram matrix.  In
particular \(K_{n,r}\) need not be symmetric, and the principal-pencil
root theorem from Note 1889 does not automatically apply.

Exact finite computation finds all roots below \(e+\pi\) for
\(r\le4\) and the audited small orders, with roots rapidly clustering near
\(e\).  This is evidence, not an all-order spectral theorem.  Some small
cross pencils already have roots above \(e\), so the stronger claim that
all roots lie in \((0,e)\) is false outside the principal case.

For \(r=1\), (4.3) is linear after removing \(s^{n-1}\).  Note 1891 evaluates
it by a Bessel-polynomial recurrence and proves directly that its value at
\(s=e+\pi\) grows factorially.  Thus the minimal overlap is completely
ruled out.

## 6. The exact fixed-overlap growth gate

For fixed \(r\), equations (3.4) and (4.3) imply

\[
 |\mathcal D_{n,n-r}(e+\pi)|
 \ge (e+\pi)^{n-r}F_n
     \left|\det((e+\pi)I_r-K_{n,r})\right|.               \tag{6.1}
\]

Since

\[
 \log F_n=n^2\log n-\frac32n^2+O(n\log n),               \tag{6.2}
\]

the desired upper bound
\(\log|\mathcal D_{n,n-r}|\le-cn^2+o(n^2)\) can hold only if

\[
 \boxed{
 \log\left|\det((e+\pi)I_r-K_{n,r})\right|
 \le-n^2\log n+O(n^2).}                                  \tag{6.3}
\]

For fixed \(r\), (6.3) means that at least one eigenvalue of the rational
matrix \(K_{n,r}\) must approach \(e+\pi\) on the same extreme scale, unless
other eigenvalue factors grow enough to make the required approach even
stronger.

Thus fixed overlap does not itself produce Vandermonde decay.  It converts
the proposed determinant proof into a fixed-degree rational spectral
approximation to \(e+\pi\).  For \(r=1\) the approximation is explicitly
too poor by Note 1891.  For \(r\ge2\), proving that (6.3) is impossible is
essentially a new quantitative approximation theorem for \(e+\pi\), while
proving it true would already supply the missing analytic smallness.

## 7. Rectangular monomial subflag

If one additionally imposes \(\psi_k\in x^q\mathbf Z[x]\), the insertion in
(2.3) becomes exactly \(\prod x_a^q\).  For even \(q\), it is nonnegative,
and the translated Laguerre component gives

\[
 D_{n,q}(\mu)\ge\pi^n\prod_{j<n}(j!)^2.                  \tag{7.1}
\]

This stricter subflag is therefore an unconditional growth no-go on every
even-\(q\) subsequence.  It does not cover the genuine Laguerre flag because
\(\ell_{q+k}\) has nonzero terms below degree \(q\).

## 8. Verdict

The general fixed-overlap Laguerre double flag has an exact answer up to one
fixed-dimensional spectral factor:

\[
 \mathcal D_{n,n-r}(s)
 =s^{n-r}F_n\alpha_{n,n-r}\det(sI_r-K_{n,r}).
\]

The factorial term is unavoidable and \(\alpha_{n,n-r}\) is a nonzero
integer.  Hence:

1. \(r=0\) is immediate growth;
2. \(r=1\) is factorial growth by Note 1891;
3. every fixed \(r\ge2\) can decay only through the extreme spectral
   approximation (6.3).

No such approximation is currently proved.  The result is therefore a
strict no-go for rank zero and one, and an exact necessary condition for all
higher fixed overlaps.  Increasing the overlap with \(n\), rather than
holding it fixed, is the remaining way to recover a genuinely
high-dimensional cancellation mechanism.

Run

    python tools/check-note1892-shifted-laguerre-flags.py

The checker verifies the translation Gram factorization, endpoint rank,
integer contiguous minors, the fixed-rank determinant identity, the
rank-one specialization, finite root evidence, and factorial scaling.  It
does not prove the all-order spectral separation in (6.3) or irrationality
of \(e+\pi\).

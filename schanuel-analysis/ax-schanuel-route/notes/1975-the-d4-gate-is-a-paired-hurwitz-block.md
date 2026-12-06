# Note 1975. The d=4 gate is a paired Hurwitz block

## 1. The quartic pencil

Keep the adjacent family of Note 1974 and fix (n,x).  Put
\[
 A=M_x,\qquad B=M_{x-1},\qquad
 P(t)=(-1)^2\det(A+tB)=\sum_{j=0}^4 C_jt^j.        \tag{1.1}
\]
The coefficients are the mixed discriminants of (A) and (B).  Explicitly,
\[
 C_j=\sum_{\substack{|I|=|J|=j}}
 (-1)^{\sum I+\sum J}\det B[I,J]\det A[I^c,J^c]. \tag{1.2}
\]
Thus proving (C_j>0) is exactly the fixed-(x) adjacent-mixture problem
for (d=4).  The stronger coefficient experiment of Note 1974 asserts
positivity before specializing (u).

## 2. The exact Hurwitz minors

For the ascending quartic in (1.1), the first nontrivial Hurwitz minors
are
\[
 \boxed{\mathfrak H_2=C_3C_2-C_4C_1,}              \tag{2.1}
\]
\[
 \boxed{\mathfrak H_3=
 C_3C_2C_1-C_4C_1^2-C_3^2C_0.}                    \tag{2.2}
\]
These follow by taking the leading minors of
\[
 \begin{pmatrix}
 C_3&C_1&0&0\\ C_4&C_2&C_0&0\\
 0&C_3&C_1&0\\0&C_4&C_2&C_0
 \end{pmatrix}.                                  \tag{2.3}
\]

After normalizing by (C_0), let (r_1,\ldots,r_4) be the eigenvalues of
(I-J_4/x), so that (C_j/C_0=e_j(r)).  Equations (2.1)--(2.2) are the
Schur polynomials
\[
 {\mathfrak H_2\over C_0^2}=s_{(2,2,1)}(r),\qquad
 {\mathfrak H_3\over C_0^3}=s_{(3,2,1)}(r).       \tag{2.4}
\]
This is the exact compound content hidden by the scalar Jacobi approach.

## 3. A rigorous positive two-block certificate

Suppose a real paired factorization exists:
\[
 {P(t)\over C_0}=(1+pt+qt^2)(1+rt+st^2),
 \qquad p,q,r,s>0.                                \tag{3.1}
\]
Then direct elimination gives
\[
 {\mathfrak H_2\over C_0^2}
 =p^2rs+pqr^2+ps^2+q^2r>0,                        \tag{3.2}
\]
and
\[
 {\mathfrak H_3\over C_0^3}
 =pr\{(q-s)^2+p^2s+pr(q+s)+qr^2\}>0.             \tag{3.3}
\]
Every coefficient (C_j) is also positive.  Therefore (3.1) is a complete
(d=4) block certificate: it simultaneously proves the adjacent-mixture
sign and the strict left-half-plane bound of Note 1974.  For two complex
conjugate zero pairs, (p,q) and (r,s) are precisely the real trace and
norm data of the two pairs.

This is a strict theorem, but existence of (3.1) for the target pencil is
not yet proved.  It is the correct (2\times2) replacement for the false
scalar conditions (\beta_j<0,\alpha_j<x).

There is strong exact evidence at the level needed for a uniform proof.
Keeping every (C_j) as a polynomial in (u), direct integer arithmetic
finds that every nonzero coefficient of both
(\mathfrak H_2(u)) and (\mathfrak H_3(u)) is strictly positive for
(4\le n\le30).  This is stronger than checking their numerical values at
sample parameters, but it remains finite evidence rather than an all-(n)
proof.

## 4. Desnanot--Jacobi exposes what d=2 does not control

For the mixture moments (m_j(t)=\mu_j(x)+t\mu_j(x-1)), define shifted
Hankel determinants
\[
 D_q^{(r)}(t)=\det(m_{i+j+r}(t))_{0\le i,j<q}.     \tag{4.1}
\]
Desnanot--Jacobi gives the exact identity
\[
 \boxed{
 D_4^{(0)}D_2^{(2)}
 =D_3^{(0)}D_3^{(2)}-(D_3^{(1)})^2.}              \tag{4.2}
\]
The proved reverse-Turan theorem controls (-D_2^{(0)}).  Even if it is
applied after a harmless monomial shift, (4.2) still requires the sign of
the three third-order quantities on its right.  Hence the ordinary
(d=2) inequality alone does not determine (D_4^{(0)}); the missing datum
is exactly a paired three-level or block-Schur inequality.

Partitioning the (4\times4) pencil into consecutive (2\times2) blocks
gives the equivalent Schur formula
\[
 \det K(t)=\det E(t)\,
 \det\{G(t)-F(t)^TE(t)^{-1}F(t)\}.                \tag{4.3}
\]
The first factor is the reverse-Turan block.  The second is not another
independent reverse-Turan determinant: it contains the cross block (F)
and is the precise unresolved transfer term.  A proof that the two
normalized block factors have positive trace and determinant data would
produce (3.1).

## 5. Two boundaries that prevent overclaiming

First, positivity of all (C_j) does not imply the Hurwitz minors.  The
quartic
\[
 1+t+t^2+t^3+100t^4
\]
has positive coefficients but (\mathfrak H_2=-99).  Thus the extensive
coefficient evidence of Note 1974 is not itself a proof of the spectral
half-plane statement.

Second, (4.2) shows why the known (d=2) proof cannot simply be iterated:
the third-order shifted minors and the cross-block Schur term are new.
The minimal all-(n) target is now exact: establish (3.1), or equivalently
prove (\mathfrak H_2,\mathfrak H_3>0), for the target moment pencil using
a paired block transfer.  No scalar Jacobi sign assumption is used.

Run

    python tools/check-note1975-block-hurwitz.py

# Note 2053. The raw mixed pencil is a unipotent Toeplitz--Gram characteristic polynomial

## 1. Purpose

For the exact mixed functional

\[
 \Lambda_S(P)=S A(P)-B(P),\qquad
 A(P)={1\over e}\int_{-\infty}^{1}P(x)e^x\,dx,
 \quad B(P)=\int_{-\infty}^{0}P(x)e^x\,dx,
\]

the raw Hankel determinant is

\[
 \Delta_N(S)=\det\bigl(SA(x^{i+j})-B(x^{i+j})\bigr)_{0\le i,j<N}.
\]

Notes 1889 and 2038 found experimentally that

\[
 \operatorname {cont}\Delta_N=
 \prod_{j=0}^{N-1}\left(\left\lfloor {j\over2}\right\rfloor!\right)^2.
 \tag{1.1}
\]

This note gives an exact all-order reduction of that content problem to one
unipotent Toeplitz matrix.  It also proves the divisibility direction in
(1.1) in every order.  Exact equality remains open, but all Laguerre moments
and both endpoints disappear from that remaining primitive-content problem.

## 2. Laguerre translation

Put

\[
 \ell_j(x)=j!L_j(-x),\qquad
 R_N=\operatorname {diag}(0!,1!,\ldots,(N-1)!),
 \quad D_N=R_N^2.
\]

The monic integral Laguerre basis is orthogonal for \(B\), so its Gram
matrix is exactly

\[
                       [B]_{\ell}=D_N.                 \tag{2.1}
\]

Write

\[
 E(z)=\exp\!\left({z\over1-z}\right)=\sum_{r\ge0}e_rz^r
\]

and let \(E_N=(e_{j-i})_{0\le i,j<N}\), with \(e_r=0\) for \(r<0\).
The Laguerre generating function gives

\[
 \sum_{j\ge0}{\ell_j(x+1)\over j!}z^j
 =E(z)\sum_{i\ge0}{\ell_i(x)\over i!}z^i.
\]

Consequently the translation matrix \(U_N\), defined by

\[
                 \ell_j(x+1)=\sum_{i\le j}(U_N)_{ij}\ell_i(x),
\]

satisfies the exact factorization

\[
 \boxed{(U_N)_{ij}={j!\over i!}e_{j-i},\qquad
        U_N=R_N^{-1}E_NR_N.}                          \tag{2.2}
\]

Although the \(e_r\) are rational, \(r!e_r\) is integral.  Explicitly,

\[
 e_r=\sum_{m_1+2m_2+\cdots=r}{1\over m_1!m_2!\cdots}. \tag{2.3}
\]

## 3. Exact Toeplitz--Gram reduction

After \(x=y+1\), the functional \(A\) is the \(B\)-inner product of the
translated polynomials.  Therefore

\[
 [A]_{\ell}=U_N^tD_NU_N
              =R_NE_N^tE_NR_N.                       \tag{3.1}
\]

Together with (2.1), this yields

\[
\begin{aligned}
 \Delta_N(S)
 &=\det\bigl(SR_NE_N^tE_NR_N-R_N^2\bigr)\\
 &=\det(R_N)^2\det\bigl(SE_N^tE_N-I_N\bigr).
\end{aligned}
\]

Thus, with

\[
                  \mathcal F_N=\prod_{j=0}^{N-1}(j!)^2,
\]

we have the all-order identity

\[
 \boxed{\Delta_N(S)=\mathcal F_N
       \det\bigl(SE_N^tE_N-I_N\bigr).}                \tag{3.2}
\]

This explains at once why the two endpoint coefficients are
\((-1)^N\mathcal F_N\) and \(\mathcal F_N\), while intermediate
coefficients can have much smaller common content: all their denominators
are concentrated in the finite Toeplitz section \(E_N\).

## 4. A coefficientwise sum of squares

Let

\[
 \chi_N(S)=\det(SE_N^tE_N-I_N)=\sum_{k=0}^{N}q_{N,k}S^k.
\]

Principal-minor expansion followed by Cauchy--Binet gives the exact identity

\[
 \boxed{
 q_{N,k}=(-1)^{N-k}
 \sum_{\substack{I,J\subset\{0,\ldots,N-1\}\\|I|=|J|=k}}
             \det(E_{I,J})^2.}                         \tag{4.1}
\]

There is no cancellation over the real numbers inside the absolute
coefficient.  More importantly, (2.2) gives

\[
 \det(E_{I,J})
 ={ \prod_{i\in I}i!\over \prod_{j\in J}j!}\det(U_{I,J}),
 \qquad \det(U_{I,J})\in\mathbf Z.                     \tag{4.2}
\]

Put

\[
                 c_N=\prod_{r=0}^{N-1}
                 \left(\left\lfloor {r\over2}\right\rfloor!\right)^2.
\]

For a prime \(p\), write \(w_r=v_p(r!)\) and
\(W(m)=\sum_{r=0}^{m-1}w_r\).  Every nonzero summand in (4.1), after
multiplication by \(\mathcal F_N\), has valuation at least

\[
 2\bigl(W(k)+W(N-k)\bigr).                             \tag{4.3}
\]

Indeed, among two \(k\)-element subsets, the numerator factorial valuation
in (4.2) is bounded below by \(W(k)\), while the denominator valuation is
bounded above by \(W(N)-W(N-k)\).  Since the increments \(w_r\) are
nondecreasing, \(W(k)+W(N-k)\) is minimized when the two arguments are as
equal as possible.  At that balanced split its value is

\[
 W(\lfloor N/2\rfloor)+W(\lceil N/2\rceil)
 =\sum_{r=0}^{N-1}v_p\!\left(\left\lfloor {r\over2}\right\rfloor!\right).
 \tag{4.4}
\]

Equations (4.1)--(4.4) prove the all-order theorem

\[
 \boxed{c_N\mid [S^k]\Delta_N(S)\quad(0\le k\le N),\qquad
        c_N\mid\operatorname {cont}\Delta_N.}          \tag{4.5}
\]

Thus the experimentally observed formula is no longer merely a conjectural
lower bound.  The still-open equality in (1.1) is precisely the assertion

\[
 \boxed{
 \min_{0\le k\le N}v_p(\mathcal F_Nq_{N,k})
 =2\sum_{j=0}^{N-1}v_p\!\left(\left\lfloor {j\over2}\right\rfloor!\right)
 \quad\text{for every prime }p.}                      \tag{4.6}
\]

There is no analytic constant in (4.6).  It is a finite-prime
noncancellation theorem
about the elementary symmetric functions of the Gram matrix of the
unipotent Toeplitz section of \(\exp(z/(1-z))\).

The most direct next attacks are therefore:

1. determine the Smith denominators of the compound matrices
   \(\bigwedge^k E_N\);
2. use Cauchy--Binet to pair each minor of \(E_N\) with its transpose;
3. seek a nonintersecting-path model for the integers \(r!e_r\) in which
   the factorial denominator is tracked prime by prime.

The proved divisor (4.5) is narrower than the paired Ferrers theorem needed for the full
two-channel Catalan packet, but it is its raw-Hankel test case.  Any proposed
general paired-divisor mechanism should recover (4.5), while an exact
primitive normalization must additionally prove (4.6).

## 5. Exact audit

The checker verifies (2.2), (3.1), (3.2), and the divisor (4.5) exactly
through order ten.  It also verifies the still-conjectural equality (1.1)
in that range, without using floating point arithmetic, and checks the
minor-square formula (4.1) through order six.

Run

```text
python tools/check-note2053-toeplitz-gram-pencil.py
```

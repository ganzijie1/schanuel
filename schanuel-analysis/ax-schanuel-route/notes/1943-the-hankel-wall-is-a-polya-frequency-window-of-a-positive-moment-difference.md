# Note 1943. The Hankel wall is a Pólya-frequency window of a positive-moment difference

## 1. The reverse-Hankel wall is literally a Toeplitz window

Retain the moments of Note 1942,

\[
 \mu_d=\sum_{n=0}^{L-1}(-1)^{L-1-n}
 {\Gamma(n+s+2)\over n+L+1}n^d,\qquad d\geq0.     \tag{1.1}
\]

Let \(T(\mu)\) be the one-sided Toeplitz matrix

\[
 T(\mu)_{rc}=\mu_{r-c}\quad(r\geq c),             \tag{1.2}
\]

with zero entries above the diagonal.  If \(H_N=(\mu_{a+b})\) has
\(p=6N\) rows and \(q=4N\) columns, then

\[
 \boxed{(H_NJ_q)_{aj}=\mu_{a+q-1-j}
 =T(\mu)_{a+q-1,j}.}                              \tag{1.3}
\]

Thus \(H_NJ_q\) is the exact Toeplitz window with row indices
\(q-1,\ldots,p+q-2\) and column indices \(0,\ldots,q-1\).  The theorem
left by Note 1942 can equivalently be stated as

\[
 \boxed{\text{this }6N\times4N\text{ window of }T(\mu)
 \text{ is STP}.}                                 \tag{1.4}
\]

This is a finite-window Pólya-frequency problem.  Full PF infinity is
not asserted or needed.  The distinction matters: the rational
ordinary generating function of the complete sequence need not have
an Edrei numerator.

## 2. The alternating weights are one high finite difference

Write

\[
 c_n=(-1)^{L-1-n}{L-1\choose n}
\]

and

\[
 q_n={\Gamma(n+s+2)n!(L-1-n)!\over
 (n+L+1)(L-1)!}>0.                                \tag{2.1}
\]

Then

\[
 c_nq_n=(-1)^{L-1-n}{\Gamma(n+s+2)\over n+L+1}.   \tag{2.2}
\]

Consequently, with \(\Delta f(n)=f(n+1)-f(n)\),

\[
 \boxed{\mu_d=\Delta^{L-1}(q_n n^d)\big|_{n=0}.}  \tag{2.3}
\]

The oscillation is therefore not an arbitrary signed measure: it is
the canonical checkerboard of one very high forward difference.

## 3. Before differencing, the coefficient is a positive moment

The positive sequence in (2.1) has the exact integral representation

\[
 q_n=L\int_0^\infty\int_0^1\int_0^1
 e^{-x}x^{s+1}(1-t)^{L-1}y^L
 \left({xty\over1-t}\right)^n,dy\,dt\,dx.        \tag{3.1}
\]

Indeed the three factors are respectively Gamma, beta, and Hausdorff
integrals, and

\[
 {n!(L-1-n)!\over(L-1)!}
 =L\,B(n+1,L-n).                                  \tag{3.2}
\]

If \(z=xty/(1-t)\) and \(\theta=z\,d/dz\), insertion into (2.3)
gives

\[
 \boxed{
 \mu_d=L\iiint e^{-x}x^{s+1}(1-t)^{L-1}y^L
 \theta^d(z-1)^{L-1}\,dy\,dt\,dx.}              \tag{3.3}
\]

Here we used

\[
 \sum_{n=0}^{L-1}(-1)^{L-1-n}{L-1\choose n}
 z^n n^d=\theta^d(z-1)^{L-1}.                    \tag{3.4}
\]

Equations (1.3), (2.3), and (3.3) identify the exact missing theorem:
one must show that taking this canonical high difference of the
positive Gamma--beta--Hausdorff moment segment produces a strictly TP
Toeplitz window of width \(4N\) and depth \(6N\).  The large slack

\[
 L-(p+q)=49N                                      \tag{3.5}
\]

is now visible in the order of the difference rather than hidden in a
Cauchy--Binet ensemble.

## 4. What this does and does not prove

Classical Pólya-frequency theory says that a fully TP Toeplitz sequence
has reverse-sign Hankel submatrices after reversing columns.  Formula
(1.3) shows that this implication is exactly the mechanism observed in
Notes 1941--1942.  But (3.1) alone does not automatically prove (1.4):
a high finite difference of an arbitrary positive moment segment need
not preserve the required PF order.

The next legitimate targets are therefore sharply separated:

1. prove a finite-order PF theorem for the special moment density
   (3.1), using the slack (3.5); or
2. factor the initial minors of the Toeplitz window directly through
   the divided-difference kernel (3.4).

Either result would prove all-scale noncancellation of the complete
Catalan \(e+\pi\) determinant.  No irrationality conclusion is drawn
yet, because the arithmetic energy of Note 1912 must still be made
negative afterwards.

Run

    python tools/check-note1943-pf-window-finite-difference.py


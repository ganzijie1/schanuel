# Note 1941. The beta minors are Vandermonde, and the target is reverse TP

## 1. Every maximal beta minor has a closed product

Write

\[
 w(n)={\Gamma(n+s+2)\over\Gamma(n+L+2)}.
\]

The matrix \(B\) of Note 1940 satisfies

\[
 B_{n,0}=w(n),\qquad
 B_{n,j}=w(n)(n+L+1)(n+s+2)_{j-1}\quad(j\ge1).     \tag{1.1}
\]

The polynomials

\[
 1,\quad n+L+1,\quad(n+L+1)(n+s+2),\ldots
\]

are monic of consecutive degrees.  Therefore, for
\(R=\{n_1<\cdots<n_g\}\),

\[
 \boxed{\det B[R,:]=
 \prod_{i=1}^g{\Gamma(n_i+s+2)\over\Gamma(n_i+L+2)}
 \prod_{i<j}(n_j-n_i)>0.}                          \tag{1.2}
\]

In particular, moving the last node \(n=n_g\) to \(n+1\) changes this
minor by the exact factor

\[
 {n+s+2\over n+L+2}
 \prod_{i<g}{n+1-n_i\over n-n_i}.                  \tag{1.3}
\]

## 2. Exact recovery of the factorial-Schur ensemble

The matching Gamma minor is

\[
 \det A[:,R]=
 \prod_i\Gamma(L+n_i+1)\,Delta(n)\,S_{N}(n),      \tag{2.1}
\]

where \(S_N\) is the strictly positive, coordinatewise nondecreasing
factorial-Schur factor of Notes 1929--1931.  Multiplying (1.2) and
(2.1) gives

\[
 \prod_i{\Gamma(n_i+s+2)\over n_i+L+1}
 \Delta(n)^2S_N(n).                                \tag{2.2}
\]

With \(r_i=n_i+1\), this is exactly the alternating positive ensemble
of Note 1929.  Thus the ADB factorization does not merely resemble that
ensemble: the border column is precisely what completes the beta factor
to the monic consecutive-degree flag and produces its second
Vandermonde.

## 3. A stronger finite phenomenon

Let \(M_N=ADB\), and let \(J_g\) reverse its columns.  Exact arithmetic
at \(N=1,2\) verifies

\[
 \boxed{M_NJ_g\text{ is strictly totally positive}.}         \tag{3.1}
\]

Equivalently, every order-\(m\) minor of \(M_N\) has sign

\[
 (-1)^{\binom m2}.                                  \tag{3.2}
\]

The checker uses Fekete's criterion: it verifies all minors consisting
of the first \(m\) rows and \(m\) consecutive columns, and all minors
consisting of the first \(m\) columns and \(m\) consecutive rows.  Their
strict positivity implies every minor is positive.  Thus the certificate
is exact and covers all \(12869\) nonempty minors at \(N=2\), rather
than sampling them.

## 4. Revised all-scale theorem

The natural strengthening of the remaining high-packet lemma is now

\[
 \boxed{M_NJ_{4N}\text{ is STP for every }N\ge1.}              \tag{4.1}
\]

It is stronger than the needed determinant nonvanishing, but it has two
advantages: Fekete reduces it to boundary solid minors, and the signs of
all such minors are already rigid at the first two scales.  Proving
(4.1) would replace the unfinished sequence of \(4N\) reverse-particle
eliminations by one variation-diminishing theorem.

The next proof target is to express the Fekete boundary minors as the
same ADB convolution with truncated consecutive row/column flags, then
apply the rational-moment reverse-sign-regularity suggested by their
Hankel shadows.  No conclusion beyond \(N=2\) is inferred from the
finite certificate.

Run

    python tools/check-note1941-reverse-tp-fekete.py


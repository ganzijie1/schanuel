# Note 1929. The high packet is a binomial-convolution totally-positive ensemble

## 1. The exceptional row belongs to the same family

Put

\[
 h=2N,\qquad g=4N,\qquad L=59N,\qquad x=r+L,
\]

and retain

\[
 \Phi_h(v)=\sum_{\ell=0}^h\binom h\ell(v+1)_\ell.
\]

In the Cauchy--Binet form of the restricted high packet, multiply every
row-function value at the node \(r\) by \(x=r+L\), and divide the scalar
node weight by the same positive number.  The exceptional \(d=-1\) row
and the ordinary rows \(d\ge0\) then become

\[
 G_0(x)=\Phi_h(x-1),\qquad
 G_{d+1}(x)=x(x+1)_d\Phi_h(x+d).
\]

The elementary concatenation of rising factorials gives the exact
uniform identity

\[
 \boxed{G_k(x)=\sum_{\ell=0}^h\binom h\ell(x)_{k+\ell},
        \qquad 0\le k<g.}                            \tag{1.1}
\]

Thus the rational exceptional row is not an extra state after the common
positive denominator has been absorbed into the weight.

## 2. Every ordered row-function minor is positive

Let \(0<x_1<\cdots<x_g\).  The kernel

\[
 K_{m,i}=(x_i)_m
\]

is strictly totally positive when the degree indices \(m\) are strictly
increasing.  One direct proof expands each rising factorial in the monomial
basis: its coefficient matrix is the unsigned-Stirling path matrix, hence
totally positive, while generalized Vandermonde minors are positive on the
positive half-line.

Equation (1.1) factors the evaluation matrix as

\[
 (G_k(x_i))_{k,i}=B K,
 \qquad B_{k,m}=\binom h{m-k},                       \tag{2.1}
\]

where an out-of-range binomial coefficient is zero.  The Toeplitz
binomial matrix \(B\) is totally positive: its minors count nonintersecting
lattice paths.  Cauchy--Binet therefore makes every term nonnegative.  At
least the consecutive degree choice \(m=k+h\) contributes strictly
positively.  Consequently

\[
 \boxed{\det(G_k(x_i))_{0\le k<g,\,1\le i\le g}>0.} \tag{2.2}
\]

This proves the full Chebyshev property of the *row functions*.  It does
not contradict Note 1928: the failed Wronskian there concerned the
already summed column functions under a signed measure.

## 3. Exact alternating positive-ensemble reduction

For \(R=\{r_1<\cdots<r_g\}\subset\{1,\ldots,L\}\), let

\[
 \mathcal A(R)=
 \prod_{i=1}^g{(r_i+7N)!\over r_i+L}\,
 \det(G_k(r_i+L))_{k,i}\,
 \prod_{i<j}(r_j-r_i).                              \tag{3.1}
\]

All factors are strictly positive.  Cauchy--Binet now gives, up to the
fixed positive change from monomials to any monic degree basis,

\[
 \boxed{\det B_{\rm high}=
   \sum_{|R|=g}(-1)^{\sum_{r\in R}r}\mathcal A(R).} \tag{3.2}
\]

Hence the high-pivot lemma has been reduced to one precise statement:
this alternating totally-positive ensemble has nonzero partition
function.  There can be no cancellation internal to either determinant;
only the parity of the selected nodes remains.

## 4. Two further shortcuts are excluded

The Gosper right-endpoint certificate is not a perturbatively dominant
matrix.  Numerically, with 160 digits,

\[
 \|E_+^{-1}(B_{\rm high}-E_+)\|_\infty
 \approx392.63\quad(N=1),
\]

and it is about \(2.87\cdot10^{10}\) at \(N=2\).  The corresponding
determinant ratios are approximately \(3.51\cdot10^{-23}\) and
\(-4.98\cdot10^{-101}\).  Thus a Neumann bound around that endpoint is
impossible.

Also, (2.2) has a fixed positive sign, rather than the checkerboard sign
\((-1)^{\sum R}\); it does not simply absorb the alternating node weights.

## 5. Remaining target

The next admissible proof target is an iterated alternating-sum lemma for
\(\mathcal A(R)\), preferably by reverse-node finite differences or
Neville elimination of the compound matrix.  It must exploit the exact
factorial ratio

\[
 {|w_{r+1}|\over|w_r|}
 =(r+7N+1){r+L\over r+L+1}>1,                       \tag{5.1}
\]

together with total positivity (2.2).  Mere largest-term dominance and
mere row-function Chebyshev positivity have already been separated from
this genuinely multivariate cancellation question.

Run

    python tools/check-note1929-high-binomial-tp-ensemble.py


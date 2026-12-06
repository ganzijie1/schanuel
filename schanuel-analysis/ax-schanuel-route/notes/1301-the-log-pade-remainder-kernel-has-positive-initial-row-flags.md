# The log-Pade remainder kernel has positive initial-row flags

## 1. Split triangular recursion from the true terminal conditions

Let

\[
 a(T)={\log(1+T)\over T},\qquad h(T)={1\over a(T)}
      ={T\over\log(1+T)}.
\]

Given a low polynomial `L`, the unique degree-`<B` polynomial producing
the prescribed coefficients below the Pade gap is

\[
                         C=[hL]_{<B}.             \tag{1.1}
\]

The coefficients of `aC` at degrees `B+m` form the finite remainder
kernel

\[
 K_{B+m,j}=[T^{B+m}]a(T)[h(T)T^j]_{<B}.          \tag{1.2}
\]

The equations below degree `B` are only unit-triangular recursion. Thus
(1.2), not the full Toeplitz matrix, is the genuine terminal Pade block.

## 2. Universal kernel after signs and column reversal

Write the reciprocal logarithm series as

\[
 h(T)=1+\sum_{n\ge1}(-1)^{n-1}g_nT^n,
 \qquad g_n>0.                                  \tag{2.1}
\]

Set `j=B-1-r`. The convolution identity `ah=1` gives

\[
 \boxed{
 H_{m,r}:=(-1)^{B+m+j}K_{B+m,j}
 =\sum_{q=0}^{m}{g_{r+q+1}\over m-q+1}.}        \tag{2.2}

The right side is independent of `B`. Hence every FACE-1 terminal block
is cut from one universal reciprocal-logarithm matrix `H`.

## 3. Gregory coefficients supply a positive moment measure

Schroeder's integral representation (see Blagouchine,
[arXiv:1612.03292](https://arxiv.org/abs/1612.03292), equations (2)--(3)) is

\[
 g_n=\int_0^\infty{dx\over(1+x)^n(\log^2x+\pi^2)}. \tag{3.1}
\]

After `t=(1+x)^(-1)`, this has the form

\[
                         g_n=\int_0^1t^{n-1}d\nu(t), \tag{3.2}
\]

where `nu` is a positive measure with full support on `(0,1)`. Substitution
in (2.2) gives

\[
 H_{m,r}=\int_0^1t^r\phi_m(t)d\nu(t),\qquad
 \phi_m(t)=\sum_{q=0}^m{t^q\over m-q+1}.         \tag{3.3}

This moment representation also follows directly from the reciprocal
logarithm integral; (3.1) is recorded, for example, in the literature on
Gregory coefficients and Bernoulli numbers of the second kind.

## 4. Strict positivity of every initial-row flag minor

Let `0<=r_1<...<r_d`. Then

\[
 \boxed{\det(H_{i-1,r_j})_{i,j=1}^d>0.}          \tag{4.1}
\]

Indeed, `phi_m` has degree `m` and leading coefficient one. The change of
basis from `(1,t,...,t^(d-1))` to
`(phi_0,...,phi_(d-1))` is unit lower triangular, so for
`0<t_1<...<t_d<1`,

\[
 \det(\phi_{i-1}(t_l))_{i,l=1}^d
 =\prod_{l<e}(t_e-t_l)>0.                        \tag{4.2}
\]

The generalized monomial determinant

\[
 \det(t_l^{r_j})_{j,l=1}^d                       \tag{4.3}
\]

is a Vandermonde times a Schur polynomial and is strictly positive on the
same chamber. Andreief's identity expresses (4.1) as `1/d!` times the
integral of the product (4.2)(4.3) against `nu^d`. Full support makes the
integral strict.

Therefore every scalar terminal log-Pade system occurring in Note 1300
is normal, and its first omitted coefficient is nonzero. This conclusion
holds for arbitrary selected low coefficients, not only consecutive
columns.

## 5. Exact boundary of the theorem

It is not necessary, and is currently not proved, that every arbitrary
minor of `H` is positive. The FACE-1 row gaps use precisely the nested
initial row sets

\[
                         \{0,1,\ldots,d-1\}.      \tag{5.1}
\]

Thus (4.1) proves the whole uncoupled Pade part. The only remaining
FACE-1 question is a finite flag-transversality statement:

> a symmetric or skew-symmetric low coefficient matrix whose `i`-th row
> lies in the kernel of the first `s-i` functionals of `H` has a
> nonsingular map to the next functionals on the terminal candidate
> slice.

This is an intersection of a totally positive flag, certified by (4.1),
with the symmetric or skew-symmetric matrix space. A proof must show that
the relevant folded determinant is a same-sign combination of the flag
minors (4.1). Scalar Pade normality is no longer missing.

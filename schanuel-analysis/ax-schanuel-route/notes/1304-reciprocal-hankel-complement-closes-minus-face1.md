# Reciprocal Hankel complementation closes minus FACE-1

## 1. The full terminal determinant is one shifted Hankel determinant

Let

\[
 h(T)={T\over\log(1+T)}=\sum_{n\ge0}h_nT^n,
 \qquad h_n=0\quad(n<0),                         \tag{1.1}
\]

and set

\[
 B=2L+1,\qquad d=B-2s+1=2L+2-2s.               \tag{1.2}
\]

The matrix `T` of Note 1303 is the product of:

1. the invertible rank-one flag map `d -> L_s`;
2. the consecutive convolution map

\[
 U_{r,j}=h_{B-s+r-j},\qquad0\le r,j<s.           \tag{1.3}
\]

After reversing the columns of `U`, (1.3) becomes

\[
                         (h_{d+r+j})_{0\le r,j<s}. \tag{1.4}
\]

Hence `det T` is nonzero if and only if the shifted Hankel determinant

\[
                         D_s^{(d)}(h)=\det(h_{d+i+j})_{i,j=0}^{s-1} \tag{1.5}
\]

is nonzero.

## 2. The southwest minor factors in exactly the same way

Put `b=s-a`. In the rank-one formula of Note 1303, the column belonging
to `d_k`, `0<=k<b`, uses `x_k`, whose support is contained in
`0,...,k`. Consequently the corresponding top low-coefficient row has
support only in

\[
                         j\ge s-1-k\ge a.        \tag{2.1}
\]

On rows `j=a,...,s-1` and columns `k=0,...,b-1`, this flag map is
anti-triangular. Its anti-diagonal entries are

\[
                         {(x_k)_0\over\alpha_k}\ne0 \tag{2.2}
\]

by Note 1303. Therefore the southwest minor in (1303.3.4) factors as this
nonzero anti-triangular determinant times the convolution block

\[
 (h_{B-s+r-j})_{a\le r,j<s}.                    \tag{2.3}
\]

After shifting indices and reversing its `b` columns, (2.3) is

\[
                         (h_{e+i+j})_{0\le i,j<b},
 \qquad e=d+a.                                   \tag{2.4}
\]

Thus it remains only to prove `D_b^(e)(h) != 0`.

## 3. Reciprocal-series Hankel complement

Let

\[
 a(T)={\log(1+T)\over T}=\sum_{n\ge0}a_nT^n,
 \qquad a_n={(-1)^n\over n+1},                  \tag{3.1}
\]

so `a(T)h(T)=1`. For integers `n>=1` and `q<=0` with
`m=n+q-1>=0`, Jacobi's complementary-minor identity for the finite lower
Toeplitz matrices of the mutually inverse series gives

\[
 \boxed{
 D_n^{(q)}(h)
 =(-1)^{\binom{2n+q-1}{2}}
   D_m^{(2-q)}(a).}                              \tag{3.2}
\]

Here the determinant of order zero is one.

For completeness, take the lower Toeplitz matrix
`A_N=(a_(i-j))_(0<=i,j<N)` with

\[
                         N=2n+q-1=n+m.           \tag{3.3}
\]

Its inverse is `H_N=(h_(i-j))`. The inverse minor with the last `n` rows
and first `n` columns becomes `D_n^(q)(h)` after reversing its columns.
Jacobi complementation leaves the first `m` columns against the last `m`
rows of `A_N`; reversing those columns gives `D_m^(2-q)(a)`. The three
permutation signs combine to the exponent in (3.2).

Since `2-q>=2`, the determinant on the right is, after row and column
sign changes, the Cauchy determinant

\[
 \det\left({1\over 3-q+i+j}\right)_{i,j=0}^{m-1}>0. \tag{3.4}
\]

Therefore every determinant in (3.2) is nonzero.

## 4. Positive shifts are Gregory moment determinants

If `q>=1`, then

\[
 h_{q+i+j}=(-1)^{q+i+j-1}g_{q+i+j},             \tag{4.1}
\]

where `g_n=|G_n|` has Schroeder's positive full-support moment
representation from Note 1301. After fixed row and column signs,
`D_n^(q)(h)` is a shifted Hankel moment determinant. Hence

\[
                         D_n^{(q)}(h)\ne0         \tag{4.2}
\]

for every `q>=1`.

Combining (3.2) and (4.2), `D_n^(q)(h)` is nonzero whenever either
`q>=1`, or `q<=0` and `n+q-1>=0`.

## 5. Application to both FACE-1 determinants

For the full determinant, `n=s,q=d`, and

\[
                         s+d-1=B-s\ge0.          \tag{5.1}

For the southwest determinant, `n=b=s-a,q=e=d+a`, and again

\[
                         b+e-1=B-s\ge0.          \tag{5.2}

Thus both shifted Hankel determinants lie in the nonvanishing range of
Sections 3--4. The rank-one flag factors are nonzero by Note 1303.
Consequently

\[
 \boxed{
 \det T\ne0,\qquad
 \det T_{\{a,\ldots,s-1\},\{0,\ldots,s-a-1\}}\ne0.} \tag{5.3}
\]

Jacobi's formula (1303.3.4) now proves the actual minus FACE-1 Schur
remainder nonsingular for every valid `s,L`, with the column-reversal sign
explicitly determined by (3.2), (4.1), and the anti-triangular flag.

This completes the uniform minus half of FACE-1. The plus half still
requires the skew-symmetric triangularization and its lowest-even-page
corner convention.

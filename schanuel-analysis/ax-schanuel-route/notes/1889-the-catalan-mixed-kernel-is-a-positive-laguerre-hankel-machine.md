# The Catalan mixed kernel is a positive Laguerre--Hankel machine

## 1. Exact moments

Put \(s=e+\pi\), and retain Note 1888's functionals

\[
Q_P=\sum_{r\ge0}(-1)^rP^{(r)},\qquad
A(P)=Q_P(1),\qquad
\Lambda(P)=sA(P)-Q_P(0).
\]

For the monomial \(x^n\), let \(!n\) denote the derangement number. Direct
coefficient extraction gives

\[
A(x^n)=(-1)^n!n,\qquad Q_{x^n}(0)=(-1)^nn!,
\]
and hence the complete moment sequence is

\[
\boxed{\mu_n:=\Lambda(x^n)=(-1)^n\bigl(!n\,s-n!\bigr).}  \tag{1.1}
\]

Its exponential generating function is particularly short:

\[
\sum_{n\ge0}\mu_n{z^n\over n!}
={se^z-1\over1+z}.                                      \tag{1.2}
\]

For divided powers \(x^{[n]}=x^n/n!\),

\[
\Lambda(x^{[n]})
=(-1)^n\left(s\sum_{j=0}^n{(-1)^j\over j!}-1\right).    \tag{1.3}
\]

Products of divided powers satisfy
\[
x^{[i]}x^{[j]}=\binom{i+j}{i}x^{[i+j]},
\]
so (1.3) also gives every entry of the divided-power Gram matrix.

## 2. The hidden positive measure

The derangement and factorial moments have the integral realizations

\[
(-1)^n!n=\int_0^\infty(1-t)^ne^{-t}\,dt,\qquad
(-1)^nn!=\int_0^\infty(-t)^ne^{-t}\,dt.
\]

By linearity, for every polynomial \(P\),

\[
A(P)={1\over e}\int_{-\infty}^1P(x)e^x\,dx,\qquad
Q_P(0)=\int_{-\infty}^0P(x)e^x\,dx.                     \tag{2.1}
\]

At the actual value \(s=e+\pi\), subtraction in \(\Lambda\) becomes the
positive measure

\[
\boxed{
\Lambda(P)
={\pi\over e}\int_{-\infty}^0P(x)e^x\,dx
+\left(1+{\pi\over e}\right)\int_0^1P(x)e^x\,dx.}       \tag{2.2}
\]

This settles nonvanishing in every order. If

\[
\Delta_N(s)=\det(\mu_{i+j})_{0\le i,j<N},
\]

Andreief's identity gives

\[
\Delta_N(e+\pi)
={1\over N!}\int_{\mathbf R^N}
\prod_{a<b}(x_b-x_a)^2\prod_{a=1}^N d\nu(x_a)>0,        \tag{2.3}
\]

where \(d\nu\) is the measure in (2.2). More generally, replacing the
monomials on the two sides by any two monic polynomial sequences of
degrees \(0,\ldots,N-1\) leaves the determinant unchanged. Thus the
corresponding biorthogonal determinant is also exactly \(\Delta_N\).

There is also a useful root statement. Let \(B_N\) be the Gram matrix of
\(e^x\,dx\) on \((-\infty,0]\), and let \(A_N\) be its translate to
\((-\infty,1]\), including the factor \(e^{-1}\). Then

\[
A_N-e^{-1}B_N
=e^{-1}\left(\int_0^1x^{i+j}e^x\,dx\right)_{i,j}>0.
\]

Consequently all zeros of \(\det(sA_N-B_N)\) are real and lie in
\((0,e)\). In particular \(s=e+\pi\) is uniformly outside the zero set;
no prime subsequence is required for this nonvanishing theorem.

## 3. Integer polynomial bases and exact Smith forms

In the signed monomial convention,

\[
(B_N)_{ij}=(-1)^{i+j}(i+j)!.
\]

The other endpoint block is its binomial translate

\[
A_N=P_NB_NP_N^t,\qquad
(P_N)_{ij}=\binom ij,
                                                               \tag{3.1}
\]
where \(P_N\) is lower unitriangular.

Use the monic integral Laguerre polynomials

\[
\ell_j(x)=j!L_j(-x).
\]

Their coefficient matrix is integral unitriangular, and orthogonality
gives the integral congruence

\[
B_N\sim
\operatorname {diag}\bigl((0!)^2,(1!)^2,\ldots,((N-1)!)^2\bigr). \tag{3.2}
\]

The diagonal entries form a divisibility chain, so (3.2) is already the
Smith normal form. Since (3.1) is unimodular,

\[
\boxed{\operatorname {SNF}(A_N)=\operatorname {SNF}(B_N)
=\operatorname {diag}_{0\le j<N}(j!)^2.}                \tag{3.3}
\]

This remains true in every monic integral polynomial basis. It is the
exact finite-place ledger for either pure endpoint.

For every prime \(p\),

\[
v_p(\det A_N)=v_p(\det B_N)
=2\sum_{j=0}^{N-1}v_p(j!)
=2\sum_{m\ge1}\sum_{j=0}^{N-1}\left\lfloor{j\over p^m}\right\rfloor.
                                                               \tag{3.4}
\]

Thus

\[
\det A_N=\det B_N=\prod_{j=0}^{N-1}(j!)^2=:F_N.          \tag{3.5}
\]

If the hypothetical relation \(e+\pi=a/b\) holds, the cleared matrix is

\[
b(\mu_{i+j})=aA_N-bB_N\in M_N(\mathbf Z).                \tag{3.6}
\]

This is the exact integral pencil to which any Catalan-style all-prime
argument must be applied.

## 4. Divided powers

Let \(R_N=\operatorname {diag}(0!,1!,\ldots,(N-1)!)\).
The divided-power Gram matrix is

\[
H_N^{\rm div}(s)=R_N^{-1}(sA_N-B_N)R_N^{-1},
\]
and therefore

\[
\boxed{\det H_N^{\rm div}(s)={\Delta_N(s)\over F_N}.}    \tag{4.1}
\]

Thus divided powers remove the complete endpoint factorial determinant
but do not create extra nonvanishing or smallness. Equation (4.1) is the
precise conversion between the denominator ledger in the divided basis
and the Smith ledger in an integral polynomial basis.

The determinant polynomial has degree \(N\) and endpoint coefficients

\[
[s^N]\Delta_N(s)=F_N,\qquad
[s^0]\Delta_N(s)=(-1)^NF_N.                              \tag{4.2}
\]

Exact calculation suggests the stronger primitive-content formula

\[
\operatorname {cont}\Delta_N
=\prod_{j=0}^{N-1}\left(\left\lfloor{j\over2}\right\rfloor!\right)^2.
                                                               \tag{4.3}
\]

The checker verifies (4.3) through \(N=10\). We do not use it as an
all-order theorem here: unlike (3.3), a proof of the mixed-pencil content
requires simultaneous Smith control of \(aA_N-bB_N\), not just the two
endpoints.

## 5. What this solves and what it does not

The raw mixed Hankel machine now has:

* an exact moment formula and generating function;
* strict all-order Hankel and biorthogonal nonvanishing;
* an exact positive multiple-integral determinant;
* endpoint Smith forms and prime valuations in every order;
* an exact conversion between integral and divided-power bases.

It does not yet prove the irrationality of \(e+\pi\). Numerically,
\(\log(\Delta_N(e+\pi)/F_N)\) grows roughly linearly for the first
orders, rather than displaying the required negative quadratic energy.
The unmodified moment block is positive but not small. Catalan-style
rows must therefore add high contact while preserving enough of the
Laguerre/Smith structure above. The unresolved arithmetic refinement is
the all-order mixed-pencil content or, more generally, its Ferrers
determinantal divisors.

## 6. Reproducibility

Run

    python tools/check-note1889-catalan-mixed-hankel.py

The checker audits (1.1)--(1.3), the binomial translation, the Laguerre
congruence and endpoint Smith forms through \(N=10\), the determinant
normalization, the finite content pattern, and the prime-valuation
formula.

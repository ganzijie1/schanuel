# Note 2144. Fixed-center Weyl reduction gives a quotient collision gain, but global homogenization leaks one dimension

## 1. Exact derivative recurrence at one algebraic center

Let
\[
P(X)=\sum_{|\alpha|\le d}f_\alpha X^\alpha\in\mathbf Q[X_1,\ldots,X_n],
\qquad P(L)=0,
\]
and choose a degree-compatible monomial order whose leading term is
\(f_\tau X^\tau\), with \(|\tau|=d\).  For a fixed nonzero integer \(s\),
put
\[
\Phi_s(h)=e^{s h\cdot L},\qquad
b_\gamma(s)=\partial_h^\gamma\Phi_s(0)=(sL)^\gamma.
\]
For every \(\eta\in\mathbf N^n\),
\[
\boxed{
\sum_\alpha f_\alpha s^{d-|\alpha|}b_{\eta+\alpha}(s)=0.} \tag{1.1}
\]
Indeed, the left side is
\(s^{d+|\eta|}L^\eta P(L)\).  Solving for the leading index gives
\[
\boxed{
b_{\eta+\tau}(s)=-{1\over f_\tau}
\sum_{\alpha\ne\tau}f_\alpha s^{d-|\alpha|}
b_{\eta+\alpha}(s).}                                  \tag{1.2}
\]
Because the monomial order is multiplicative, (1.2) terminates and reduces
every derivative index to a rational combination of the standard monomials
\[
\mathcal N_\tau=\{X^\gamma:X^\tau\nmid X^\gamma\}.    \tag{1.3}
\]
No logarithm is inserted into an arithmetic matrix: for fixed integer
\(s\), all reduction coefficients in (1.2) are rational.

## 2. Exact Hilbert count and collision exponent

Let \(N_P(T)\) be the number of standard indices of total degree at most
\(T\).  Since the leading ideal is \((X^\tau)\),
\[
\boxed{
N_P(T)={n+T\choose n}-{n+T-d\choose n},}               \tag{2.1}
\]
where the second binomial is zero for \(T<d\).  Hence
\[
N_P(T)={d\over(n-1)!}T^{n-1}+O(T^{n-2}).              \tag{2.2}
\]

Let \(W_P(M)\) be the smallest possible sum of total degrees of \(M\)
distinct standard monomials.  Filling degrees from the bottom gives
\[
\boxed{
W_P(M)={n-1\over n}
\left({(n-1)!\over d}\right)^{1/(n-1)}
M^{1+1/(n-1)}+O(M).}                                  \tag{2.3}
\]
For the critical two-logarithm case,
\[
N_P(T)=dT+O(1),\qquad W_P(M)={M^2\over2d}+O(M).        \tag{2.4}
\]
Thus a Taylor determinant of \(M\) solutions of the same fixed-center
Weyl equation cannot have a nonzero assignment before the quotient-ring
collision weight (2.3).  This is strictly stronger than the ambient
\(M^{1+1/n}\) law.

The statement is a jet-rank theorem: modulo (1.1), jets through degree
\(T\) factor through the \(N_P(T)\)-dimensional standard-monomial space.
It applies blockwise to polynomial-exponential solutions, with the
commutator/Ferrers boundary of Notes 2133--2134 supplying the first
surviving module generators.

## 3. Why the gain is not automatically global

For several centers \(s_c\), the coefficients in (1.1) vary with \(c\).
To make one relation uniform, introduce the homogenizing variable \(S\):
\[
P^h(S,X)=\sum_\alpha f_\alpha S^{d-|\alpha|}X^\alpha. \tag{3.1}
\]
The uniform coefficient module is then a quotient of
\[
\mathbf Q[S,X_1,\ldots,X_n]/(P^h),                   \tag{3.2}
\]
whose cumulative Hilbert function is
\[
{n+1+T\choose n+1}-{n+1+T-d\choose n+1}
={d\over n!}T^n+O(T^{n-1}).                           \tag{3.3}
\]
The extra \(S\)-direction restores the ambient exponent.  Worse, powers of
\(S=s_c\) carry no Taylor smallness in the exponent variable \(h\).
Therefore (3.3) cannot be used as a global archimedean collision surplus.

For example, if \(P(X,Y)=X^2-Y\), then at a fixed center
\[
b_{\eta+(2,0)}=s\,b_{\eta+(0,1)},                    \tag{3.4}
\]
and the \((X,Y)\)-standard indices grow linearly.  Uniformly in \(s\), the
relation is \(X^2-SY\); standard monomials in \((S,X,Y)\) grow
quadratically.  The apparent global dimension drop has disappeared.

## 4. Correct global interface

The quotient gain must therefore be extracted **center by center**:

1. split the interpolation rows into fixed-label blocks \(U_c\);
2. perform the rational reduction (1.2) separately inside each block;
3. retain the first Ferrers boundary minor from Notes 2133--2134;
4. use the kernel-adapted completion of Note 2136 to force those local
   factors into one global minor;
5. pay one saturated Pluecker height per completed block using Note 2137.

The remaining theorem is a block Cauchy--Binet estimate: local quotient
collision weights must add across centers without replacing them by the
homogenized count (3.3), and all cross-center Taylor tails must remain
below the product of the prescribed Ferrers leading terms.

This note proves the exact local reduction and identifies the global
leakage.  It does not yet prove that the sum of block gains beats the
Pluecker heights at every place.

Run `python tools/check-note2144-fixed-center-quotient-collision.py`.


# Note 1944. The endpoint law is PF infinity, but the derivative flag crosses sign

> **Correction (Note 1951).**  The inverse-Gamma--Pareto law below is
> the endpoint law for the coefficients `a_n`, whereas the logarithmic
> PF density used in the derivative representation is the law for
> `q_n=a_n/binom(M,n)`.  Its correct reversed variable has one additional
> Beta-prime factor.  Moreover, the statement that the derivative flag
> has only the wall `z=1` is valid for the unshifted flag only; at moment
> shift `r>=2` the residual alternant has internal zeros.  Consequently
> the one-particle `I^+/I^-` diagnostic based on the `R` law is a
> surrogate calculation, not an Andreief decomposition of the target
> determinant.  Sections 1--2 retain their separate coefficient-law and
> PF-law content, but Section 4 is superseded by Note 1951.

## 1. Reverse the finite sum at its dominant endpoint

Put

\[
 M=L-1,\qquad A=L+s+1,
\]

and write the unsigned coefficient in Note 1943 as

\[
 a_n={\Gamma(n+s+2)\over n+L+1}.
\]

At the reverse node \(n=M-k\),

\[
 {a_{M-k}\over a_M}
 ={\Gamma(A-k)\over\Gamma(A)}{2L\over2L-k}.       \tag{1.1}
\]

Let \(X\) have the inverse-Gamma density

\[
 {x^{-A-1}e^{-1/x}\over\Gamma(A)}\,dx,
\]

let \(Y\) have the Pareto density

\[
 2L y^{-2L-1}\,dy\qquad(y\geq1),
\]

and take them independent.  For \(R=XY\),

\[
 \mathbb E R^k={\Gamma(A-k)\over\Gamma(A)}{2L\over2L-k}
 \quad(0\leq k\leq M).                            \tag{1.2}
\]

Thus the complete signed moments have the exact probabilistic form

\[
 \boxed{\mu_d=a_M\,\mathbb E\sum_{k=0}^{M}(-R)^k(M-k)^d.}    \tag{1.3}
\]

Their exponential generating function is consequently

\[
 \boxed{
 F(t)=\sum_{d\geq0}\mu_d{t^d\over d!}
 =a_M\mathbb E{e^{Mt}-(-R)^Le^{-t}\over1+Re^{-t}}.}          \tag{1.4}
\]

This is the endpoint-probability version of the two Christoffel
components in Notes 1938--1940.  In particular, the second term is not
an ad hoc error: it is exactly the finite-geometric-series boundary.

## 2. The logarithmic endpoint density is PF infinity

Let \(G=\log R\).  Its bilateral Laplace transform, apart from the
positive normalization, is

\[
 Q(z)={\Gamma(A-z)\over\Gamma(A)}{2L\over2L-z}    \tag{2.1}
\]

in the endpoint representation.  Equivalently, before endpoint
reversal the positive moment density of Note 1943 has transform

\[
 q(z)={\Gamma(s+2+z)\Gamma(1+z)\Gamma(L-z)
 \over\Gamma(L)(L+1+z)}.                          \tag{2.2}
\]

Its reciprocal, up to a positive constant, is

\[
 \Psi(z)={L+1+z\over
 \Gamma(s+2+z)\Gamma(1+z)\Gamma(L-z)}.            \tag{2.3}
\]

Each reciprocal-Gamma factor is a Laguerre--Polya entire function and
all its zeros are real; the additional linear factor also has one real
zero.  Hence \(\Psi\) is Laguerre--Polya.  Schoenberg's bilateral
Laplace-transform characterization therefore shows that the density
of the corresponding logarithmic product variable is a
Pólya-frequency function of infinite order.

This is genuine structure: all translation minors of its convolution
kernel are nonnegative.

## 3. Why PF infinity still does not close the Hankel determinant

Let

\[
 h_M(x)=(e^x-1)^M.
\]

The finite-difference formula of Note 1943 can be written

\[
 \mu_d=\int_{\mathbb R}h_M^{(d)}(x)g(x)\,dx,       \tag{3.1}
\]

where \(g\) is the PF-infinity logarithmic density.  After integration
by parts, Andreief would prove the desired Hankel signs if every
consecutive derivative flag of \(h_M\) had one orientation on the
whole real line.  It does not.

Already for two columns, put \(z=e^x\).  Since

\[
 h_M=(z-1)^M,qquad \theta h_M=Mz(z-1)^{M-1},
\]

the two-node determinant is

\[
 \det\begin{pmatrix}
 h_M(z_1)&\theta h_M(z_1)\\
 h_M(z_2)&\theta h_M(z_2)
 \end{pmatrix}
 =M(z_1-z_2)(z_1-1)^{M-1}(z_2-1)^{M-1}.          \tag{3.2}
\]

For the first actual scale, \(M=58\).  If
\(0<z_1<z_2<1\), (3.2) is negative; if
\(0<z_1<1<z_2\), it is positive.  Thus the derivative kernel changes
orientation exactly when a node crosses \(z=1\).

PF infinity of \(g\) controls the first Andreief determinant but cannot
repair this sign change in the second one.  A direct appeal to the
Schoenberg composition theorem would therefore be invalid.

There is also a complete two-by-two counterexample to the proposed
closure rule.  Take a centered Gaussian PF-infinity density of variance
\(\sigma^2\), put \(T=e^{\sigma^2/2}>1\), and use
\(h(x)=(e^x-1)^2\).  Then

\[
 \mu_0=T^4-2T+1,\qquad
 \mu_1=2T^4-2T,\qquad
 \mu_2=4T^4-2T,
\]

and the reversed Hankel determinant is

\[
 \mu_1^2-\mu_0\mu_2
 =2T(T-1)(T^3-T^2-T-1).                           \tag{3.3}
\]

At \(T=3/2\) this equals \(-33/16\).  Hence even convolution against
a Gaussian PF-infinity kernel does not force the derivative moments to
be reverse Hankel TP.  The obstruction is mathematical, not merely a
missing invocation of a standard composition theorem.

## 4. The remaining quantitative gate

The useful conclusion is narrower and precise.  On each side of
\(z=1\), the derivative flag has a fixed Chebyshev orientation, while
the logarithmic mixing density is PF infinity.  The all-scale theorem
is reduced to controlling the mixed Andreief configurations that place
at least one node on the wrong side of \(z=1\).

This is the same high/low separation seen analytically in Notes
1934--1939, but now with two extra pieces of structure:

1. the mixing kernel itself is PF infinity, while the derivative factor
   has only the single geometric crossing wall \(z=1\); and
2. the exact boundary term and all its moments are given by the
   inverse-Gamma--Pareto law (1.2), making tail estimates intrinsic.

The next proof target is a compound tail inequality: the total absolute
mass of all mixed-side Andreief configurations must be shown smaller
than the same-side principal configuration for every order
\(m\leq4N\) and every shift \(r\leq10N-2m\).  PF infinity alone is not
that inequality.

Run

    python tools/check-note1944-endpoint-pf-law.py

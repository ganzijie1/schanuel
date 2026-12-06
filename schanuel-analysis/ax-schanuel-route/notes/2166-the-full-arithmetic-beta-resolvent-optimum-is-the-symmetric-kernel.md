# Note 2166. The full-arithmetic beta-resolvent optimum is the symmetric kernel

## 1. Exact logarithm linear forms

For positive integers (a,b,c,n), put

\[
 I_n(a,b,c)=\int_0^1
 {t^{an}(1-t)^{bn}\over(1+t)^{cn+1}}\,dt.                  \tag{1.1}
\]

After (u=1+t), Laurent expansion gives

\[
 I_n=A_n\log2+B_n,qquad A_n\in\mathbf Z.                  \tag{1.2}
\]

Let

\[
 C=\max(c,a+b-c).                                          \tag{1.3}
\]

The ordinary integration denominators divide (D_{Cn}), where
(D_m=\operatorname{lcm}(1,\ldots,m)).  Negative Laurent powers also
produce powers of the endpoint (2).  The coefficient of (u^m) in
((u-1)^{an}(2-u)^{bn}) is divisible by
(2^{\max(bn-m,0)}); consequently the remaining fixed-prime charge is at
most

\[
 2^{(c-b)_+n}.                                             \tag{1.4}
\]

Thus the complete denominator entropy is

\[
 \boxed{E(a,b,c)=C+(c-b)_+\log2.}                          \tag{1.5}
\]

The fixed (2)-adic term in (1.5) is mandatory.  Omitting it produces the
incorrect larger value (log6) at (7:5:6).

## 2. Archimedean decay

Set

\[
 \Phi(t)={t^a(1-t)^b\over(1+t)^c},\qquad
 R(a,b,c)=-\log\max_{[0,1]}\Phi(t).                        \tag{2.1}
\]

Then (I_n\ll e^{-nR}), and the full arithmetic efficiency is

\[
 \mathcal E(a,b,c)={R(a,b,c)\over E(a,b,c)}.               \tag{2.2}
\]

## 3. Exact global optimum

Let

\[
 t_0=\sqrt2-1,qquad s=\log(1+\sqrt2).                     \tag{3.1}
\]

At (t_0),

\[
 -\log t_0=s,quad
 -\log(1-t_0)=s-\tfrac12\log2,quad
 \log(1+t_0)=\tfrac12\log2.                              \tag{3.2}
\]

First suppose (b\ge c), so (E=C).  Normalize (C=1).  Then
(c\le1) and (a+b\le c+1).  Evaluating at (t_0),

\[
\begin{aligned}
 R&\le s(a+b)-\tfrac12(b-c)\log2\\
  &\le s(c+1)\le2s.                                      \tag{3.3}
\end{aligned}
\]

If (b<c), put (delta=c-b>0) and normalize
(E=C+\delta\log2=1).  Again (a+b\le c+C) and (c\le C), so

\[
 R\le2sC+\tfrac12\delta\log2
 =2s-\delta\log2(2s-\tfrac12)<2s.                        \tag{3.4}
\]

Equality in (3.3) requires

\[
 a=b=c.                                                    \tag{3.5}
\]

For this symmetric packet the maximum occurs at (t_0) and equals
((\sqrt2-1)^2).  Therefore

\[
 \boxed{
 \sup_{a,b,c>0}\mathcal E(a,b,c)
 =2\log(1+\sqrt2)=1.762747\ldots,}                         \tag{3.6}
\]

attained by

\[
 \boxed{I_n^{\rm sym}=\int_0^1
 {t^n(1-t)^n\over(1+t)^{n+1}}\,dt.}                        \tag{3.7}
\]

Here (D_nB_n\in\mathbf Z); no extra exponential power of (2) remains.

## 4. Remaining quadratic content threshold

After the positive Ferrers derivative of Note 2165 removes one denominator
copy, a degree-(d) relation retains (d-1) copies.  For a Dirichlet
tangent defect (q^{-2}), the no-extra-content condition would require

\[
 \mathcal E>2(d-1).                                       \tag{4.1}
\]

The optimum (3.6) is below (2).  For a quadratic relation the additional
collective recovery fraction must satisfy

\[
 \boxed{
 \kappa>1-\log(1+\sqrt2)
 =0.118626\ldots.}                                        \tag{4.2}
\]

For general (d\ge2),

\[
 \boxed{
 \kappa>1-{\log(1+\sqrt2)\over d-1}.}                     \tag{4.3}
\]

The quadratic base case has therefore become a precise 11.9-percent Smith
content problem for the polarized symmetric Padé determinant.

## 5. Next target

Construct the Ferrers determinant from the exact forms (3.7), clear only
(D_n) per residual logarithm degree, and determine the asymptotic gcd of
its maximal minors.  Recovering more than (4.2) closes the denominator
entropy inequality for the quadratic two-logarithm packet; failure would
exhaust this entire one-variable beta-resolvent family by (3.6).

Run `python tools/check-note2166-full-arithmetic-beta-resolvent.py`.


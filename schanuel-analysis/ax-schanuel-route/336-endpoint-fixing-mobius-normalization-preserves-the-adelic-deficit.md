# Endpoint-fixing Mobius normalization preserves the adelic deficit

## The complete one-parameter normalization

Every rational Mobius transformation fixing both \(0\) and \(1\) has the
form

\[
\phi_\lambda(w)
=\frac{\lambda w}{1+(\lambda-1)w},
\qquad
\lambda\in\mathbb Q^\times.
\]

First take a nonzero integer \(\lambda\).  Pulling back the common-endpoint
logarithm gives

\[
\begin{aligned}
I_a(\phi_\lambda(w))
&=\frac12\log
\frac{a+\phi_\lambda(w)}{a-\phi_\lambda(w)}\\
&=\frac12\log
\frac{1+\left(\lambda-1+\lambda/a\right)w}
{1+\left(\lambda-1-\lambda/a\right)w}.
\end{aligned}
\]

The two logarithmic slopes are integral exactly when \(a\mid\lambda\).
For a general integer \(\lambda\), their reduced denominators have
exponential base

\[
d_a(\lambda)=\frac{a}{\gcd(a,\lambda)}.
\]

For the pair \(a=3,5\), the combined nonarchimedean base is therefore

\[
D(\lambda)
=\frac3{\gcd(3,\lambda)}
\cdot\frac5{\gcd(5,\lambda)}
=\frac{15}{\gcd(3,\lambda)\gcd(5,\lambda)}.
\]

The displayed separated form records the two independent prime costs;
the final expression is their product.

## The fully integral coordinate

The smallest positive \(\lambda\) eliminating both exponential
denominators is \(\lambda=15\).  In that coordinate,

\[
I_3(\phi_{15}(w))
=\frac12\log\frac{1+19w}{1+9w},
\]

and

\[
I_5(\phi_{15}(w))
=\frac12\log\frac{1+17w}{1+11w}.
\]

Thus all four logarithmic letters are integral.  The finite singularities
are

\[
-\frac1{19},\quad-\frac1{9},\quad
-\frac1{17},\quad-\frac1{11},
\]

while the artificial overconvergence cusp remains \(w=1\).

## Exact compensation at the archimedean place

Let

\[
R_{\rm big}
=\frac{12K(1/2)^2}{\pi}
=13.1306376913589\ldots
\]

be the enlarged universal-cover bound from note 335.  Since a conformal
radius transforms by the inverse absolute derivative at the base point,
the transformed upper bound is

\[
R_{\rm big}(\lambda)=\frac{R_{\rm big}}{|\lambda|}.
\]

Any CDT-type holonomy inequality must at least satisfy

\[
\frac{R_{\rm big}}{|\lambda|}>D(\lambda),
\]

even before the harmonic least-common-multiple denominators are charged.
But

\[
|\lambda|D(\lambda)
=15\frac{|\lambda|}
{\gcd(3,\lambda)\gcd(5,\lambda)}
\geq15.
\]

The inequality is impossible because

\[
R_{\rm big}=13.1306376913589\ldots<15.
\]

The four divisibility cases make the compensation transparent:

\[
\begin{array}{c|c|c}
\text{divisibility of }\lambda&D(\lambda)&
R_{\rm big}(\lambda)\text{ at the smallest }|\lambda|\\ \hline
3\nmid\lambda,\ 5\nmid\lambda&15&13.130637\ldots\\
3\mid\lambda,\ 5\nmid\lambda&5&4.376879\ldots\\
3\nmid\lambda,\ 5\mid\lambda&3&2.626127\ldots\\
15\mid\lambda&1&0.875375\ldots .
\end{array}
\]

Every row misses by the same basic factor \(15/R_{\rm big}\), before
additional denominator costs.

## Rational parameters and the remaining normalization question

For \(\lambda=u/v\) in lowest terms, the pullback slopes acquire the
additional denominator \(v\).  A small real value of \(|\lambda|\) can
increase the archimedean conformal radius, while the denominator of
\(\lambda\) contributes reciprocal growth at finite prime places.  The
product formula strongly suggests the same compensation, but a complete
optimization must include the reductions of all four slopes

\[
\frac{a(u-v)+u}{av},
\qquad
\frac{a(u-v)-u}{av}
\quad(a=3,5)
\]

simultaneously.  The theorem below is therefore stated for the integral
normalizations that actually produce an integral logarithmic alphabet;
the fully rational adelic optimization remains a separate finite-place
problem.

## Consequence

**THEOREM.**  No endpoint-fixing integral Mobius normalization of the
artificial-cusp packet can repair the radius inequality.  Removing a
\(3\)-adic or \(5\)-adic exponential denominator consumes at least the
same factor from the archimedean universal-cover radius, and the
residual comparison throughout this integral family is

\[
13.1306376913589\ldots<15.
\]

**BARRIER.**  The logarithmic deficit \(0.133101946\ldots\) in note 335
is not an artifact removable by an integral endpoint-fixing coordinate.

**TARGET.**  Any successful improvement must change the integral
structure or the differential packet, not merely its rational parameter.
It must lower the global adelic capacity of the \(3\)- and \(5\)-letters,
or enlarge the genuine continuation domain by removing monodromy rather
than moving its punctures.

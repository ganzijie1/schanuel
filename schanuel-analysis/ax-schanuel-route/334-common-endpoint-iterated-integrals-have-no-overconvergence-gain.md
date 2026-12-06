# Common-endpoint iterated integrals have no overconvergence gain

## An all-odd rational integral model

For \(a>1\), define

\[
I_a(z)=\int_0^z\frac{a\,dt}{a^2-t^2}
=\frac12\log\frac{a+z}{a-z}.
\]

It has the rational expansion

\[
I_a(z)=\sum_{n\geq0}
\frac{z^{2n+1}}{(2n+1)a^{2n+1}},
\]

and \(I_a(1)=\eta_a\).  Hence

\[
F(z)=I_3(z)\bigl(I_3(z)+I_5(z)\bigr)
\in\mathbb Q[[z]]
\]

satisfies

\[
F(1)=\eta_3(\eta_3+\eta_5)
=\eta_3\eta_2
=\frac14(\log2)(\log3).
\]

Equivalently, by the shuffle formula this value is a sum of depth-two
iterated integrals on

\[
\mathbb P^1\setminus\{\pm3,\pm5,\infty\}.
\]

This representation has two genuine advantages over the direct Legendre
packet: every differential form is defined over \(\mathbb Q\), and all
finite singularities lie at distance at least three from the origin.

## Rationality creates only an ordinary zero

Assume

\[
q=\eta_3\eta_2\in\mathbb Q
\]

and put

\[
G(z)=F(z)-q.
\]

Then \(G\in\mathbb Q[[z]]\) and \(G(1)=0\).  However, \(z=1\) is an
ordinary point of the connection.  More precisely,

\[
I_a'(z)=\frac{a}{a^2-z^2},
\]

so

\[
G'(1)
=\frac38(2\eta_3+\eta_5)+\frac5{24}\eta_3>0.
\]

Thus the hypothetical rational relation creates exactly one simple zero
at an ordinary algebraic point.

The nearest singularities of \(F\) are \(z=\pm3\).  Near either of them,
\(I_3\) has nontrivial logarithmic monodromy, and the term \(I_3^2\)
shows that \(F\), hence also \(G\), has nontrivial monodromy there.
Subtracting the constant \(q\) changes neither this monodromy nor the
radius of convergence:

\[
R_0(G)=R_0(F)=3.
\]

Therefore rationality of the endpoint value does not make \(G\)
overconverge through any singularity.

## Why amplification does not repair the defect

Taking \(G(z)^N\) creates a zero of order \(N\) at \(z=1\), but it also
multiplies the tensor degree, differential complexity, and coefficient
height by \(N\).  The new vanishing is therefore the formal power of one
ordinary zero, not an independent Hermite--Pade vanishing condition.
It has the same degree-critical defect as the cusp powers isolated in
note 306.

Similarly, changing the expansion center from \(0\) to \(1\) makes the
zero visible in the constant term but does not alter the logarithmic
singularities at \(\pm3,\pm5\).  No Borel--Polya or CDT holonomy
contradiction follows from a rational \(G\)-function having a rational
simple zero.

## Ax--Schanuel interpretation

The two logarithmic functions are

\[
2I_3(z)=\log\frac{3+z}{3-z},
\qquad
2I_5(z)=\log\frac{5+z}{5-z}.
\]

Their underlying rational functions have distinct zero and pole divisors,
so they have no nontrivial multiplicative relation in
\(\mathbb C(z)^\times/\mathbb C^\times\).  Functional logarithmic
Ax--Schanuel therefore sees the expected generic rank.  The assumed
relation \(F(1)=q\) is a condition at one ordinary fiber and produces no
positive-dimensional atypical component.  The functional theorem is
saturated rather than violated.

## Consequence

**BARRIER.**  Moving the target to common-endpoint rational iterated
integrals removes the near-cusp geometry, but it simultaneously removes
the overconvergence mechanism that converts a numerical relation into an
exceptional holonomic object.  The result is only a simple zero at an
ordinary point.

**TARGET.**  A useful iterated-integral construction must impose the
endpoint relation as cancellation of local monodromy at an actual
singularity, while retaining rational coefficients and a singularity
configuration with conformal radius large enough to beat the denominator
rate.  Ordinary endpoint evaluation at \(z=1\) is insufficient.


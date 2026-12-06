# The direct logarithm packet misses by only two point four percent

## A better integral alphabet

Define

\[
L_2(z)=\log(1+z),
\qquad
L_3(z)=\log(1+2z),
\qquad
F(z)=L_2(z)L_3(z).
\]

Then \(F\in\mathbb Q[[z]]\) and

\[
F(1)=(\log2)(\log3).
\]

For a putative rational value \(q=F(1)\), set

\[
J_q(z)=\int_0^z\frac{F(t)-q}{1-t}\,dt.
\]

The selected branch is holomorphic through \(z=1\).  A loop around
\(-1\) adds \(2\pi iL_3\) to \(F\), and a loop around \(-1/2\) adds
\(2\pi iL_2\).  Their values at \(1\) are nonzero.  Hence conjugate
branches of \(J_q\) retain logarithmic monodromy at \(1\): this is genuine
branch-selective overconvergence, exactly as in note 335.

Unlike the symmetric common-endpoint forms, the Taylor coefficients

\[
L_2(z)=\sum_{n\geq1}\frac{(-1)^{n+1}}n z^n,
\qquad
L_3(z)=\sum_{n\geq1}\frac{(-1)^{n+1}2^n}n z^n
\]

have no exponential finite-place denominator.  Only harmonic
denominators remain.

## Two exact prime layers

Write

\[
F(z)=\sum_{n\geq2}c_nz^n.
\]

For an odd prime \(p\), consider \(c_{p+1}\).  In its convolution sum,
only the terms with indices \(1,p\) have a denominator divisible by
\(p\).  Their sum is

\[
\frac{2^p+2}{p}.
\]

By Fermat's congruence,

\[
2^p+2\equiv4\pmod p,
\]

so

\[
v_p(c_{p+1})=-1.
\]

Next consider \(c_{2p}\).  The unique convolution term in which both
denominators are divisible by \(p\) has indices \(p,p\), and equals

\[
\frac{2^p}{p^2}.
\]

Every other term is \(p\)-integral.  Therefore

\[
v_p(c_{2p})=-2.
\]

Let \(D_N(F)\) clear all coefficients \(c_n\) with \(n\leq N\).  The two
valuation formulas imply

\[
\prod_{\substack{p\leq N-1\\p\ {\rm odd}}}p
\prod_{\substack{p\leq N/2\\p\ {\rm odd}}}p
\mid D_N(F).
\]

Writing \(\vartheta(x)=\sum_{p\leq x}\log p\), the prime number theorem
gives

\[
\liminf_{N\to\infty}\frac{\log D_N(F)}N
\geq
\lim_{N\to\infty}
\frac{\vartheta(N)+\vartheta(N/2)}N
=\frac32.
\]

The same lower bound applies to \(J_q\), independently of the rational
number \(q\).  Indeed, if

\[
J_q(z)=\sum_{n\geq1}j_nz^n,
\]

then

\[
(n+1)j_{n+1}-nj_n=c_n
\qquad(n\geq1).
\]

Any common denominator clearing the \(j_n\) also clears these integral
linear combinations.

## Exact universal-cover maximum

After the selected branch crosses \(1\), the remaining punctures are

\[
-1,\quad-\frac12,\quad\infty.
\]

This is already a thrice-punctured sphere, so its universal cover gives
the exact maximal derivative, not merely an enlarged-domain estimate.
The affine coordinate

\[
m=2(z+1)
\]

sends the punctures to \(0,1,\infty\) and the base point \(z=0\) to
\(m=2\).  Composing with \(m\mapsto1/m\) and using the standard
elliptic-integral formula at \(1/2\) gives

\[
R_{\rm cov}
=\frac{4K(1/2)^2}{\pi}
=4.37687923045295\ldots .
\]

Hence

\[
\log R_{\rm cov}
=1.47633596597362\ldots
<\frac32.
\]

Equivalently,

\[
e^{3/2}=4.48168907033806\ldots
>R_{\rm cov},
\]

and the exact logarithmic deficit is

\[
\frac32-\log R_{\rm cov}
=0.0236640340263816\ldots .
\]

The ratio is only

\[
\frac{e^{3/2}}{R_{\rm cov}}
=1.02394624899766\ldots .
\]

## Consequence

**THEOREM.**  The direct logarithm packet converts hypothetical
rationality of \((\log2)(\log3)\) into genuine branch-selective
overconvergence with an integral logarithmic alphabet.  Nevertheless,
the ordinary common-denominator holonomy inequality cannot prove the
irrationality: two unavoidable prime layers have rate at least \(3/2\),
strictly exceeding the exact universal-cover logarithmic radius.

**SIGNIFICANCE.**  This is substantially closer than the Legendre and
symmetric common-endpoint packets.  The remaining necessary gap is only
\(0.0236641\), about \(2.4\%\) multiplicatively.

**TARGET.**  The prime layers occur at the sparse coefficient positions
\(p+1\) and \(2p\).  A filtered evaluation-height argument that charges
these layers according to their actual rank profile, rather than through
one common denominator for every coefficient, needs a saving greater
than \(0.023665\) in logarithmic rate.  This is now the leading concrete
arithmetic target for proving

\[
(\log2)(\log3)\notin\mathbb Q.
\]


# Artificial monodromy cancellation misses the adelic radius by fourteen percent

## Turning the endpoint value into overconvergence

Keep

\[
F(z)=I_3(z)\bigl(I_3(z)+I_5(z)\bigr),
\qquad
F(1)=\eta_3\eta_2.
\]

For a rational number \(q\), define

\[
J_q(z)=\int_0^z\frac{F(t)-q}{1-t}\,dt.
\]

If the target value satisfies \(q=F(1)\in\mathbb Q\), then the selected
branch of the integrand is regular at \(t=1\), so the selected branch of
\(J_q\) is holomorphic through \(z=1\).

This cancellation is not merely an apparent singularity of the complete
monodromy packet.  A loop around \(3\) changes

\[
I_3\longmapsto I_3+c,\qquad c=\pm\pi i,
\]

and hence

\[
F\longmapsto
F+c(2I_3+I_5)+c^2.
\]

At \(z=1\), the imaginary part of the added value is nonzero because
\(2\eta_3+\eta_5>0\).  Similarly, a loop around \(5\) adds
\(cI_3\) to \(F\), which is nonzero at \(1\).  These conjugate branches
of \(J_q\) have logarithmic monodromy at \(1\).  Thus \(1\) is a genuine
singularity of the global packet even though the selected branch
overconverges through it.

This supplies exactly the orbit-sensitive mechanism missing from the
plain common-endpoint construction in note 334.

## The unavoidable nonarchimedean radii

At the prime \(3\),

\[
I_3(z)=\operatorname{arctanh}(z/3)
\]

has \(3\)-adic Taylor radius \(1/3\), while \(I_5\) has radius \(1\).
The logarithmic singularities at \(z=\pm3\) do not cancel in
\(F=I_3(I_3+I_5)\), so

\[
R_3(F)=\frac13.
\]

At the prime \(5\), \(I_3\) has radius \(1\), \(I_5\) has radius \(1/5\),
and the logarithmic singularities at \(z=\pm5\) remain in \(F\).  Hence

\[
R_5(F)=\frac15.
\]

The factors \(1/(1-z)\), subtraction of a fixed rational \(q\), and one
formal integration do not change either exponential radius: \(1-z\) is a
unit on both smaller \(p\)-adic discs, and division by the coefficient
index contributes only \(p^{O(\log n)}\).  Therefore

\[
R_3(J_q)=\frac13,\qquad R_5(J_q)=\frac15.
\]

Let \(d_N\) be any positive integer clearing the first \(N\) Taylor
coefficients of \(J_q\).  The Cauchy--Hadamard formula at the two primes
gives

\[
\log d_N\geq N\log3+N\log5-o(N)
=N\log15-o(N).
\]

Thus the denominator type already has rate

\[
\tau_{\rm exp}\geq\log15=2.70805020110221\ldots,
\]

before charging the harmonic denominators introduced by the three
integrations.

## A universal-cover upper bound

The selected branch crosses \(1\), while the genuine remaining finite
singularities are \(\pm3,\pm5\).  Enlarge its continuation domain by
forgetting the punctures \(\pm5\):

\[
\Omega_{\rm big}=\mathbb P^1\setminus\{-3,3,\infty\}.
\]

Any covering usable for the actual packet has derivative at \(0\) no
larger than the universal-cover conformal radius of this larger domain.
The affine coordinate

\[
m=\frac{z+3}{6}
\]

sends the punctures to \(0,1,\infty\) and the base point to \(m=1/2\).
The standard elliptic-integral formula therefore gives

\[
R_{\rm cov}(\Omega_{\rm big},0)
=6\frac{8(1/2)(1/2)K(1/2)^2}{\pi}
=\frac{12K(1/2)^2}{\pi}
=13.1306376913589\ldots .
\]

Consequently

\[
\log R_{\rm cov}
=2.57494825464173\ldots
<\log15,
\]

with exact logarithmic deficit

\[
\log\frac{15}{R_{\rm cov}}
=0.133101946460482\ldots .
\]

The necessary CDT inequality

\[
|\varphi'(0)|>e^\tau
\]

already fails for the exponential denominator component alone:

\[
13.130637691\ldots<15.
\]

The actual domain is smaller and the omitted least-common-multiple
denominators only worsen the inequality.

## Consequence

**THEOREM.**  The artificial-kernel construction converts hypothetical
rationality of \((\log2)(\log3)\) into genuine branch-selective
overconvergence at \(z=1\), but no holonomy argument based on this packet
can satisfy the basic analytic--arithmetic radius inequality.  It misses
before any harmonic denominator cost is counted.

**INTERPRETATION.**  Unlike the previous dead ends, the failure is
quantitatively narrow:

\[
\frac{15}{R_{\rm cov}}=1.142361\ldots .
\]

The construction has the correct monodromy logic.  Its defect is the
simultaneous \(3\)-adic and \(5\)-adic scaling cost of the common-endpoint
coordinates.

**TARGET.**  Preserve the kernel cancellation at the artificial cusp
while replacing the forms \(a\,dz/(a^2-z^2)\) by an integral lattice whose
combined nonarchimedean capacity is below the relevant universal-cover
radius.  A gain exceeding \(0.133102\) in logarithmic rate would cross the
first necessary threshold, although the harmonic denominator and
functional-rank costs would still remain.


# Monodromy invariants at the nearest cusp forget the target

## The ordered depth-two packet

Put

\[
x(z)=\log(1+z),
\qquad
y(z)=\log(1+2z),
\]

and define

\[
a(z)=\int_0^z x(t)\,dy(t),
\qquad
b(z)=\int_0^z y(t)\,dx(t).
\]

Shuffle gives

\[
a+b=xy.
\]

Let \(T=2\pi i\), and let \(M_2\) denote positive monodromy around the
nearest genuine puncture \(z=-1/2\).  The function \(x\) is regular there,
while

\[
M_2(y)=y+T.
\]

Writing

\[
x_* = x(-1/2)=\log(1/2)=-\log2,
\]

residue calculation gives

\[
M_2(a)=a+Tx_*.
\]

The shuffle relation then gives

\[
M_2(b)=b+T(x-x_*).
\]

These formulas display exactly what is required to remove the nearest
singularity: one must cancel a translation whose constant slope is
\(-\log2\).

## Linear cancellation already loses the product

Consider an algebraic-coefficient linear combination of

\[
a,b,xy,y,x,1.
\]

Its monodromy difference is a linear combination of \(x\), \(x_*\), and
\(1\).  Since \(x_*=-\log2\) is transcendental, cancellation over
\(\overline{\mathbb Q}\) forces the coefficients of the \(y\)-dependent
depth-two part to reduce to the shuffle identity

\[
a+b-xy=0.
\]

The surviving nonzero functions depend only on \(x\) and constants.  In
particular no such linear cancellation retains \(xy\).

## The full invariant ring

The same conclusion holds for polynomial determinants and exterior-power
constructions, not only linear combinations.

Use \(x,y,a\) as coordinates, eliminating \(b=xy-a\).  The Zariski closure
of the integer monodromy powers is the additive-group action

\[
s:(x,y,a)\longmapsto(x,y+s,a+s x_*).
\]

Its infinitesimal derivation is

\[
N=\frac{\partial}{\partial y}
+x_*\frac{\partial}{\partial a}.
\]

Let

\[
P\in\overline{\mathbb Q}[x,y,a]
\]

be invariant.  Then

\[
\frac{\partial P}{\partial y}
+x_*\frac{\partial P}{\partial a}=0.
\]

Both partial derivatives have coefficients in
\(\overline{\mathbb Q}\).  Since \(x_*\) is transcendental over
\(\overline{\mathbb Q}\), the identity forces

\[
\frac{\partial P}{\partial y}=0,
\qquad
\frac{\partial P}{\partial a}=0.
\]

Therefore

\[
\overline{\mathbb Q}[x,y,a]^{M_2}
=\overline{\mathbb Q}[x].
\]

The standard algebraic independence of the reduced hyperlogarithmic words
ensures that this abstract invariant calculation applies to the function
packet itself.

## Why the hypothetical rationality does not repair it

At \(z=1\), the hypothesis is

\[
x(1)y(1)=q\in\mathbb Q.
\]

One can formally cancel the monodromy of \(a\) by

\[
a-x_*y,
\]

but its coefficient \(x_*=-\log2\) is not algebraic.  Replacing
\(x_*y(1)=-q\) uses the endpoint value \(y(1)=\log3\) in the denominator
or as a transcendental coefficient.  Either operation destroys the
number-field lattice required for the product formula.

A bivariate trick does not help: multiplying the monodromy coefficient by
a function that vanishes only at the target endpoint produces a term of
the form

\[
(w-1)\log(z+1/2),
\]

which is not holomorphic in a neighborhood of the joint point.  Genuine
analytic continuation across the divisor requires the coefficient to
vanish identically, returning to the invariant-ring calculation above.

## Consequence

**THEOREM.**  In the natural depth-two hyperlogarithmic packet, every
polynomial monodromy invariant over \(\overline{\mathbb Q}\) at the nearest
puncture \(-1/2\) belongs to \(\overline{\mathbb Q}[\log(1+z)]\).  It
forgets both the second logarithm and their product.

**BARRIER.**  Exterior powers, Wronskians, and determinant
single-valuedization cannot enlarge the analytic domain while retaining
the rationality information \(\log2\log3=q\).  The only cancellation that
does retain it requires the forbidden transcendental coefficient
\(-\log2\).

**TARGET.**  Analytic improvement must come from a genuinely arithmetic
orbit-propagation theorem, not from taking monodromy invariants of the
existing packet.  Such a theorem would convert the nonzero monodromy
difference itself into a second algebraic relation, exactly as required by
the finite period grid in Note 350.

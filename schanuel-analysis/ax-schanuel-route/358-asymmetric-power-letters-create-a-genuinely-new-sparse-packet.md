# Asymmetric power letters create a genuinely new sparse packet

## The family

For positive integers \(d,e\), put

\[
X_d(z)=\log(1+z^d),
\qquad
Y_e(z)=\log(1+2z^e),
\]

and

\[
F_{d,e}(z)=X_d(z)Y_e(z).
\]

At the same rational endpoint,

\[
F_{d,e}(1)=\log2\log3.
\]

Thus hypothetical rationality again creates the artificial-cusp function

\[
J_{q;d,e}(z)=
\int_0^z\frac{F_{d,e}(t)-q}{1-t}\,dt.
\]

When \(d\ne e\), this is not a common rational pullback of the direct
packet and is not covered by the coordinate invariance arguments of Notes
336 and 348.

## Exact coefficient support

The product coefficients are

\[
[z^n]F_{d,e}
=
\sum_{\substack{k,l\geq1\\dk+el=n}}
\frac{(-1)^{k+l}2^l}{kl}.
\]

Let

\[
m=\min(d,e).
\]

### First prime layer

Assume first that \(d<e\).  At

\[
n=dp+e
\]

the summand \((k,l)=(p,1)\) has a simple \(p\)-denominator.  No summand
with \(l=p\) can occur, because its least possible degree is \(ep+d>dp+e\).
All other positive solutions have \(1\leq k<p\) and \(1\leq l<p\) for all
sufficiently large \(p\).  Hence

\[
v_p([z^{dp+e}]F_{d,e})=-1.
\]

For \(e<d\), the symmetric argument at \(n=ep+d\) uses the unique term
\((k,l)=(1,p)\).  If \(d=e\), the two endpoint terms at
\(n=d(p+1)\) have residue proportional to

\[
2+2^p\equiv4\pmod p,
\]

so the same valuation holds for \(p\geq5\).

### Second prime layer

At

\[
n=(d+e)p,
\]

the term \((k,l)=(p,p)\) has a double \(p\)-denominator.  It is the unique
positive solution for which both indices are divisible by \(p\): writing
\(k=ap,l=bp\) would give

\[
d(a-1)+e(b-1)=0,
\]

whose only positive integral solution is \(a=b=1\).  Terms with only one
index divisible by \(p\) cannot cancel a double pole.  Therefore

\[
v_p([z^{(d+e)p}]F_{d,e})=-2
\]

for every sufficiently large odd prime.

## Mandatory denominator rate

The two layers force the common denominator of the product coefficients up
to degree \(N\) to have logarithmic rate at least

\[
\tau^{(F)}_{d,e}
\geq
\frac1{\min(d,e)}+\frac1{d+e}.
\]

This is strictly smaller than \(3/2\) when either exponent exceeds one.
Artificial integration and differential closure add further filtered
costs, but the product layer itself has genuinely become sparser.

## Analytic domain

The genuine punctures are

\[
S_{d,e}=
\{z:z^d=-1\}
\cup
\{z:z^e=-1/2\}
\cup\{\infty\}.
\]

Let \(R_{d,e}\) be the conformal radius at \(0\) of
\(\mathbb P^1\setminus S_{d,e}\).  Any useful artificial-cusp estimate is
bounded above by \(\log R_{d,e}\).

On the diagonal \(d=e=g\), the packet is the common pullback under
\(z\mapsto z^g\).  Green-function functoriality gives

\[
\log R_{g,g}=\frac1gL_{\max},
\]

while

\[
\tau^{(F)}_{g,g}=\frac{3}{2g}.
\]

The old deficit is therefore divided by \(g\) but keeps the same sign.
No diagonal power substitution can work.

For \(d\ne e\), no common pullback exists.  The arithmetic sparsity and
the hyperbolic penalty from the \(d+e\) punctures must be compared
directly.  Pairwise thrice-punctured supersets are too coarse to decide the
sign; an actual accessory-parameter or hyperbolic-metric computation is
required.

## Consequence

**THEOREM.**  The asymmetric family retains the exact target and has
mandatory odd-prime product cost
\(1/\min(d,e)+1/(d+e)\).  It is not equivalent to the direct packet by a
common algebraic pullback.

**BARRIER.**  The diagonal subfamily preserves the original deficit
exactly.  Increasing exponents also increases the number and rank of
genuine singularities, so sparse coefficients alone do not prove a gain.

**LIVE TARGET.**  Compute rigorous conformal radii and filtered holonomy
costs for coprime asymmetric pairs \((d,e)\), beginning with
\((1,2),(1,3),(2,3)\).  A pair is viable only if its full vector-packet
analytic numerator exceeds the artificial-integration and two-layer
arithmetic cost.  Unlike the preceding pullback and invariant constructions,
this comparison is not yet decided by a structural no-go theorem.

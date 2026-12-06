# Orbit-matched norms recover degree but not strict slope

## Status

`THEOREM` for norms of line-bundle sections on finite curve covers.
`BARRIER` for obtaining strict adelic slope from sheet matching,
asymmetric multiplicities, or ramification alone.

## 1. Norm and divisor preserve the full ledger

Let \(\pi:X\to Y\) be a finite flat map of smooth curves over a number
field, of degree \(D\), and let \(s\) be a nonzero rational section of a
line bundle \(L\) on \(X\).  Its norm satisfies

\[
 \operatorname{div}(N_\pi s)=\pi_*\operatorname{div}(s).
\]

Consequently, at a closed point \(y\),

\[
 \operatorname{ord}_y(N_\pi s)
 =\sum_{x\mid y}f(x/y)\operatorname{ord}_x(s).
\]

For compatible metrics one likewise has, at every place,

\[
 \log\|N_\pi s(y)\|_v
 =\sum_{x\mid y}\log\|s(x)\|_v.
\]

Thus matching all complex sheets adds all their vanishing orders, but the
same sum appears in the norm divisor and metric.  In particular, if the
orders at a fiber are \(m_j\ge0\), then

\[
 \sum_jm_j\le\deg L.
\]

## 2. Exact model

For \(\pi(z)=z^D\), take

\[
 F_N(z)=(z^D-\theta)^N.
\]

At every sheet above \(\beta\), its value is \((\beta-\theta)^N\), and

\[
 N_\pi(F_N)(\beta)=(\beta-\theta)^{ND}.
\]

The complex gain has exponent \(ND\), while the polynomial degree and
the chordal Green-height cost are also multiplied by \(D\).  More
generally,

\[
 \operatorname{Res}_z(z^D-\beta,F(z))
 =\prod_{z_j^D=\beta}F(z_j)
\]

has vanishing order equal to the sum of the sheet orders, which is at
most \(\deg F\).  Unequal multiplicities do not improve the ratio.

## 3. Ramification is neutral

If local parameters satisfy \(u=v^e\) and \(s\sim v^m\), one analytic
branch displays a fractional base order \(m/e\).  The norm over all local
conjugates is a unit times \(u^m\): the factor \(e\) is not gained.  If
\(s\) is itself a pullback of \(u^M\), both its vanishing order and its
line-bundle degree acquire the same factor \(e\).

Therefore ramification, residue degrees, and asymmetric sheet weights
all obey the same pushforward-divisor identity.

## 4. Consequence for the circuit cover

Matching every conjugate collision sheet can remove the degree dilution
caused by using only one selected sheet.  It restores the ratio to one,
not above one.  If the collision center is transcendental, the analytic
residual is not an algebraic section and no number-field norm exists; an
algebraic approximation restores the norm together with its Liouville
height cost.

`BARRIER.` Any two-center determinant whose smallness comes only from
vanishing of an algebraic section on matched fibers satisfies

\[
 \text{total matched multiplicity}
 \le \text{norm-line degree}.
\]

A strict inequality in the useful direction must therefore come from a
second mechanism: a genuine finite Smith index, an enlarged analytic
continuation radius, or an arithmetic identity that shares source
constraints without increasing the norm-line degree.  Orbit matching is
necessary for avoiding dilution in some constructions, but it is not the
missing strictness by itself.


# Note 1588. Exponential p-curvature is translation-blind and survives every separable cover

## 1. Question and verdict

Consider

\[
 G_n=\mathbb G_a^n\times\mathbb G_m^n,
 \qquad D_i=\partial_{a_i}+b_i\partial_{b_i},
 \qquad \mathcal D=\langle D_1,\ldots,D_n\rangle .            \tag{1.1}
\]

Note 1474 computed that \(\mathcal D\) is not restricted-power closed in
characteristic \(p\).  The present note closes the two possible loopholes
needed for the minimal-point route.

1. The obstruction is independent of the leaf constant.  The standard
   exponential leaf \(b=e^a\) and every translate \(b=c e^a\) have exactly
   the same reduction and the same nonzero p-curvature.
2. A fixed generically finite characteristic-zero cover cannot remove the
   obstruction.  At almost every prime its reduction is generically
   separable, and nonzero p-curvature survives separable pullback.  Only a
   purely inseparable Frobenius pullback kills it; such a cover depends on
   \(p\), collapses the additive differential, and is not the reduction of
   one fixed separable number-field cover.

Therefore Bost's algebraic-leaf theorem does not apply to the exponential
leaves, at any positive-density set of primes.  This is a strict no-go for
the direct p-closed-foliation route.  Bost's more general formal-germ
criterion remains conditionally available only if one proves its adelic
size summability by a different argument.

## 2. Restricted p-th power of the distribution

Over

\[
 R_p=\mathbb F_p[a_1,\ldots,a_n,b_1^{\pm1},\ldots,b_n^{\pm1}],
\]

write \(A_i=\partial_{a_i}\) and \(E_i=b_i\partial_{b_i}\).  They commute.
On Laurent monomials,

\[
 A_i^p=0,\qquad E_i^p=E_i.
\]

Consequently

\[
                 D_i^{[p]}=D_i^p=E_i.                        \tag{2.1}
\]

The vector \(E_i\) is not in \(\mathcal D\): comparison of the
\(\partial_{a_j}\)-coefficients in
\(E_i=\sum f_jD_j\) forces all \(f_j=0\).  Thus

\[
 D_i^{[p]}\bmod\mathcal D
 =E_i\bmod\mathcal D=-\partial_{a_i}\bmod\mathcal D\ne0.     \tag{2.2}
\]

This fails at every prime, not merely at an exceptional set.  Moreover the
smallest restricted-power-closed distribution containing \(\mathcal D\)
is all of \(T_G\): it contains \(E_i=D_i^{[p]}\), hence also
\(\partial_{a_i}=D_i-E_i\), for every \(i\).  Enlarging the foliation to
make it p-closed therefore makes its only leaf the whole ambient group and
forgets the exponential incidence.

## 3. The equivalent rank-one connection calculation

The equation of one exponential coordinate is

\[
                         db=b\,da.
\]

It is the horizontal equation for the rank-one connection

\[
                         \nabla=d-da.                         \tag{3.1}
\]

For \(\partial=\partial_a\) in characteristic \(p\),

\[
 \nabla_\partial=\partial-1,qquad \partial^{[p]}=0,
\]

and hence

\[
 \boxed{\psi_p(\partial)
 =\nabla_\partial^p-\nabla_{\partial^{[p]}}=-1.}               \tag{3.2}
\]

The sign is also nonzero at \(p=2\).  Formula (3.2) is the connection form
of (2.2).

A gauge transformation conjugates p-curvature, so it cannot turn (3.2)
into zero.  In rank one conjugation changes nothing.  Likewise, embedding
this connection as a subconnection of a larger connection does not help:
zero p-curvature of the larger connection would restrict to zero on the
subconnection.  Tensoring with the inverse connection does give the
trivial connection, but its horizontal invariant is constant and no
longer remembers the original exponential factor.

## 4. Why no exponential formal leaf survives reduction

Suppose \(y(t)=\sum_{k\ge0}c_kt^k\in\mathbb F_p[[t]]\) satisfies
\(y'=y\).  Coefficient comparison gives

\[
                       (k+1)c_{k+1}=c_k.                      \tag{4.1}
\]

For \(0\le k<p-1\), this determines
\(c_k=c_0/k!\).  At \(k=p-1\), however, (4.1) says

\[
                         0=c_{p-1}={c_0\over(p-1)!}.
\]

Thus \(c_0=0\).  Repeating the same argument in every block shows that the
only formal solution is zero.  In particular there is no formal solution
through a point with \(b_0\ne0\).  The obstruction appears exactly at jet
order \(p\), independently of \(b_0\).

This also shows directly why the truncated exponential through any
algebraic centre exists only through order \(p-1\).  The initial value
changes all coefficients by the same scalar but cannot change the failed
recurrence at order \(p\).

## 5. Standard anchor and translates are indistinguishable mod p

Over characteristic zero every leaf is

\[
                     b=c\exp(a),                              \tag{5.1}
\]

or, locally at \((a_0,b_0)\),

\[
                     b=b_0\exp(a-a_0).                        \tag{5.2}
\]

Both the algebraic distribution (1.1) and the connection (3.1) are
independent of \(c,a_0,b_0\).  The constant is initial data, not a
coefficient of the differential equation.  Therefore restricted powers,
p-curvature, factorial denominators, and the order-\(p\) obstruction are
identical for the anchored leaf \(c=1\) and for every translate.

In particular reduction cannot detect the analytic equality
\(b_0=\exp(a_0)\).  It sees only an algebraic initial value and the same
non-p-closed differential equation.  Thus replacing the anchored point by
an algebraic translate, as in Notes 1581--1583, does not improve the
p-curvature hypothesis.

## 6. Separable covers do not kill the obstruction

Pull (3.1) back along \(a=f(z)\).  For
\(\theta=\partial_z\),

\[
                  \nabla_\theta=\partial_z-f'(z).
\]

In characteristic \(p\), the rank-one Jacobson formula gives

\[
 (\partial_z-f')^p
 =\partial_z^p-(f')^p-\partial_z^{p}f
 =-(f')^p,                                                     \tag{6.1}
\]

because \(\partial_z^p=0\) on \(\mathbb F_p(z)\).  Hence

\[
                        \psi_p(\partial_z)=-(f')^p.           \tag{6.2}
\]

If the cover is generically separable, then \(f'\ne0\), so (6.2) remains
nonzero.  Equivalently, on the generic etale locus p-curvature simply
pulls back, and a faithfully flat pullback cannot annihilate the scalar
\(-1\).

If \(f(z)=z^p\), then \(f'=0\) and the pulled-back form \(da\) vanishes.
The connection becomes trivial.  This is not a repair of the original
leaf: the map is purely inseparable and annihilates the additive tangent
direction.  A fixed generically finite map in characteristic zero is
generically separable modulo all but finitely many primes.  Therefore no
single number-field cover can specialize to this Frobenius repair for
almost every \(p\).  Using a different degree-\(p\) inseparable cover at
each prime supplies neither one global arithmetic model nor the uniform
height and degree bounds required by Bost's theorem.

The same argument rules out adjoining an algebraic horizontal solution
over a finite separable extension: such a solution would gauge-trivialize
the rank-one connection there, contradicting the nonzero pulled-back
p-curvature.

## 7. Exact no-go and conditional bridge

**Direct Bost no-go.**  The exponential distribution is not p-closed at
any prime.  Its restricted closure is the full tangent bundle.  The
associated rank-one connection has scalar p-curvature \(-1\), invariant
under translation, gauge, and every generically separable cover.
Therefore the p-closed-foliation hypothesis in Bost's algebraic-leaf
criterion cannot be obtained by choosing the standard anchor, translating
the leaf, taking a fixed finite cover, or adding a connection that retains
the original one as a subconnection.

There are only two conditional exits.

1. Prove the Bombieri/Bost adelic size summability for the desired formal
   saturation directly, without deriving it from vanishing p-curvature.
   Note 1474 identifies the required improvement from the nonsummable
   \(\log p/(p-1)\) cost to a summable prime cost.
2. Construct a genuinely different arithmetic object with zero
   p-curvature whose algebraization descends, with controlled degree and
   height, to the original anchored exponential incidence.  A
   prime-dependent Frobenius pullback does not meet this requirement; the
   descent must restore the killed additive direction and distinguish
   \(c=1\) from arbitrary translates.

The second condition is deliberately strong: without the descent and
anchor recovery, zero p-curvature algebraizes only a Frobenius-trivialized
object and proves nothing about Schanuel's incidence.

The checker tools/check-exponential-pcurvature-translation-cover.py
verifies (2.1) on Laurent monomials, the scalar connection curvature, the
order-p recurrence failure for every nonzero initial value, persistence
under separable polynomial pullbacks, vanishing under Frobenius pullback,
and fullness of the restricted closure.

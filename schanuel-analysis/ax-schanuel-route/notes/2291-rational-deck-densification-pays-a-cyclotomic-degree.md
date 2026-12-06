# Rational deck densification pays a cyclotomic degree

Integer deck shifts preserve the multiplicative coordinates but do not
approach the identity.  A tempting way to manufacture the tangent required
in Note 2288 is to use rational shifts
\[
 b\longmapsto b+\frac{T}{\ell}v,
 \qquad
 e^b\longmapsto \zeta_\ell^v e^b,
 \qquad \zeta_\ell=e^{T/\ell},                         \tag{1}
\]
and let the prime `ell` tend to infinity.  Every point in (1) is again an
exponential counterexample with the same transcendence degree.  However,
the comparison acquires an unavoidable cyclotomic degree.

Let
\[
 F=\mathbb Q(T,b,e^b).
\]
This is a finitely generated field over `Q`, so its relative algebraic
constant field
\[
 K=F\cap\overline{\mathbb Q}
\]
is a number field.  For every prime `ell`,
\[
 [F(\zeta_\ell):F]
 =[K(\zeta_\ell):K]
 =\frac{[\mathbb Q(\zeta_\ell):\mathbb Q]}
 {[K\cap\mathbb Q(\zeta_\ell):\mathbb Q]}
 \geq\frac{\ell-1}{[K:\mathbb Q]}.                    \tag{2}
\]
The first equality uses the fact that `K` is algebraically closed in `F`;
equivalently, a finite constant extension is linearly disjoint from the
regular extension `F/K`.  The inequality alone also follows from the
intersection formula and is the part needed here.

If `v in Z^r` is primitive, choose integers `c_i` with
`sum_i c_i v_i=1`.  From the old and shifted multiplicative coordinates
one recovers
\[
 \prod_i\left(\frac{\zeta_\ell^{v_i}e^{b_i}}
 {e^{b_i}}\right)^{c_i}=\zeta_\ell.                    \tag{3}
\]
Thus any algebraic comparison object simultaneously containing the
original point and its `T/ell` shift contains the full cyclotomic extension
in (2).  For all sufficiently large primes its degree grows at least
linearly in `ell`.

This gives an exact dichotomy:

* integer shifts have bounded field of definition but no infinitesimal
  limit;
* rational shifts converge to the identity, but their algebraic comparison
  degree grows like the inverse step size.

Therefore a naive limiting argument cannot turn rational deck returns into
the rational tangent of Note 2288 at bounded arithmetic cost.  A successful
multi-level theta determinant would have to cancel this cyclotomic orbit
collectively (for example by a trace/norm complex with unit determinant),
not select one root of unity branch.  This is the precise denominator/field
degree obstruction behind the earlier informal `p`-adic gap.

The estimate does not rule out such a collective cancellation, and it does
not prove the rational-kernel assertion.

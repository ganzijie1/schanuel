# There is no integral formal logarithm on the ordinary period torsor

## Status

`THEOREM`: the multiplicative and additive one-dimensional formal groups are
not isomorphic over `Z_p` for any prime `p`; the normalized characteristic-
zero comparison is uniquely `log(1+F)` and its denominators are unavoidable.
`QUALIFICATION`: the logarithm becomes integral in a chosen divided-power
ideal, but then it is a coordinate on a PD thickening, not on the ordinary
integral framed-period torsor.  `CONSEQUENCE`: the Yoneda module of Notes
508--509 can be formed with `mu_exp=c dot H` only after constructing and
auditing a common PD/regulator realization; one cannot simply declare
`H=log(1+F)` to lie in `Z[[F]]`.

## 1. The two formal groups

Over a ring `A`, write

\[
 \widehat{\mathbf G}_a(X,Y)=X+Y,
 \qquad
 \widehat{\mathbf G}_m(X,Y)=X+Y+XY.                            \tag{1.1}
\]

Their `p`-series are

\[
 [p]_a(T)=pT,
 \qquad
 [p]_m(T)=(1+T)^p-1.                                          \tag{1.2}
\]

An integral formal logarithm with a primitive tangent would be a series
`phi(T) in Z_p[[T]]` satisfying

\[
 \phi(X+Y+XY)=\phi(X)+\phi(Y),
 \qquad\phi'(0)\in\mathbf Z_p^\times.                          \tag{1.3}
\]

## 2. The height obstruction

### Theorem 2.1

No series satisfying (1.3) exists for any prime `p`.

### Proof

Compatibility with multiplication by `p` would give

\[
 \phi((1+T)^p-1)=p\phi(T).                                    \tag{2.1}
\]

Reduce modulo `p`.  The binomial theorem gives

\[
 (1+T)^p-1=T^p
\]

in `F_p[[T]]`, while the right side of (2.1) becomes zero.  If
`bar phi(T)=uT+O(T^2)` with `u!=0`, then

\[
 \bar\phi(T^p)=uT^p+O(T^{2p})\ne0,                             \tag{2.2}
\]

a contradiction.  QED.

Equivalently, `G_a` has infinite formal height in characteristic `p`, while
`G_m` has height one.  This is not a problem removable by a different
integral coordinate with unit derivative.

## 3. Characteristic zero forces the usual logarithm

Over a `Q`-algebra, differentiate the homomorphism identity in `Y` at
`Y=0`.  A normalized homomorphism `phi'(0)=1` satisfies

\[
 (1+T)\phi'(T)=1.                                              \tag{3.1}
\]

Therefore

\[
 \phi(T)=\log(1+T)
 =\sum_{n\ge1}{(-1)^{n+1}\over n}T^n.                         \tag{3.2}
\]

The coefficients show the same obstruction directly: for every prime `p`,
the coefficient of `T^p` is `1/p` up to sign.  Hence there is no single
ordinary power-series ring over `Z` in which the normalized logarithm is an
integral coordinate.

## 4. What a PD logarithm really changes

Let `(A,I,gamma)` be a divided-power ring and let `F in I`.  Since

\[
 F^n=n!F^{[n]},
\]

the logarithm can be written integrally as

\[
 \log_{\rm PD}(1+F)
 =\sum_{n\ge1}(-1)^{n+1}(n-1)!F^{[n]}.                         \tag{4.1}
\]

Thus PD structure genuinely solves the coefficient-denominator problem.
It does so by adding extra structure and extra divided-power coordinates.
It does not produce an element of the ordinary ring `Z[[F]]`.

A map out of the universal PD envelope exists only after the target is
equipped with a compatible PD ideal containing the image of `F`.  An
arbitrary finite-place specialization of a framed period coefficient has no
such canonical ideal.  At the complex comparison point `F=0`, the formal PD
completion exists, but that alone supplies neither finite-place comparison
points nor an adelic product formula.

Moreover a PD envelope can have new `p`-torsion or fail the ordinary
Noetherian/domain hypotheses used in Notes 505 and 508.  After passing to it,
one must recheck that `p` and `mu_exp` are nonzerodivisors and recompute the
Ext group; the formula `A/(p,mu)` cannot simply be imported from an ordinary
regular ring.

## 5. Why the multiplicative coordinate is not an automatic substitute

The framed exponential motive supplies the multiplicative coefficient

\[
 F_i=y_i\exp(-x_i)-1.                                         \tag{5.1}
\]

Its vanishing is the correct selected sheet condition.  One might try to
avoid logarithms by replacing

\[
 \mu_H=c\mathbin{\cdot}\log(1+F)
\]

with `mu_F=c dot F`.  They have the same linear term, but in the defect-one
circuit that linear term vanishes.  The quadratic correction is then
essential:

\[
 \operatorname {in}_2(c\mathbin{\cdot}F)
 =\operatorname {in}_2(c\mathbin{\cdot}H)
 +\frac12\sum_i c_i(dH_i)^2,                                  \tag{5.2}
\]

as computed in Note 491.  Thus `c dot F` is not an integral renaming of the
same secondary residual.  It changes the Hessian carrier used by the
exceptional-intersection argument.

## 6. Three well-typed possibilities

There is also a discreteness obstruction to the first possibility.  Over a
connected reduced base `S`,

\[
 \operatorname {Hom}_S(\mathbf G_m^n,\mathbf G_m)\simeq\mathbf Z^n. \tag{6.1}
\]

Indeed a group-like unit in
`O_S[t_1^(+-1),...,t_n^(+-1)]` is a Laurent monomial
`t_1^(a_1)...t_n^(a_n)`; the counit forces its scalar coefficient to be one,
and connectedness makes the integer exponent vector locally constant.  Thus
an algebraic multiplicative contraction can use only fixed integer
characters.

The circuit cofactor entries `c_i` are moving algebraic functions on the
base, not a locally constant integer vector.  Hence there is no algebraic
character

\[
 (1+F_i)_i\longmapsto\prod_i(1+F_i)^{c_i}                     \tag{6.2}
\]

integrating the cofactor contraction.  Formal `p`-adic characters can allow
constant exponents in `Z_p`, but still do not allow arbitrary moving
cofactor functions without reintroducing binomial denominators and base
derivative terms.

The formal-group theorem leaves only three routes:

1. work multiplicatively with the `F_i` and rebuild the cofactor/secondary
   carrier using the formal group law rather than additive logarithms;
2. construct prime-dependent PD or prismatic realizations and prove that
   their Yoneda classes, lattices, and metrics form one compatible adelic
   system; or
3. construct a regulator/motivic class whose complex and finite
   realizations are logarithms, without requiring the logarithm itself to be
   an ordinary integral scalar.

The first route must abandon a direct character interpretation and absorb
both the discreteness obstruction (6.1) and the nonzero quadratic correction
(5.2).  The
second must control PD torsion and compare different primes.  The third is
exactly the missing morphism problem of Note 502 and cannot be obtained from
a framed period coefficient alone.

## 7. Refined target for the Ext transmitter

The formal module

\[
 \mathbf Z_p[[\mu]]/(p\mu)
\]

of Note 509 is valid.  The unsupported step is the proposed specialization
`mu -> c dot log(1+F)` into an ordinary integral period ring.  A valid
specialization must instead provide one of:

* a PD ring in which (4.1) is defined and `p,mu` satisfy the hypotheses of
  the Ext calculation;
* an integral multiplicative replacement whose secondary initial form is
  proved to match the circuit carrier; or
* a regulator extension whose realization realizes the primitive Ext vector
  directly.

Until such an object is built, the universal Yoneda deformation proves that
the local module theory is unobstructed, but not that the exponential period
defines its parameter over a common adelic base.

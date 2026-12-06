# Retaining the Tate parameter does not create an adelic theta slope

## Status

`THEOREM` separating vertical content, horizontal zeros, and pullback
Fitting ideals for an integral determinant section. `NO-GO`: retaining the
Tate parameter proves nonidentity and can prove primitive content, but its
`q`-order is horizontal and cannot replace the residual Weierstrass/Fitting
estimate of Note 495. `REDUCTION` of any useful theta--residual coupling to
a genuinely nonsplit arithmetic extension after primitive saturation.

## 1. The map that actually exists

The circuit cofactor map is

\[
 \kappa_W:W\dashrightarrow\mathbf P^{n-1}.                       \tag{1.1}
\]

It is not intrinsically a map to a modular curve. On a chart with
nonvanishing cofactor coordinates `C_a,C_b`, one obtains the algebraic ratio

\[
 \lambda_{ab}=C_a/C_b:U\dashrightarrow\mathbf P^1.               \tag{1.2}
\]

This is the local Legendre/cofactor map used in Note 474. General projective
changes of cofactor chart are not all modular transformations, so (1.2)
does not automatically glue to a global map to `X(2)` or to the labelled
torsion cover.

The step-six determinant on the labelled cover has a sign character under
torsion monodromy. Its square or norm descends to the Legendre line. Thus
one may rigorously pull back either:

1. the labelled section after choosing a compatible lift; or
2. its descended square/norm along (1.2).

The conclusions below apply to either choice. They do not require pretending
that `kappa_W` itself is a modular map.

## 2. Four different divisors

Let `R=Z[1/S]` and let `X` be a regular integral curve, flat over `R`. Let
`L` be a line bundle and `s in H^0(X,L)` a nonzero integral section, such as
the descended theta determinant. Its divisor separates as

\[
 {\rm div}(s)=D_{\rm hor}+\sum_{p\notin S}a_pX_p,                \tag{2.1}
\]

where `D_hor` has horizontal support and `a_p` is the common vertical
content at `p`. Dividing by all common `p^{a_p}` gives the primitive section
`s^prim`.

Let `f:Y->X` be an algebraic morphism with `Y` integral and flat over `R`.
For every irreducible component `Gamma` of `Y_p`,

\[
 {\rm ord}_\Gamma(f^*s)
 =a_p\,{\rm ord}_\Gamma(p)
  +{\rm ord}_\Gamma(f^*s^{\rm prim}).                            \tag{2.2}
\]

The second term is positive precisely when the generic point of `Gamma`
maps into the reduction of the horizontal zero divisor of `s^prim`. Hence:

### THEOREM 2.1 (pullback-content dichotomy)

If `f_p(Gamma)` is not contained in `V(s^prim mod p)`, pullback creates no
new vertical content on `Gamma`. If it is contained there, the extra content
is exactly the special-fibre intersection multiplicity with the primitive
zero divisor.

Thus pullback cannot turn horizontal nonidentity into an unexplained finite
slope. Any new slope is another degeneracy/Fitting valuation that must be
estimated.

## 3. The selected generic point

Let `S_Q(lambda)` be a nonzero descended theta determinant section on the
Legendre line. Its characteristic-zero zero divisor is algebraic and finite.
If the selected cofactor ratio `lambda_ab(z)` is transcendental over
`Qbar`, then

\[
 S_Q(\lambda_{ab}(z))\ne0.                                      \tag{3.1}
\]

This is the valid consequence of Notes 484--485: the global section gives a
rank certificate at the generic selected point. It does not imply that the
value is a unit at finite places, nor bound its valuations after algebraic
specialization. Modulo `p`, the map `f_p` can meet or even enter the zero
divisor although its characteristic-zero generic point avoids it.

The three statements

\[
 s\not\equiv0,\qquad s(f(z))\ne0,\qquad v_p(s(f(z)))=0           \tag{3.2}
\]

are therefore strictly different.

## 4. Fitting ideals commute with pullback

Let `A:E->F` be the integral theta evaluation map with
`s=det A` in the square case, or with maximal-minor ideal `I(A)` in the
rectangular case. Fitting ideals commute with arbitrary base change:

\[
 {\rm Fitt}_0({\rm coker}(f^*A))
 ={\rm Fitt}_0({\rm coker}A)\,\mathcal O_Y.                      \tag{4.1}
\]

Consequently the Gauss/cofactor pullback transports the theta degeneracy
ideal; it does not improve it. Source and target Pluecker factors also pull
back. After primitive saturation their common indices must again be removed.

If the special fibre of `f` is generically transverse to the primitive
degeneracy divisor, the pulled-back primitive Fitting ideal is a unit at its
generic point. If it is not transverse, the extra length is exactly the
intersection term in (2.2). Controlling those lengths as `Q,p` vary is the
same kind of aggregate residual problem formalized in Note 495.

## 5. What the Tate parameter records

Complete at a cusp. After a finite cusp-width extension the section has

\[
 s(q)=q^m(b_0+b_1q+b_2q^2+\cdots)e,\qquad b_0\ne0,              \tag{5.1}
\]

in a local frame `e` over `R[[q^{1/M}]]`. Its cusp-expansion content is

\[
 {\rm cont}_R(s)=(b_0,b_1,b_2,\ldots)\subset R.                  \tag{5.2}
\]

The factor `q^m` is absent from (5.2): it is the horizontal cusp divisor.
Global vertical content maps into this coefficient ideal. Equality, or the
converse deduction from coefficients to global primitivity, uses the
integral q-expansion principle and enough cusps to meet all special-fibre
components, as detailed in Note 497.

### THEOREM 5.1 (Tate parameter no-go)

If one `b_j` is a `p`-adic unit, no special-fibre component meeting this cusp
can be common vertical `p`-content, regardless of the positive `q`-order.
With enough cusps (or the corresponding global q-expansion principle), unit
coefficients exclude global vertical content. They supply no positive finite
slope.

After specializing `q=q_0`, a positive valuation

\[
 v_p\left(\sum_jb_jq_0^j\right)>0                                \tag{5.3}
\]

comes from reduction into the zero divisor or cancellation, not from the
formal exponent `m`. Estimating (5.3) is the zero-proximity problem isolated
in Notes 495--496. Keeping `q` formal therefore proves rank and can certify
absence of vertical content; it cannot bypass the residual estimate and
still produce an adelic slope. Algebraic specialization also reintroduces
the corresponding global height/product-formula cost.

Moreover, `q` is only an analytic uniformizer near a cusp. There is no
formal algebraic map `q=q(lambda_ab)` on a general circuit chart unless its
image lies in that formal neighbourhood.

For the determinant of Note 485, the lowest Tate coefficient contains
frequency powers, Fourier/Vandermonde determinants, and a terminal cosine
factor. Its nonvanishing is proved, but its being a unit at all relevant
primes is not. Thus even the premise of global vertical primitivity needs
the separate audit in Note 497.

## 6. Coupling to the defect-one quotient

Let `T:A->H` be the pulled-back theta map and let

\[
 \mu=c\mathbin{\cdot}H_{\rm PD}
\]

be the defect-one exponential-period quotient of Note 491. In the split
category the combined map has associated form `T direct-sum [mu]`, and its
top determinant contains

\[
 (\det T)\mu.                                                    \tag{6.1}
\]

This does not retain theta amplification after saturation. The index of
`im T` in its saturated image is a Pluecker factor. Saturating makes `T` an
isomorphism onto the theta hyperplane and reduces the defect-one ideal to

\[
 (\mu),                                                         \tag{6.2}
\]

as in Notes 490--491. Pullback is base change of the presentation and does
not turn this split sum into a nonsplit extension.

Retaining `q` changes none of this. Over `R[[q]]`:

1. a unit theta determinant cancels from the split complex;
2. common vertical content is removed by primitive saturation;
3. `q^m` is horizontal and vanishes at the cusp, not at the selected
   exponential point; and
4. a specialized nonunit is precisely the residual Fitting valuation still
   requiring Note 495.

Only a richer filtered, Frobenius, connection, or derived structure can
leave a nonzero higher differential after the theta isomorphism is cancelled.

## 7. Adelic verdict

The global theta section contributes four different pieces:

1. **vertical content:** common coefficient factors, removed in the
   primitive lattice unless a relative comparison proves they survive;
2. **horizontal zero divisor:** useful for generic selected-point
   nonvanishing, but not a finite slope;
3. **pulled-back Fitting intersections:** genuine local lengths, but exactly
   the aggregate zero-proximity problem of Note 495;
4. **residual coupling:** reduced to `(mu)` in every split defect-one
   quotient after saturation.

Therefore

\[
 \boxed{\text{retaining }q\text{ cannot bypass Note 495 while providing
 an adelic slope coupled to }\mu.}                               \tag{7.1}
\]

A successful construction needs an integral nonsplit object whose higher
differential contains `mu` and retains a primitive theta/Katz Fitting class
after base change and saturation. The global modular section is a strong rank
reservoir, but its `q` parameter is not that extension class.

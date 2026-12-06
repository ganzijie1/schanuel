# The standard Poincare Fourier--Mukai boundary is exactly the existing simple residual

## Status

- **THEOREM:** on an elliptic curve the Poincare Fourier--Mukai transform of
  the structure sheaf is the skyscraper at the dual origin, shifted by one.
- **THEOREM:** pulling that object through a section with local equation
  `mu` gives the Koszul complex `[R --mu--> R]` and the single horizontal
  quotient `R/(mu)`.
- **NO-GO:** the standard amplitude-one Poincare kernel realizes the right
  derived *type* from Note 794, but its boundary is exactly the already-known
  simple circuit residual and supplies no second cross-Fitting length.
- **THEOREM:** finite nonreduced thickening or finite multiplicity of the
  skyscraper gives only powers/products of `(mu)`; after adding the actual
  circuit ideal `(mu)`, every such construction still has cross-length one.

## 1. The exact elliptic Fourier--Mukai transform

Let `E` be an elliptic curve, let `Ehat=Pic^0(E)`, and let `P` be the
normalized Poincare line bundle on `E x Ehat`.  Write

\[
 \Phi_{\cal P}(-)=R{p_2}_*(p_1^*(-)\otimes{\cal P}).           \tag{1.1}
\]

With the standard normalization,

\[
 \Phi_{\cal P}(k(0_E))\simeq {\cal O}_{\widehat E},
 \qquad
 \boxed{\Phi_{\cal P}({\cal O}_E)\simeq k(0_{\widehat E})[-1].}
                                                                  \tag{1.2}
\]

The second identity follows either from the WIT-one calculation for the
trivial degree-zero line or from the Fourier--Mukai square formula
`Phi^2=(-1)^*[-1]` and the first identity.  Thus the standard kernel has
exactly the amplitude-one cohomology anticipated in Note 794:

\[
 H^1\Phi_{\cal P}({\cal O}_E)=k(0_{\widehat E}).              \tag{1.3}
\]

This is a positive typing result.  The possible secondary boundary is not
hypothetical: it is supported on the elliptic zero section.

## 2. Pullback along the Kronecker antidiagonal section

Let `R` be the completed local ring of the circuit curve (or of a transverse
one-dimensional slice) at the selected point.  Suppose a proposed elliptic
normal function gives a section

\[
 s:\operatorname {Spec}R\longrightarrow\widehat E            \tag{2.1}
\]

whose intersection with the zero section has local equation `mu in R`.
Resolve `k(0)` near the origin by

\[
 [\,{\cal O}_{\widehat E}\xrightarrow{z}
       {\cal O}_{\widehat E}\,].                              \tag{2.2}
\]

Derived pullback sends `z` to `mu`, hence

\[
 Ls^*k(0)\simeq[\,R\xrightarrow{\mu}R\,].                    \tag{2.3}
\]

If `mu` is a nonzerodivisor, (2.3) has only

\[
 H^0(Ls^*k(0))=R/(\mu).                                      \tag{2.4}
\]

After the shift in (1.2), this is precisely the `H^1` object required in
Note 794.  Moreover

\[
 \operatorname {Ext}_R^1(R/(\mu),R)\simeq R/(\mu),            \tag{2.5}
\]

and its primitive generator is represented by the same Koszul extension

\[
 0\longrightarrow R\xrightarrow{\mu}R
 \longrightarrow R/(\mu)\longrightarrow0.                    \tag{2.6}
\]

Thus the secondary boundary exists, but its Fitting ideal is exactly
`(mu)`.

## 3. Same-minor identification forces the simple equation

Under the analytic Kronecker substitution of Note 553,

\[
 \mu=u(\log y-x)+O((\log y-x)^2),\qquad u(p)\ne0,             \tag{3.1}
\]

so

\[
 d\mu=u(d\log y-dx)                                          \tag{3.2}
\]

on the selected antidiagonal.  For a defect-one circuit the corresponding
normal Jacobian is `unit times M_I`.  At a simple isolated circuit point,
this nonzero Jacobian says that `mu` is a uniformizer and

\[
 \operatorname {length}_R R/(\mu)=1.                         \tag{3.3}
\]

Therefore the two desired features are not independent for the standard
kernel:

- recovering the same nonzero first normal minor makes the zero transverse;
- transverse Fourier--Mukai support gives exactly one local incidence.

The kernel has reconstructed the existing circuit equation, not a second
arithmetic incidence with it.

## 4. Finite thickening and multiplicity do not help

Replace `k(0)` by the length-`r` infinitesimal point

\[
 T_r={\cal O}_{\widehat E,0}/(z^r).                           \tag{4.1}
\]

Its derived pullback has horizontal quotient `R/(mu^r)`.  Likewise a direct
sum of `r` point layers has zeroth Fitting ideal `(mu^r)`.  But the actual
circuit residual ideal is `I_exp=(mu)`, and therefore

\[
 (\mu^r)+I_{\exp}=(\mu),
 \qquad
 \operatorname {length}_R R/((\mu^r)+I_{\exp})=1.            \tag{4.2}
\]

The same holds for every finite product of powers of `mu`.  Primitive
saturation removes external integer multiplicities, while horizontal powers
collapse under addition of the reduced circuit ideal.  This is the
Fourier--Mukai realization of the Rees-power no-go in Notes 569 and 574.

For a higher-dimensional regular local circuit with a regular residual
sequence `(mu_1,...,mu_d)`, the relative zero-section pullback is the Koszul
complex on that sequence.  If the logarithmic Jacobian is nonsingular, its
quotient is the reduced point.  Thickening any subset by powers again gives
no larger quotient after the original residual ideal is added.

## 5. Consequence for the amplitude-one target

The standard Poincare kernel now passes and fails sharply separated gates:

| gate | result |
|---|---|
| cohomological amplitude `[0,1]` | passed |
| nonzero `H^1` boundary object | passed: `k(0)` |
| Kronecker same-minor normal equation | passed analytically |
| strict heart-level quotient | passed locally: `R/(mu)` |
| cross-length beyond the circuit multiplicity | failed: exactly one |
| finite thickening/multiple point repair | failed by (4.2) |

Hence the missing kernel cannot be only the ordinary Poincare kernel with a
thicker zero section.  To obtain a strict lower bound beyond the circuit
multiplicity, its secondary boundary must contain a horizontal ideal not
generated by powers of the same antidiagonal equation.  It must be a genuine
mixed incidence between theta degeneration and the exponential normal
direction.

## 6. Refined remaining target

At a simple circuit DVR, a successful arithmetic transform must yield a
class whose finite-place Fitting lower bound would force cross-length at
least two, while its complex descent still maps to the actual residual
quotient.  Since the standard point support gives only `(mu)`, the new class
must come from one of:

1. a second horizontal parameter with controlled tangency before descent;
2. a nontrivial Frobenius-commutator boundary not equal to a power of `mu`;
3. a relative degeneration whose vanishing-cycle class maps injectively to
   the circuit cone; or
4. a genuinely irregular exponential--Poincare kernel whose integral
   support is not the ordinary elliptic zero section.

Each option must still have complex first derivative `unit times M_I`; an
external direct sum or a nonreduced copy of the same divisor is excluded by
(4.2).

## 7. Verdict

`CLOSED`: the standard Poincare Fourier--Mukai kernel, all finite
zero-section thickenings, and all finite multiple copies as the source of the
strict arithmetic surplus.

`PROVED`: this kernel does realize the exact amplitude-one mechanism of Note
794, but it realizes only the already-existing simple residual.

`OPEN`: a mixed/irregular secondary boundary whose integral Fitting ideal is
not a Rees power of the Kronecker antidiagonal while its complex edge remains
the same logarithmic minor.


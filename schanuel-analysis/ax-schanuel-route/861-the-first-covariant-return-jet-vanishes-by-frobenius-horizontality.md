# The first covariant return jet vanishes by Frobenius horizontality

## Status

- **THEOREM:** at `p=7,a=0`, the ordinary parameter derivative of the
  normalized low-slope return has a unit constant term, but its full
  covariant derivative is exactly zero.
- **NO-GO:** the apparent positive `pi`-divisibility obtained from
  `rho_2' - 1/3` is spurious because it omits the boundary connection term
  `pi rho_2`.
- **CONSEQUENCE:** ordinary first Frobenius horizontality cannot be the
  residual-dependent second-page Schur complement.  Away from `a=0` its
  right-hand side is the standard `d sigma` Tate factor.

## 1. First parameter jet of the marked Frobenius

At `p=7`, differentiate

\[
 F(a,z)^{-1}
 =\exp\!\left(-\pi(z^3+az)+\pi(z^{21}+a^7z^7)\right)
\]

at `a=0`.  Since `d(a^7)|_{a=0}=0`, the kernel derivative is

\[
 \left.\partial_a F(a,z)^{-1}\right|_{a=0}
 =-\pi zF(0,z)^{-1}.                                      \tag{1.1}
\]

The marked reduction rule also varies:

\[
 z^{n+3}=-\frac n{3\pi}z^n-\frac a3z^{n+1}
          -\frac1{3\pi}e_0.                              \tag{1.2}
\]

Let a prime denote `partial_a|_(a=0)`.  Exact dual-number reduction of
(1.1)--(1.2) gives, modulo `pi^6`,

\[
 G_{22}'=0,                                                \tag{1.3}
\]

and

\[
 c_2'\equiv
 -\frac{880}{243}\pi^2
 +\frac{440}{81}\pi^3
 -\frac{88}{27}\pi^4
 +\frac{11}{9}\pi^5.                                    \tag{1.4}
\]

Equation (1.3) also follows exactly from cubic characters: differentiating
shifts the residue class of the second channel from `2` to `0`, which has
no primitive Airy basis vector.

## 2. Normalized return and the tempting false divisor

Put

\[
 \rho_2=\frac{c_2}{G_{22}}.
\]

Using Note 860 and (1.3)--(1.4),

\[
 \rho_2
 \equiv \frac12-\frac3{10}\pi+rac9{80}\pi^2
                 -\frac{27}{880}\pi^3\pmod {\pi^4},     \tag{2.1}
\]

and

\[
 \rho_2'
 \equiv \frac13-\frac12\pi+rac3{10}\pi^2
                 -\frac9{80}\pi^3\pmod {\pi^4}.         \tag{2.2}
\]

If one retains only the first two terms in
`beta(e_2)+rho_2'`, where `beta(e_2)=-1/3`, one obtains an apparent leading
term `-pi/2`.  That is not a covariant expression.

## 3. The missing boundary connection cancels every displayed term

The marked boundary line has parameter connection

\[
 \nabla e_0=\pi e_0\,da.                                  \tag{3.1}
\]

The normalized returned lift is

\[
 v_2=e_2+\rho_2e_0.
\]

Its boundary connection component is therefore

\[
 \ell(\nabla v_2)
 =\beta(e_2)+\rho_2'+\pi\rho_2.                            \tag{3.2}
\]

Substitution of (2.1)--(2.2) gives zero modulo `pi^4`; in fact it is
identically zero.  Indeed `v_2` is the normalized Frobenius image of the
second source channel.  Frobenius horizontality gives

\[
 \nabla\Phi=\Phi\,\sigma^*\nabla.                          \tag{3.3}
\]

At `a=0` for `sigma(a)=a^7`, the differential `d sigma=7a^6da` vanishes.
The source connection therefore has zero parameter pullback, and (3.3)
forces

\[
 \boxed{\beta(e_2)+\rho_2'+\pi\rho_2=0.}                  \tag{3.4}
\]

Thus the cancellation is structural, not an accident of the truncation.

## 4. General fibre and no-go conclusion

At a nonzero parameter, the right side of (3.3) contains

\[
 d\sigma=7a^6da.                                          \tag{4.1}
\]

Consequently the same covariant Schur expression is either zero at the
ramified fixed point or is the ordinary Frobenius/Tate comparison factor
away from it.  After natural Tate normalization it does not define a new
residual Smith divisor, exactly as warned in Notes 303--304, 556, and 857.

The first covariant return jet is therefore closed as a candidate.  The
next operator must remain after subtracting the full horizontal pullback,
for example a second divided commutator or a genuinely relative
realization-kernel class.  It must also contain the Padé residual; a pure
Airy higher derivative remains a comparison factor.


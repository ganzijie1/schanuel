# The ramified Frobenius jet gap has no divided Smith gain

## Status

- **THEOREM:** for the lift `sigma(a)=a^p`, the covariant Hasse jets of a
  Frobenius-pulled section vanish in orders `1,...,p-1` at `a=0`.
- **THEOREM:** the order-`p` Hasse jet is the transported first source jet
  with unit coefficient.  The factor `p!` visible in the ordinary
  derivative is removed by divided-power normalization.
- **NO-GO:** no pure higher Airy-parameter jet can supply the missing
  normalized Smith divisor.  A surviving operator must mix the Padé
  residual with Frobenius before taking the associated graded.

## 1. Covariant pullback identity

Let `(E,nabla)` be a connection on the formal `a`-disk and let

\[
 \Phi:\sigma^*E\longrightarrow E,
 \qquad \sigma(a)=a^p,
\]

be horizontal.  In a formal horizontal frame, a source section has Taylor
series

\[
 u(a)=\sum_{n\ge0}u_na^n.
\]

Its Frobenius-pulled image has covariant Taylor series

\[
 v(a)=\Phi\bigl(u(a^p)\bigr)
     =\sum_{n\ge0}\Phi(u_n)a^{pn}.                         \tag{1.1}
\]

This horizontal-frame calculation is equivalent to repeated use of
`nabla Phi=Phi sigma^*nabla`, so the conclusion is intrinsic.

Writing `nabla^[r]` for the covariant Hasse derivative at zero, (1.1)
gives

\[
 \nabla^{[r]}v(0)=0\quad(1\le r<p),                       \tag{1.2}
\]

and

\[
 \boxed{\nabla^{[p]}v(0)=\Phi\bigl(\nabla^{[1]}u(0)\bigr).} \tag{1.3}
\]

There is no scalar `p` in (1.3).

## 2. Ordinary derivatives create a false divisor

If ordinary derivatives are used instead, then

\[
 \frac{d^p}{da^p}u(a^p)\bigg|_{a=0}=p!\,u_1.              \tag{2.1}
\]

Since `v_p(p!)=1`, (2.1) appears to create one finite-place factor.  But
the integral crystalline/PD operator is the Hasse derivative

\[
 \partial_a^{[p]}=\frac1{p!}\partial_a^p,                 \tag{2.2}
\]

and (2.2) turns (2.1) into the unit identity (1.3).  Counting `p!` before
PD normalization is the higher-jet version of counting the `d sigma`
Tate factor in first Frobenius horizontality.

## 3. Application to the marked Airy return

Note 861 is order one of (1.2): the complete covariant return expression
vanishes at `a=0`.  Repeating ordinary covariant differentiation through
order `p-1` produces only further zeros.  At order `p`, the divided operator
recovers the source first jet with unit coefficient.

Therefore none of the following can create normalized gain:

1. a higher ordinary derivative of the return row;
2. a higher derivative of the primitive Airy block followed by the same
   return projection; or
3. a factorial extracted before passing to the crystalline PD lattice.

The conclusion concerns pure parameter jets.  It does not exclude a mixed
operator involving a residual coordinate `mu`, because its Frobenius law
`(1+mu)^p-1` contains cross terms.  Note 858 shows that its first divided
coordinate is again unitriangular, so a useful mixed operator must survive
after both the Airy Hasse pullback and the Kummer unit coordinate are
cancelled.

## 4. Revised local target

The smallest unexcluded local expression is now a mixed derived
commutator

\[
 \mathcal C_{a,\mu}
 =\operatorname {gr}_{\rm PD}
   \bigl([\nabla_a,\Phi_{\mu}]
         -\text{Airy pullback}
         -\text{Kummer unit page}\bigr),                  \tag{4.1}
\]

formed in a residual-dependent filtered complex.  It must be nonzero after
base change to characteristic zero and have positive primitive valuation at
the chosen finite place.  An expression depending only on `a`, or only on
`mu`, has been excluded by Notes 858 and 861--862.


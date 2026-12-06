# Note 2049. Finite-isogeny norms detect existing returns but cannot create them

## 1. Question and verdict

Keep the least-arity setup of Notes 2045 and 2047:

\[
 e^a=\beta\in(\overline{\mathbf Q}^{*})^n,\qquad
 \tau=2\pi i,\qquad F(a)=0,
 \tag{1.1}
\]

where \(F\in\overline{\mathbf Q}[X_1,\ldots ,X_n]\) is irreducible and
\(I(a)=(F)\).  In the fibre of
\([m]:\mathbf G_m^n\to\mathbf G_m^n\), choose logarithms

\[
 x_k={a+\tau k\over m},\qquad
 k\in(\mathbf Z/m\mathbf Z)^n.
 \tag{1.2}
\]

Can trace, norm, discriminant, or a resultant applied to
\(F(mx_k)=F(a+\tau k)\) force either another zero or multiplicity two at
the selected zero?

The answer is **no for two separate reasons**.

1. The expression \(F(m\log y)\) is not an algebraic function on the
   finite isogeny cover.  In fact it is not even a globally single-valued
   analytic function there.  Thus an algebraic trace or norm is normally
   unavailable.
2. Even after choosing all logarithm branches by hand and forming a
   characteristic polynomial of their values, the selected equality gives
   only one zero factor.  A second zero is exactly the additional equation
   that one hoped to prove.  Discriminants detect collisions of values, not
   selected tangency, and a finite etale fibre has no vertical tangent from
   which \(D_kF(a)=0\) could be recovered.

The smallest honest escape is correspondingly precise.  One must supply
either

- the **complementary-norm vanishing** that is equivalent to an already
  existing second return; or
- a **marked nonreduced first-order lift** in the rational deck direction,
  on which the lifted relation vanishes modulo \(\epsilon^2\).  The latter
  is exactly the double contact required by Note 2047.

No assertion about Schanuel, TLS, or a new return is inferred here.

## 2. The lifted polynomial does not descend

The point of the fibre (1.2) remembers \(k\bmod m\), whereas a logarithm
representative also permits

\[
 x_k\longmapsto x_k+\tau\ell,
 \qquad
 F(mx_k)\longmapsto F(a+\tau k+m\tau\ell).
 \tag{2.1}
\]

These two values are unequal for a general nonconstant \(F\).  Therefore
\(y\mapsto F(m\log y)\) is not a function on \([m]^{-1}(\beta)\), and the
usual finite-morphism operations

\[
 \operatorname {Tr}_{A/R}(f),\qquad
 \operatorname {N}_{A/R}(f),\qquad
 \det(T-\mu_f)
 \tag{2.2}
\]

cannot be applied with \(f=F(m\log y)\) as an element of the algebraic
coordinate algebra \(A\).

This is not fixed by symmetrizing over the residue classes.  Replacing one
chosen lift \(k\) by \(k+m\ell\) changes one entry of the multiset without
permuting the other entries.  Hence its elementary symmetric functions are
also branch-dependent in general.

There is a sharp polynomial guardrail behind this failure.  If a
polynomial \(P\in\mathbf C[X]\) satisfies \(P(X+c)=P(X)\) for a nonzero
\(c\), then \(P\) is constant: for degree \(d>0\), the coefficient of
\(X^{d-1}\) in \(P(X+c)-P(X)\) is \(dc\) times the leading coefficient.
Applying this successively in all deck directions shows that a polynomial
in logarithm coordinates which genuinely descends through the complete
deck quotient is constant in those directions.  Descent of the selected
nonlinear \(F\) would therefore already amount to the directional
invariance sought in Note 2047.

One may still choose simply connected logarithm charts around all fibre
points and form local analytic symmetric expressions.  The next sections
show that even granting this noncanonical choice produces no extra zero.

## 3. Exact finite-etale local algebra

Let \(R\) be a domain, let \(A/R\) be finite etale of rank \(N\), and
suppose a selected section splits it locally as

\[
 A\simeq R\times A'.                                  \tag{3.1}
\]

For \(f=(0,u)\in A\), the selected equality is precisely the first zero
component.  Multiplication by \(f\) has characteristic polynomial

\[
 \chi_f(T)=\det(T-\mu_f)
           =T\chi_u(T),                               \tag{3.2}
\]

and therefore

\[
 \operatorname N_{A/R}(f)=0,
 \qquad
 \chi_f'(0)=\chi_u(0)=(-1)^{N-1}\operatorname N_{A'/R}(u).
 \tag{3.3}
\]

Consequently

\[
 T^2\mid\chi_f(T)
 \quad\Longleftrightarrow\quad
 \operatorname N_{A'/R}(u)=0.                         \tag{3.4}
\]

After passage to a splitting field, (3.4) says exactly that at least one
*other* component of \(f\) is zero.  Thus the coefficient needed for a
second zero is the complementary norm itself; it is not implied by the
ordinary norm, which vanished for the tautological reason that the
selected component vanished.

Equivalently, introduce a scalar \(S\).  Then

\[
 \operatorname N_{A/R}(S+f)
 =S\operatorname N_{A'/R}(S+u).                       \tag{3.5}
\]

The selected relation gives divisibility by \(S\), while a second return
is exactly divisibility by \(S^2\).  Traces or Newton sums merely re-encode
the coefficients of (3.5); they supply no identity forcing the linear
coefficient to vanish.

This also separates symmetric descent from branch marking.  The polynomial
\(\chi_f\) is symmetric and forgets which component was principal.  If a
principal idempotent is retained, the complementary norm in (3.3) is
defined, but retaining that idempotent is precisely retaining the selected
branch.  In neither presentation is its vanishing automatic.

## 4. Discriminants and resultants detect the wrong event

Over a splitting ring write \(f=(v_0,\ldots ,v_{N-1})\), with \(v_0=0\).
Then

\[
 \chi_f(T)=\prod_j(T-v_j),\qquad
 \operatorname {Disc}(\chi_f)=
 \prod_{i<j}(v_i-v_j)^2.                              \tag{4.1}
\]

The discriminant can be nonzero when \(v_0=0\), because one simple zero
does not create a collision.  Conversely, the discriminant may vanish
because \(v_i=v_j\ne0\) for two nonprincipal components, without producing
any second return.  The resultant

\[
 \operatorname {Res}(\chi_f,\chi_f')
 \tag{4.2}
\]

is the same collision test up to the standard leading-coefficient factor.
It does not distinguish a collision at zero from one elsewhere.  The
specialized test for a double zero is simply

\[
 \chi_f(0)=\chi_f'(0)=0,                              \tag{4.3}
\]

whose second equation is again the missing complementary-norm equality.

There is another important distinction.  Multiplicity two of zero as a
root of \(\chi_f\) means **two fibre components have value zero**.  It does
not mean the selected branch is tangent to \(F=0\).  The latter asks for

\[
 F(a)=D_kF(a)=0,                                      \tag{4.4}
\]

or equivalently a double zero of the *line polynomial*
\(T\mapsto F(a+T\tau k)\) at \(T=0\).  A characteristic polynomial in the
fibre-value variable and the line polynomial in the branch parameter are
different objects.

## 5. A complete \(m=2\) parabola model

Take

\[
 F(X,Y)=Y-X^2,\qquad a=(t,t^2),                       \tag{5.1}
\]

over the purely transcendental field \(\mathbf Q(t,q)\).  Use \(q\) as a
formal stand-in for the deck period and take the four residue representatives
\((r,s)\in\{0,1\}^2\).  Their lifted values are

\[
\begin{array}{c|c}
(r,s)&F(a+q(r,s))\\ \hline
(0,0)&0\\
(0,1)&q\\
(1,0)&-q(2t+q)\\
(1,1)&q(1-2t-q).
\end{array}                                            \tag{5.2}
\]

Thus

\[
\begin{aligned}
 \chi(T)
 &=-T(-T+q)(T+q^2+2qt)(T+q^2+2qt-q),\\
 \chi'(0)
 &=-q^3(q+2t)(q+2t-1),\\
 \operatorname {Tr}(f)
 &=-2q(q+2t-1),\\
 \operatorname {Disc}(\chi)
 &=q^{12}(q+2t)^4(q+2t-1)^2(q+2t+1)^2.
\end{aligned}                                         \tag{5.3}
\]

Every displayed factor is nonzero in \(\mathbf Q(t,q)\).  Hence the
principal relation \(F(t,t^2)=0\) coexists with

- no second lifted zero;
- a simple zero of the value characteristic polynomial;
- nonzero trace and complementary norm; and
- nonzero discriminant/resultant.

This model is not claimed to be an algebraic-logarithm counterexample.  It
is a universal algebraic countermodel to any proposed implication that
uses only the finite-fibre and principal-root identities.

## 6. Why an etale fibre cannot manufacture tangency

In characteristic zero, \([m]:\mathbf G_m^n\to\mathbf G_m^n\) is finite
etale.  Hence

\[
 \Omega_{A/R}=0.                                      \tag{6.1}
\]

There is no vertical first-order direction at a fibre point.  Trace, norm,
discriminant, and resultant are functions of the finitely many values
\(v_j\); none contains the derivative \(D_kF(a)\) along a logarithmic deck
direction.  Trying to obtain (4.4) by differentiating a norm therefore
differentiates in a base parameter or in the auxiliary value variable,
not in the missing deck tangent.

The correct infinitesimal object is a marked dual-number lift.  Put

\[
 x(\epsilon)={a+\epsilon\tau k\over m},
 \qquad \epsilon^2=0.                                 \tag{6.2}
\]

Then Taylor expansion gives the exact identity

\[
 F(mx(\epsilon))
 =F(a)+\epsilon\tau D_kF(a)\pmod {\epsilon^2}.         \tag{6.3}
\]

Thus vanishing modulo \(\epsilon^2\) is exactly selected rational tangency.
But (6.2) is a nonreduced logarithmic thickening, not a tangent vector in
the finite etale isogeny fibre.  A theta lift, degeneration, or
exceptional-intersection theorem would have to create and preserve this
marked thickening as genuinely new input.

## 7. Relation to the finite return budget

Fix \(0\ne k\in\mathbf Z^n\), let
\(\delta=\delta_k(F)\), and choose \(m>\delta\).  On the cyclic part of the
fibre represented by \(0,k,\ldots ,\delta k\), set

\[
 v_r=F(a+r\tau k),\qquad
 \chi_{k,m}(T)=\prod_{r=0}^{m-1}(T-v_r),              \tag{7.1}
\]

after choosing compatible representatives.  The Note 2047 packet is

\[
 v_0=\cdots=v_\delta=0,                               \tag{7.2}
\]

which implies \(T^{\delta+1}\mid\chi_{k,m}(T)\).  Symmetric multiplicity
of the zero value over the *whole* fibre is weaker than (7.2): its zeros
may lie in unrelated directions.  Even \(\delta+1\) zero components do not
give the required collinear interpolation packet unless their labels are
retained.

The two exact escape packets are therefore:

1. **Marked cyclic complementary norms.**  Preserve the cyclic labels and
   prove enough successive complementary-norm vanishings to obtain (7.2).
   This is just a symmetric repackaging of the required
   \(\delta+1\) returns, not a derivation of them.
2. **Marked first jet.**  Produce (6.2) together with vanishing (6.3)
   modulo \(\epsilon^2\).  By Note 2047 and minimal-prime degree drop, this
   single double contact already forces \(D_kF=0\) and the arity
   contradiction.

The second packet is strictly smaller in multiplicity count, but it cannot
come from an etale fibre alone.

## 8. Implication ledger

| datum | exact consequence | does not imply |
|---|---|---|
| selected root \(v_0=0\) | \(T\mid\chi_f\), ordinary norm zero | another root, tangency |
| complementary norm zero | at least one other zero component | selected tangency |
| discriminant zero | some two values collide | any zero beyond \(v_0\) |
| \(T^r\mid\chi_f\) | at least \(r\) zero components | collinearity of their branch labels |
| \(\delta+1\) marked collinear zeros | directional invariance by Note 2047 | -- |
| marked dual-number vanishing | \(D_kF(a)=0\) | supplied by finite etaleness |

Accordingly, finite-isogeny symmetric operations are useful diagnostics:
they state exactly which extra coefficient would have to vanish.  They do
not manufacture that coefficient identity, and symmetric descent either
loses the selected branch or, when the branch is marked, restates the
desired return.

Run

    python tools/check-note2049-isogeny-norm-jet.py


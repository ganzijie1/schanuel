# The triangular counterexample has dense moving integer curves

## 1. The point and the conditional curve

Consider the simple triangular Khovanskii point from Note 1802,

\[
 c=(2,2+\log2),
 \qquad
 e^c=(e^2,2e^2).
\]

Put

\[
 L=\log2,
 \qquad a=e^2,
 \qquad
 P=(2,2+L,a,2a)
 \in\mathbf G_a^2\times\mathbf G_m^2.
\]

Both \(L\) and \(a\) are transcendental by Hermite--Lindemann.  The only
unsettled numerical question in the field of coordinates is therefore

\[
 \operatorname {trdeg}_{\overline{\mathbf Q}}\overline{\mathbf Q}(L,a)
 \in\{1,2\}.
\]

Assume conditionally that this transcendence degree is one.  Let

\[
 V=\operatorname {Loc}_{\overline{\mathbf Q}}(P).
\]

There is then a unique irreducible Laurent polynomial, up to a unit,

\[
 R(U,Y)\in\overline{\mathbf Q}[U,Y^{\pm1}]
\]

such that \(R(L,a)=0\).  Since both coordinates are transcendental, \(R\)
has positive degree in both \(U\) and \(Y\).  The curve \(V\) has the exact
ideal

\[
 I(V)=
 \bigl(X_1-2,\;Y_2-2Y_1,\;R(X_2-2,Y_1)\bigr)                 \tag{1.1}
\]

in the Laurent coordinate ring.  Thus the hypothesis
\(\operatorname {trdeg}(L,a)=1\) creates precisely one unknown plane-curve
relation; it creates no radial or integer-level compatibility.

If the transcendence degree is two instead, the same formula holds with no
\(R\): \(V\) is the surface cut out by \(X_1=2\) and \(Y_2=2Y_1\).

## 2. Every integer image is explicit

For the group multiplication map

\[
 [q](X_1,X_2,Y_1,Y_2)
   =(qX_1,qX_2,Y_1^q,Y_2^q),
\]

the conditional curve \([q]V\) is the image of

\[
 (U,Y)\longmapsto
 \bigl(2q,\;q(2+U),\;Y^q,\;2^qY^q\bigr),
 \qquad R(U,Y)=0.                                             \tag{2.1}
\]

Consequently it has the two visible equations

\[
 X_1=2q,
 \qquad Y_2=2^qY_1.                                          \tag{2.2}
\]

Its third equation is also completely effective.  Define

\[
 T_q(X_2,Z)=
 \operatorname {Res}_{Y}
 \left(R\left(\frac{X_2}{q}-2,Y\right),Y^q-Z\right).          \tag{2.3}
\]

After removal of a nonzero scalar and repeated irreducible powers, the
prime factor selected by the parametrization (2.1) is the defining equation
\(S_q(X_2,Y_1)\) of the image curve.  Equivalently, \(S_q\) is the generator
of the kernel of

\[
 \overline{\mathbf Q}[X_2,Y_1^{\pm1}]
 \longrightarrow
 \operatorname {Frac}
 \bigl(\overline{\mathbf Q}[U,Y^{\pm1}]/(R)\bigr),
 \quad X_2\mapsto q(2+U),\quad Y_1\mapsto Y^q.                \tag{2.4}
\]

Thus

\[
 I([q]V)=(X_1-2q,\;Y_2-2^qY_1,\;S_q(X_2,Y_1)).               \tag{2.5}
\]

These equations visibly move with \(q\).  In particular, the curves for
distinct \(q\) lie in distinct additive hyperplanes \(X_1=2q\).

## 3. The periodic branch is impossible here

Note 1799 separates integer orbits according to whether

\[
 m_1c_1+m_2c_2\in2\pi i\mathbf Q
\]

for some nonzero \((m_1,m_2)\in\mathbf Z^2\).  In the present example this
would say

\[
 2(m_1+m_2)+m_2L=2\pi i r,
 \qquad r\in\mathbf Q.                                       \tag{3.1}
\]

The left side is real and the right side is purely imaginary, so both are
zero.  If \(m_2=0\), then \(m_1=0\).  If \(m_2\ne0\), equation (3.1) makes
\(L\) rational, contrary to Hermite--Lindemann.  Hence the tuple is
unconditionally nonperiodic.  This conclusion does not use whether \(L\)
and \(a\) are algebraically dependent.

The projective direction

\[
 [c]=[2:2+L]
\]

is \(\overline{\mathbf Q}\)-generic in \(\mathbf P^1\), because \(L\) is
transcendental.  Therefore the additive radial closure \(A_c\) of Note 1799
is all of \(\mathbf A^2\).

## 4. The integer orbit and the moving curves are dense

The integer-orbit closure theorem now gives

\[
 \overline{\{[q]P:q\ge1\}}^{\,\mathrm{Zar}/\overline{\mathbf Q}}
 =\mathbf A^2\times\mathbf G_m^2.                             \tag{4.1}
\]

The same is true after restricting \(q\) to any infinite set: a nonzero
polynomial-exponential recurrence has only finitely many zeros in the
nondegenerate case, by Skolem--Mahler--Lech.

Since \([q]P\in[q]V\), conditionally on
\(\operatorname {trdeg}(L,a)=1\), we
also have

\[
 \overline{\bigcup_{q\ge1}[q]V}^{\,\mathrm{Zar}/\overline{\mathbf Q}}
 =\mathbf A^2\times\mathbf G_m^2.                             \tag{4.2}
\]

There is no dimension paradox: a countable union of algebraic curves can be
Zariski dense in a four-dimensional variety.  Zariski dimension is not
countably stable.

## 5. What a fixed envelope would really assert

Let \(W/\overline{\mathbf Q}\) be closed and suppose that it contains
\([q]V\), or merely \([q]P\), for infinitely many positive integers \(q\).
Equation (4.1) forces

\[
 W=\mathbf A^2\times\mathbf G_m^2.                            \tag{5.1}
\]

In particular, no fixed envelope of dimension at most three exists.  This
is stronger than the hypothetical curve relation \(R(L,a)=0\), and it is
not a consequence of that relation.

The obstruction can be stated equation by equation.  If a nonzero Laurent
polynomial

\[
 F(X,Y)=\sum_u A_u(X)Y^u
\]

vanished at infinitely many \([q]P\), Skolem--Mahler--Lech would force one
of two events:

1. every relevant additive coefficient vanishes on the radial additive
   closure \(A_c\); this is impossible because \(A_c=\mathbf A^2\), unless
   all \(A_u\) are zero;
2. two exponential bases collide modulo a root of unity, which gives a
   nonzero relation \(m\cdot c\in2\pi i\mathbf Q\); Section 3 proves this
   impossible.

Thus a proper fixed envelope would force the already-false period relation
(3.1), not merely an algebraic relation between \(e^2\) and \(\log2\).

Equivalently, the missing bridge is the following implication:

> **Fixed-envelope bridge (false without additional input).**  From the
> single relation \(R(\log2,e^2)=0\), construct a nonzero
> \(F\in\overline{\mathbf Q}[X_1,X_2,Y_1^{\pm1},Y_2^{\pm1}]\) such that
> \(F([q]P)=0\) for infinitely many \(q\), or a proper fixed closed \(W\)
> containing the corresponding \([q]V\).

The conclusion of this bridge is impossible for this tuple by (4.1).  Thus
no purely formal transport of the one-level relation \(R\) can establish it;
some genuinely new assertion would have to contradict the assumed
transcendence-degree-one situation.

## 6. Conditional conclusion

Under the counterfactual Schanuel-failure hypothesis

\[
 \operatorname {trdeg}_{\overline{\mathbf Q}}(\log2,e^2)=1,
\]

the local locus \(V\) is indeed an explicit plane curve in the triangular
surface, with one unknown relation \(R\).  Nevertheless its integer images
have full four-dimensional joint closure.  Therefore:

* the hypothesis does not provide a fixed low-dimensional integer
  envelope;
* a theorem producing such an envelope would contradict the unconditional
  nonperiodicity of this particular tuple and hence prove more than the
  assumed algebraic dependence;
* there is no new contradiction, because no argument currently produces
  the fixed envelope from \(R(L,e^2)=0\).

The integer-orbit strategy is consequently exact but conditional at the
same missing bridge: one must manufacture cross-level equations that the
single numerical algebraic dependence does not supply.  The explicit
moving equations (2.2)--(2.5) show why transporting the individual curve
relation cannot do this.

The companion checker
`tools/check-triangular-integer-curve-envelope.py` verifies the coordinate
formulas, integer-image equations, a resultant model, and the dimension
ledger.  It does not test the hypothetical unknown polynomial \(R\) or
machine-prove Skolem--Mahler--Lech.

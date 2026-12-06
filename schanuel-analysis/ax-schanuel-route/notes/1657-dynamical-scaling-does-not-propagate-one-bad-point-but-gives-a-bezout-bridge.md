# Note 1657. Dynamical scaling does not propagate one bad point, but it gives an exact Bezout bridge

## 1. Question and verdict

Fix an integer \(k\geq 2\) and put

\[
 X=\mathbb G_a\times\mathbb G_m,
 \qquad F_k(x,y)=(kx,y^k).
 \tag{1.1}
\]

For the anchored logarithmic-power point

\[
 p=(\lambda,\theta),\qquad e^\lambda=b\in\overline{\mathbb Q}^{\times},
 \qquad \theta=e^{\alpha\lambda},
 \qquad \alpha\in\overline{\mathbb Q}\setminus\mathbb Q,
 \tag{1.2}
\]

the exponential leaf is dynamically stable:

\[
 F_k^n(p)=(k^n\lambda,\theta^{k^n})
          =(k^n\lambda,e^{\alpha k^n\lambda}).
 \tag{1.3}
\]

Suppose, contrary to the desired anchored algebraic independence, that an
irreducible curve

\[
 C=V(P),\qquad 0\ne P\in\overline{\mathbb Q}[X,Y],
 \qquad P(\lambda,\theta)=0,
 \tag{1.4}
\]

exists.  The verdict is exact.

* A single point of \(C\) does **not automatically** propagate to further
  points \(F_k^n(p)\in C\); finitely many accidental returns are not
  excluded.  What follows tautologically is only one point on each moving
  image curve \(F_k^n(C)\).
* Every irreducible periodic curve for \(F_k\) is either \(x=0\), or a
  horizontal curve \(y=\zeta\), where \(\zeta\) is a root of unity whose
  order is coprime to \(k\).  Every irreducible preperiodic curve is either
  \(x=0\), or \(y=\zeta\) for an arbitrary root of unity \(\zeta\).
* None of these curves contains (1.2), provided \(\lambda\ne0\): the vertical
  case is immediate and Gelfond--Schneider makes \(\theta\) transcendental.
* Bell--Ghioca--Tucker dynamical Mordell--Lang therefore implies
  \(C\cap\{F_k^n(p):n\geq0\}\) is finite.  Thus dynamics proves that automatic
  propagation cannot occur; it does not manufacture the missing zeros.
* There is nevertheless a sharp conditional bridge.  If \(C\) has bidegree
  \((a,d)\) in \(\mathbb P^1\times\mathbb P^1\), and arithmetic input can
  produce, for one \(r\geq1\), total intersection multiplicity greater than

  \[
                    ad(k^r+1)                              \tag{1.5}
  \]

  among points \(z\) satisfying \(z\in C\) and \(F_k^r(z)\in C\), then
  Bezout forces \(C\) to be \(F_k^r\)-invariant.  The classification then
  contradicts (1.2).

Consequently the usable target is no longer vague: turn the one bad point
into more than (1.5) common zeros of

\[
                   P(X,Y),\qquad P(k^rX,Y^{k^r}),          \tag{1.6}
\]

counted with local multiplicity.  Neither Ax--Schanuel, ordinary Galois
conjugation, nor elimination from (1.4) currently supplies this.

## 2. Complete classification of periodic curves

Write \(q=k^r\), where \(r\geq1\), and suppose that an irreducible curve
\(C\subset X\) satisfies

\[
                         F_q(C)=C.                         \tag{2.1}
\]

If the \(x\)-projection is constant, say \(x=c\), then (2.1) gives
\(qc=c\), hence \(c=0\).  Thus this case is exactly \(x=0\).

If the \(y\)-projection is constant, say \(y=c\in\mathbb C^\times\), then

\[
                         c^q=c,
 \qquad	ext{or equivalently}\qquad c^{q-1}=1.            \tag{2.2}
\]

These are the horizontal periodic curves.  A root of unity \(c\) satisfies
(2.2) for some \(q=k^r\) exactly when its order is coprime to \(k\).

It remains to exclude a curve dominant over both factors.  Let
\(\widetilde C\) be the smooth projective normalization of the closure of
\(C\) in \(\mathbb P^1\times\mathbb P^1\).  The restriction of \(F_q\)
lifts to a nonconstant self-map

\[
                         \varphi:\widetilde C\longrightarrow\widetilde C.
\]

The coordinate functions \(x,y\in\mathbb C(\widetilde C)\) are both
nonconstant and obey

\[
                         x\circ\varphi=qx,
 \qquad                    y\circ\varphi=y^q.              \tag{2.3}
\]

For a nonconstant rational function \(f\) on a projective curve,
\(\deg(f\circ\varphi)=\deg(\varphi)\deg(f)\).  Applying this first to
\(x\) gives

\[
              \deg(\varphi)\deg(x)=\deg(qx)=\deg(x),
 \qquad	ext{so}\qquad \deg(\varphi)=1.                  \tag{2.4}
\]

Applying it to \(y\) then gives

\[
                 \deg(y)=\deg(y\circ\varphi)
                        =\deg(y^q)=q\deg(y),               \tag{2.5}
\]

which is impossible for \(q>1\).  This proves the classification without
requiring the large general machinery of invariant varieties.

For comparison, Medvedev and Scanlon classify invariant varieties for
coordinatewise polynomial dynamics, including the exceptional linear and
monomial sectors in which (1.1) lies.  Their general theorem is consistent
with the elementary degree proof above, but the latter is both stronger for
this mixed two-factor question and transparent about the obstruction; see
[Medvedev--Scanlon, *Invariant varieties for polynomial dynamical systems*,
Annals of Mathematics 179 (2014), 81--177](https://annals.math.princeton.edu/2014/179-1/p02).

## 3. Preperiodic curves

Suppose \(F_k^m(C)=F_k^n(C)\) for \(0\leq m<n\).  Then
\(D=F_k^m(C)\) is periodic, so Section 2 applies.

If \(D=(x=0)\), then \(x=0\) already on \(C\), because the first coordinate
is merely multiplied by \(k^m\).  If \(D=(y=\zeta)\), then on \(C\)

\[
                           y^{k^m}=\zeta.                  \tag{3.1}
\]

Since \(C\) is irreducible, \(y\) is a constant root \(\eta\) of (3.1).
Thus \(C=(y=\eta)\), and \(\eta\) is a root of unity.  Conversely every
root of unity is preperiodic under \(z\mapsto z^k\): its \(k\)-primary part
is eventually killed and its prime-to-\(k\) part is periodic.  Hence the
list in Section 1 is complete.

If one compactifies in \(\mathbb A^2\) or \(\mathbb P^1\times\mathbb P^1\),
the boundary \(y=0\), and appropriate curves at infinity, must also be
listed.  They do not lie in \(X=\mathbb G_a\times\mathbb G_m\) and cannot
contain (1.2).

### 3.1. Iterated images, inverse images, and torsion ambiguity

Put \(C_n=F_k^n(C)\).  Two irreducible image curves \(C_m,C_n\), with
\(m<n\), can have a common component only if they are equal.  Equality says
that \(C_m\) is periodic under \(F_k^{n-m}\), hence that \(C\) is
preperiodic.  Thus for a mixed curve through the anchored point, all the
\(C_n\) are distinct and every pairwise intersection \(C_m\cap C_n\) is
zero-dimensional.

The noninjectivity of the multiplicative coordinate is worth recording.
If \(n\geq m\) and

\[
                         F_k^n(p)\in F_k^m(C),             \tag{3.2}
\]

then there is \(z\in C\) with \(F_k^m(z)=F_k^n(p)\), and necessarily

\[
 z=\bigl(k^{n-m}\lambda,\ \xi\theta^{k^{n-m}}\bigr),
 \qquad \xi^{k^m}=1.                                     \tag{3.3}
\]

Conversely every such \(z\in C\) gives (3.2).  Therefore pulling an image
intersection back to \(C\) produces a finite root-of-unity twist of an
orbit point, not necessarily the orbit point itself.  This is the complete
finite ambiguity in the inverse-image direction.  It supplies no new zero:
membership of any point in (3.3) is an additional equation on \(C\).

## 4. The anchored point lies on no preperiodic curve

The nonzero branch assumption gives \(\lambda\ne0\), excluding \(x=0\).
For \(b\ne1\), Gelfond--Schneider says that every branch value

\[
                          \theta=b^\alpha                 \tag{4.1}
\]

is transcendental.  If \(b=1\) but \(\lambda\ne0\), then
\(\lambda=2\pi i m\) for some \(m\in\mathbb Z\setminus\{0\}\), and

\[
                 \theta=e^{2\pi i m\alpha}=(-1)^{2m\alpha}               \tag{4.2}
\]

is again transcendental by Gelfond--Schneider.  Therefore \(\theta\) is not
a root of unity.  (The excluded branch \(b=1,\lambda=0\) gives the fixed
point \((0,1)\) and is not an anchored logarithmic-independence problem.)

Hermite--Lindemann also makes every nonzero logarithm of an algebraic number
transcendental, but only its nonvanishing is needed for the dynamical
classification.

It follows in particular that the orbit of \(p\) is Zariski dense in the
surface \(X\).  Indeed, its Zariski closure is unchanged after deleting a
finite initial segment and is forward invariant.  A proper infinite closure
would contain a periodic irreducible curve, which Sections 2--4 exclude.

## 5. Dynamical Mordell--Lang gives finiteness, not propagation

The map \(F_k\) is finite etale on \(X\): multiplication by \(k\) on
\(\mathbb G_a\) is an automorphism and \(y\mapsto y^k\) is finite etale on
\(\mathbb G_m\) in characteristic zero.  Bell--Ghioca--Tucker's Theorem 1.3
therefore applies.  It says that for every subvariety \(V\subset X\), the
set of orbit hits is a finite union of full arithmetic suborbits and finitely
many isolated points; see [Bell--Ghioca--Tucker, *The dynamical
Mordell--Lang problem for etale maps*, Theorem 1.3](https://arxiv.org/abs/0808.3266).

If the curve \(C\) in (1.4) contained infinitely many \(F_k^n(p)\), it would
therefore contain a set

\[
                    \{F_k^{Nj+\ell}(p):j\geq0\}.          \tag{5.1}
\]

Its Zariski closure is a positive-dimensional \(F_k^N\)-periodic subvariety
of \(C\), hence is \(C\) itself.  This contradicts Sections 2--4.  Equivalently,
the Zariski-density statement in Section 4 and BGT Corollary 1.4 imply
directly that every proper curve meets the orbit only finitely.

This is a useful no-go theorem: a proposed proof cannot invoke
"dynamical Mordell--Lang propagation" from the one zero (1.4).  DML has the
opposite logical direction: **if infinitely many zeros have already been
obtained**, it organizes them into an invariant algebraic object.

## 6. Why the one relation does not reproduce itself

For the same polynomial \(P\), the next orbit point belongs to \(C\) exactly
when the genuinely new equation

\[
                         P(k\lambda,\theta^k)=0            \tag{6.1}
\]

holds.  Equation (1.4) alone supplies no algebraic implication (6.1).
At the generic level, the substitution

\[
                  X\longmapsto kX,\qquad Y\longmapsto Y^k              \tag{6.2}
\]

descends to an endomorphism of
\(\overline{\mathbb Q}[X,Y,Y^{-1}]/(P)\) only if

\[
                         P(X,Y)\mid P(kX,Y^k).             \tag{6.3}
\]

Condition (6.3) is exactly \(F_k(C)\subseteq C\); since both are curves it
gives equality, and Section 2 excludes it for a mixed relation curve.  A
single common complex zero of the two polynomials is vastly weaker than
divisibility.

Galois conjugation does not repair this.  If \(\sigma\in\operatorname{Aut}
(\mathbb C/\overline{\mathbb Q})\), then

\[
                         P(\sigma\lambda,\sigma\theta)=0,                \tag{6.4}
\]

but field automorphisms of \(\mathbb C\) are not continuous and do not
commute with analytic exponentiation.  There is no reason for
\((\sigma\lambda,\sigma\theta)=(k^n\lambda,\theta^{k^n})\), nor even for
\(\sigma\theta=e^{\alpha\sigma\lambda}\).  Requiring such compatibility
globally is again a correspondence or stability condition on \(C\), not a
consequence of one specialization.

## 7. Elimination produces moving curves, not repeated zeros

There is an exact operation that can look like propagation if the target
curve is not tracked.  Put \(K=k^n\), use \((U,V)\) for the target
coordinates, and define

\[
 R_n(U,V)=\operatorname{Res}_T
          \bigl(T^K-V,\ P(U/K,T)\bigr).                   \tag{7.1}
\]

The point \(T=\theta\) is a common root after
\((U,V)=(K\lambda,\theta^K)\), so

\[
                         R_n(K\lambda,\theta^K)=0.         \tag{7.2}
\]

An irreducible factor of \(R_n\) defines the image curve \(F_k^n(C)\).
Thus (7.2) says only

\[
                         F_k^n(p)\in F_k^n(C),             \tag{7.3}
\]

which is functorial tautology.  Since \(C\) is not preperiodic, these image
curves never repeat.

The degree ledger also exposes the cost.  If
\(a=\deg_XP\) and \(d=\deg_YP\), then (7.1) has the rough bounds

\[
                  \deg_U R_n\leq Ka,qquad \deg_VR_n\leq d.             \tag{7.4}
\]

The \(X\)-degree therefore grows at the same exponential scale \(K=k^n\)
as the orbit.  Multiplying the moving equations together gives one zero per
factor while paying the sum of these exponential degrees; it creates no
fixed-curve multiplicity surplus.

## 8. The exact finite Bezout bridge

Let \(\overline C\subset\mathbb P^1\times\mathbb P^1\) be the closure of
\(C\), of bidegree \((a,d)\).  For \(K=k^r\), write
\(F_K=F_k^r\).  The inverse-image curve

\[
                         F_K^{-1}(C)                      \tag{8.1}
\]

has bidegree \((a,Kd)\).  If \(C\) and \(F_K^{-1}(C)\) have no common
component, their intersection number is

\[
              (a,d)\cdot(a,Kd)=a(Kd)+da=ad(K+1).          \tag{8.2}
\]

Every affine point counted here is precisely a solution of (1.6).  Hence

\[
 \sum_{z\in C\cap F_K^{-1}(C)}
 I_z\bigl(C,F_K^{-1}(C)\bigr)\leq ad(K+1).                \tag{8.3}
\]

If an arithmetic or interpolation argument violates (8.3), Bezout forces a
common component.  Since \(C\) is irreducible, it is a component of
\(F_K^{-1}(C)\), so \(F_K(C)\subseteq C\); dimensions give equality.  The
periodic-curve classification then yields an immediate contradiction.

This gives three equivalent forms of the missing conditional input.

1. Produce more than \(ad(k^r+1)\) distinct conjugate or auxiliary points
   \(z_i\) with \(P(z_i)=P(F_k^r(z_i))=0\).
2. Produce fewer points but make the sum of their local intersection
   multiplicities exceed the same threshold.
3. Prove directly that \(P\) divides \(P(k^rX,Y^{k^r})\).

The second form is the natural interface with Hermite interpolation
determinants: high-order common jets can replace many distinct points.  But
the initial bad relation supplies only \(P(p)=0\), not even the second
zeroth-order equation \(P(F_k^r(p))=0\).  The bridge is therefore exact and
noncircular, while its arithmetic antecedent remains genuinely missing.

## 9. Ax--Schanuel and exceptional-intersection geometry

The analytic exponential leaf

\[
                L_\alpha=\{(z,e^{\alpha z}):z\in\mathbb C\}             \tag{9.1}
\]

is invariant under \(F_k\).  Ax's differential-algebraic theorem controls
positive-dimensional algebraic intersections with exponential graphs; see
[Ax, *On Schanuel's conjectures*, Annals of Mathematics 93 (1971),
252--268](https://annals.math.princeton.edu/1971/93-2/p03).  If a nonzero
polynomial vanished on an analytic arc of (9.1), functional transcendence
would indeed force a contradiction.

But the points \(k^n\lambda\) form a discrete set with no finite
accumulation.  One isolated intersection \(p\in C\cap L_\alpha\) does not
create an analytic arc, and the identity theorem does not apply.  If one
somehow first obtained infinitely many orbit intersections with the fixed
curve \(C\), dynamical Mordell--Lang and Section 2 would already give the
contradiction.  Thus the Ax--Schanuel and dynamical statements meet cleanly
at the same missing step: an arithmetic mechanism turning one isolated
specialization into enough fixed-curve zeros.

Medvedev--Scanlon is useful here as a warning about exceptional polynomial
dynamics: monomial maps can possess many invariant coordinate relations in
equal-weight tori.  In the present mixed additive/multiplicative system the
normalization-degree calculation (2.4)--(2.5) shows that no such mixed curve
survives.  The obstacle is not an unclassified exceptional curve; it is the
absence of the propagation antecedent in Section 8.

## 10. Result for the main route

The dynamical idea does not prove the anchored pair algebraically
independent, but it produces a rigorous reduction that can be reused:

\[
 \boxed{\text{bad relation}
 +\text{ propagation past }ad(k^r+1)
 \Longrightarrow\text{ periodic curve}
 \Longrightarrow\text{ Gelfond--Schneider contradiction}.}
 \tag{10.1}
\]

Any future use of coefficient conjugates, interpolation determinants,
theta lifts, or arithmetic approximants should therefore be tested against
the concrete target (1.6)--(1.5).  Merely constructing the moving resultant
curves (7.1), or invoking DML after only one point, does not move toward the
required surplus.

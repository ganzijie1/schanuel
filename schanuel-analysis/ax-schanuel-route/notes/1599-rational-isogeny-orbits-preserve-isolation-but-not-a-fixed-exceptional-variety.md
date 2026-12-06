# Note 1599. Rational-isogeny orbits preserve isolation but not a fixed exceptional variety

## 1. Verdict

Let

\[
 P=(a,e^a)\in V\cap\Gamma_n,
 \qquad V=\operatorname {Zcl}_{\overline{\mathbf Q}}(P),
\]

where $P$ is the isolated point furnished by Note 1579 for a hypothetical
minimal-arity counterexample.  Multiplication maps preserve the **standard
exponential anchor**, but they also move its algebraic container:

\[
 [m](x,y)=(mx,y^m),\qquad
 P_m=[m]P=(ma,e^{ma}),\qquad V_m=[m]V.                 \tag{1.1}
\]

The infinite orbit does not turn the isolated point into a
positive-dimensional branch to which Ax--Schanuel can be reapplied.  In
fact isolation is preserved at every $P_m$.  Usually the Chow degree of
$V_m$ is unbounded.  More decisively, even bounded Chow degree and a
positive-dimensional Hilbert closure do not suffice: there is an exact
degree-one family in which every anchored fibre intersection is isolated
and functional Ax--Schanuel is sharp on the total family.

Thus a Mordell--Lang or Hecke-orbit argument would need a new **fixed-target
recurrence theorem** (infinitely many $P_m$ in one low-dimensional
subvariety), not the tautological incidences $P_m\in V_m$.

## 2. Isolation is invariant under integral isogenies

Write $G_n=\mathbf G_a^n\times\mathbf G_m^n$ and let
$\Gamma_n=\{(z,e^z):z\in\mathbf C^n\}$.

### Theorem 2.1

Let $V\subset G_n$ be irreducible over $\overline{\mathbf Q}$, let
$P\in V(\mathbf C)$ be $\overline{\mathbf Q}$-generic on $V$, and
assume that the germ $(V\cap\Gamma_n)_P$ is zero-dimensional.  For every
integer $m\ne0$, put $V_m=[m]V$ and $P_m=[m]P$.  Then

1. $P_m$ is $\overline{\mathbf Q}$-generic on $V_m$;
2. $V\to V_m$ is finite etale in neighbourhoods of $P$ and $P_m$;
3. the germ $(V_m\cap\Gamma_n)_{P_m}$ is zero-dimensional.

### Proof

The ambient map $[m]$ is finite etale in characteristic zero.  Its
restriction to $V$ is finite onto the irreducible image $V_m$.  The
generic point $P$ avoids the proper ramification and singular loci, so the
restriction is a local analytic isomorphism at $P$.  Dominance also makes
$P_m$ generic.

Locally,

\[
 [m]^{-1}(\Gamma_n)
 =\coprod_{\zeta\in\mu_{|m|}^n}\{(z,\zeta e^z)\}.       \tag{2.1}
\]

The inverse branch through $P=(a,e^a)$ is precisely $\Gamma_n$.  Hence a
positive-dimensional germ in $V_m\cap\Gamma_n$ through $P_m$ would lift
to one in $V\cap\Gamma_n$ through $P$, a contradiction.  $\square$

The same conclusion holds for $A\in\mathrm {GL}_n(\mathbf Z)$, using

\[
 (x,y)\longmapsto(Ax,y^A),                              \tag{2.2}
\]

which preserves $\Gamma_n$.  For $A\in\mathrm {GL}_n(\mathbf Q)$, clear
denominators $N$ and use the finite correspondence

\[
 x'=Ax,\qquad (y_i')^N=\prod_jy_j^{(NA)_{ij}}.           \tag{2.3}
\]

The selected analytic branch still sends $e^a$ to $e^{Aa}$, but its
degree grows with the numerator/denominator complexity of $A$.  Coordinate
deletions give only finitely many shorter tuples; for the minimal
counterexample those tuples already fall under lower-arity Schanuel.

## 3. An exact unbounded-degree model

The degree obstruction is visible before any conjectural arithmetic.  In
$G_1$, take

\[
 V:\ y=x+1.                                             \tag{3.1}
\]

Choose a nonzero complex root $a$ of $e^a=a+1$ and set
$P=(a,e^a)$.  Such roots exist, for example from nonprincipal branches of
Lambert $W$.  The number $a$ is transcendental by
Lindemann--Weierstrass, so $P$ is $\overline{\mathbf Q}$-generic on
$V$.  Moreover $e^z-z-1$ has derivative $a$ at $a$, so the
intersection with $\Gamma_1$ is reduced and isolated there.

Eliminating $x,y$ after $[m]$ gives

\[
 V_m:\quad m^mY-(X+m)^m=0.                              \tag{3.2}
\]

Its closure in $\mathbf P^1_X\times\mathbf P^1_Y$ has bidegree
$(m,1)$.  Thus the orbit leaves every fixed-degree Chow variety.  At the
anchored point $X=ma$, the logarithmic derivative of (3.2) along the
graph is

\[
 1-\frac{m}{X+m}=\frac{a}{a+1}\ne0,                    \tag{3.3}
\]

in agreement with Theorem 2.1.

This example is not a Schanuel counterexample; it proves only that no
bounded-degree incidence family is supplied formally by the isogeny orbit.

## 4. Bounded Chow degree still does not create an Ax branch

There is also a sharp counterexample to the stronger proposed inference

\[
 \text{bounded degree + positive-dimensional Hilbert closure}
 \Longrightarrow\text{positive-dimensional exceptional fibre}. \tag{4.1}
\]

Fix $0\ne c\in\overline{\mathbf Q}$, and set

\[
 V_c=\{x=c\}\subset G_1,
 \qquad P=(c,e^c).
\]

Then $P$ is generic on the degree-one curve $V_c$, and

\[
 V_m=[m]V_c=\{X=mc\},\qquad P_m=(mc,e^{mc}).             \tag{4.2}
\]

All $V_m$ have degree one.  Their Hilbert points are Zariski dense in the
line parametrising the universal family

\[
 \mathcal V=\{(s,X,Y):X=cs\}\longrightarrow\mathbf A^1_s. \tag{4.3}
\]

Every fibre meets $\Gamma_1$ at the single reduced point
$(cs,e^{cs})$.  The anchored section

\[
 s\longmapsto(s,cs,e^{cs})                              \tag{4.4}

\]
is analytic, not algebraic.  Its Zariski closure is all of $\mathcal V$:
there is no polynomial relation between $s$ and $e^{cs}$.  Consequently

\[
 \dim\operatorname {Zcl}(s,cs,e^{cs})=2=1+1,            \tag{4.5}
\]

exactly the differential Ax--Schanuel lower bound (one varying parameter
plus rational rank one).  The parameter direction consumes the extra
dimension; it does not create a positive-dimensional intersection inside a
fibre.

This model is again not of minimal-counterexample dimension.  Its scope is
logical and exact: finite etaleness, generic anchored points, isolation,
bounded degree, and a positive-dimensional Hilbert closure alone do not
imply the desired exceptional branch.  Any theorem exploiting the defect-one
ledger must use that ledger essentially.

## 5. Why Chow closure and orbit theorems stop

Suppose an infinite subsequence of $V_m$ did have bounded degree in a
fixed compactification.  Its Chow points lie in a finite-type Chow variety,
and their Zariski closure may have positive dimension.  The universal Chow
incidence is algebraic, but the selected condition

\[
                           Y=e^X                         \tag{5.1}

\]
is not.  Zariski closure of the selected pairs can therefore fill the
universal incidence, as (4.3)--(4.5) demonstrate.  The integer sequence has
no finite analytic accumulation; compactifying sends it to the boundary,
where the exponential has an essential singularity.  Hence neither route
produces a local graph germ.

Mordell--Lang-type statements concern intersections of a **fixed** algebraic
subvariety with a finitely generated subgroup.  Hecke-orbit closure
statements likewise work in a fixed moduli target with special
correspondences.  Here one only knows

\[
                           P_m\in V_m,                    \tag{5.2}

\]
and both sides move.  If one could instead prove $P_m\in W$ for infinitely
many $m$ for a fixed $\overline{\mathbf Q}$-variety $W$ of dimension
below the Ax bound, then the orbit closure could become useful.  Nothing in
minimality or coordinate deletion supplies such a $W$.

There is also a degree/accumulation tradeoff for rational scalings.  A
sequence $q_k\in\mathbf Q$ with a finite analytic accumulation requires
unbounded numerator or denominator, while the correspondences (2.3) then
have unbounded degree.  Bounded-complexity rational isogenies form a finite
set.

## 6. Exact remaining positive target

The orbit idea can advance the proof only through an additional theorem of
one of the following genuinely stronger forms:

1. **fixed-target recurrence:** infinitely many $P_m$ lie in one
   $\overline{\mathbf Q}$-subvariety whose dimension violates the Ax bound;
2. **defect-one Chow rigidity:** bounded-degree recurrence of the particular
   minimal $V_m$ forces a rational weakly-special quotient of the original
   tuple;
3. **arithmetic degree growth:** unbounded Chow degree yields a product-formula
   estimate at the transcendental anchored point.

The third statement presently lacks even a number-field height at $P$,
and the first two are not consequences of known orbit-closure theorems.
Therefore rational isogenies are anchor-preserving probes, but not yet the
missing isolated-point bridge.

The exact checker `tools/check-rational-isogeny-orbit-hilbert-no-go.py`
verifies the image elimination, bidegree growth, transversality, the
degree-one Hilbert family, and the rational-correspondence complexity
ledger.

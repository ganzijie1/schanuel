# Note 2039. Tate--elliptic degeneration preserves the periods but not an algebraic special family

## 1. Target and verdict

Let

\[
 \Omega=2\pi i,\qquad b=\log\alpha,qquad
 \alpha\in\overline{\mathbf Q}^{*}\text{ not a root of unity}.    \tag{1.1}
\]

The first Tate--log separation problem \(\mathrm{TLS}_1\) asks whether
\(b\) and \(\Omega\) are algebraically independent.  Can one embed the
Kummer 1-motive

\[
 [\mathbf Z\longrightarrow\mathbf G_m],\qquad1\longmapsto\alpha, \tag{1.2}
\]

into a positive-dimensional family of elliptic curves, use theta or modular
forms, and make a putative polynomial relation between \(b\) and \(\Omega\)
an exceptional intersection to which mixed Shimura Ax--Schanuel applies?

There is a canonical formal construction, but not the required algebraic
one.  On the Tate curve

\[
 E_q(\mathbf C)=\mathbf C^*/q^{\mathbf Z},\qquad0<|q|<1,           \tag{1.3}
\]

the point \(P_\alpha(q)=[\alpha]\) has elliptic logarithm \(b\), while
the invariant differential \(du/u\) has period \(\Omega\).  These two
numbers remain literally constant as \(q\) varies, and the construction
extends formally to the nodal \(\mathbf G_m\)-fiber at \(q=0\).

Three obstructions prevent this from proving TLS.

1. If \(q\) is algebraic, the Stephanois theorem says \(j(E_q)=J(q)\)
   is transcendental.  If the elliptic moduli point is algebraic, its Tate
   parameter is transcendental.  The algebraic local parameter and the
   algebraic elliptic fiber cannot be retained simultaneously.
2. The formal section \(u=\alpha\) has constant nonrational Betti
   coordinates.  In a nonisotrivial algebraic elliptic scheme, an algebraic
   section with constant Betti map is torsion.  Since \(\alpha\) is not a
   root of unity, this formal section cannot algebraize to the desired
   section over an algebraic modular curve.
3. The ordinary universal elliptic curve records the normalized coordinate
   \(r=b/\Omega\), not the absolute scale \(b,\Omega\).  The transcendence
   of \(r\) is already a Gel'fond--Schneider consequence.  TLS is the
   missing cross-degree separation after the Hodge scale is restored.

Mixed Ax--Schanuel gives the expected dimension for the nonalgebraic Tate
arc; it supplies no atypical component.  Theta functions make the formal
construction explicit but do not repair algebraicity, specialness, or the
loss of scale.

## 2. The exact Tate construction

Choose \(\tau_E\in\mathfrak H\) with

\[
 q=e^{2\pi i\tau_E}=e^{\Omega\tau_E}.                  \tag{2.1}
\]

The logarithm of (1.3) is

\[
 E_q(\mathbf C)\simeq
 \mathbf C/(\Omega\mathbf Z+\log q\,\mathbf Z).        \tag{2.2}
\]

For the canonical invariant differential,

\[
 \int_{|u|=1}\frac{du}{u}=\Omega,qquad
 \int_1^\alpha\frac{du}{u}=b\pmod{\Omega\mathbf Z+\log q\,\mathbf Z}.
                                                               \tag{2.3}
\]

Thus the two Kummer periods occur exactly, not merely as limits.  At
\(q=0\), the generalized Tate curve is the nodal cubic whose smooth locus
is \(\mathbf G_m\), and \(P_\alpha(q)\) specializes to \(\alpha\).

The standard Tate coordinates make the arithmetic of the formal germ
equally explicit:

\[
 X(u,q)=\frac{u}{(1-u)^2}+
 \sum_{n\ge1}\left(
 \frac{q^nu}{(1-q^nu)^2}+
 \frac{q^nu^{-1}}{(1-q^nu^{-1})^2}-
 \frac{2q^n}{(1-q^n)^2}\right).                       \tag{2.4}
\]

For \(u=\alpha\),

\[
 X(\alpha,q)=\frac{\alpha}{(1-\alpha)^2}
 +(\alpha+\alpha^{-1}-2)q+O(q^2)\in\overline{\mathbf Q}[[q]],   \tag{2.5}
\]

and the analogous \(Y(\alpha,q)\) also has algebraic coefficients.  The
theta product

\[
 \Theta(u,q)=(1-u)\prod_{n\ge1}(1-q^nu)(1-q^n/u)       \tag{2.6}
\]

satisfies \(\Theta(qu,q)=-u^{-1}\Theta(u,q)\) and gives the same quotient
geometry.  Therefore theta functions do construct the desired formal point.

This is the strongest unconditional positive arrow:

\[
 \boxed{\text{Kummer 1-motive at }q=0}
 \longrightarrow
 \boxed{(\operatorname{Tate}(q),P_\alpha(q),du/u)
         \text{ over }\overline{\mathbf Q}[[q]]}.       \tag{2.7}
\]

It is a formal/arithmetic-power-series arrow, not an algebraic family of
number-field fibers with algebraic marked points and differential.

## 3. The q-parameter collision

The Tate invariant is

\[
 J(q)=q^{-1}+744+196884q+\cdots.                       \tag{3.1}
\]

The theorem of Barre-Sirieix, Diaz, Gramain, and Philibert states

\[
 0<|q|<1\quad\Longrightarrow\quad
 \{q,J(q)\}\not\subset\overline{\mathbf Q}.            \tag{3.2}
\]

Consequently:

- choosing algebraic \(q\) preserves an arithmetic value of the local
  coordinate but produces a transcendental moduli point;
- choosing an elliptic curve over \(\overline{\mathbf Q}\), hence algebraic
  \(j\), forces every corresponding analytic Tate parameter \(q\) to be
  transcendental.

There is no contradiction with the algebraic formal model over
\(\overline{\mathbf Q}[[q]]\).  There \(q\) is a formal cusp coordinate,
not a selected algebraic complex number whose fiber is claimed to be over a
number field.  Specializing a power series with algebraic coefficients at
an algebraic argument need not give an algebraic value; (3.2) says that the
universal modular series is a decisive example.

This also explains why modular-form theorems do not directly target
\(\pi,\log2\).  Nesterenko proves

\[
 \operatorname {trdeg}_{\mathbf Q}
 \mathbf Q(q,E_2(q),E_4(q),E_6(q))\ge3,                \tag{3.3}
\]

but neither \(\log\alpha\) nor its selected branch is one of these modular
values.  At special choices such as \(q=e^{-2\pi}\), (3.3) yields striking
results involving \(\pi,e^\pi\), and gamma values because the modular
parameter was chosen from \(\pi\).  There is no analogous algebraic-modular
identity inserting \(\log2\) while retaining an algebraic elliptic fiber.

## 4. The marked Tate section does not algebraize

Normalize the elliptic lattice to \(\mathbf Z+\tau_E\mathbf Z\).  The point
\([\alpha]\) then has the constant Betti lift

\[
 z=r:=\frac{b}{\Omega}.                                \tag{4.1}
\]

It is non-torsion.  Indeed on the formal Tate curve, \([\alpha]\) would be
\(N\)-torsion only if

\[
 \alpha^N=q^m                                           \tag{4.2}
\]

for some \(m\in\mathbf Z\).  In
\(\overline{\mathbf Q}((q))\), a nonzero constant can equal \(q^m\) only
when \(m=0\); then (4.2) says \(\alpha^N=1\).

Suppose nevertheless that the formal section algebraized over a
nonisotrivial algebraic curve mapping to a modular curve.  Its Betti map
would be locally constant, with coordinates \((r,0)\).  Manin's theorem of
the kernel, in the form used in the Betti-map theory of
Andre--Corvaja--Zannier, says that an algebraic section with constant Betti
coordinates in a family without fixed part is torsion.  This contradicts
(4.2).

Equivalently, an algebraic section of the required kind could exist only
when \(r\in\mathbf Q\), in which case
\(\alpha=e^{2\pi ir}\) is a root of unity.  For a TLS input it cannot exist.

This pinpoints what the formal q-expansion principle does and does not say:
it algebraizes the universal generalized elliptic curve over the completed
cusp, but does not turn every formal point with algebraic q-expansion into a
section on a Zariski neighborhood of the modular curve.

## 5. Mixed Shimura Ax--Schanuel has the expected dimension

Take full level \(N\ge3\), so the universal elliptic curve

\[
 \mathcal E(N)\longrightarrow Y(N)                        \tag{5.1}
\]

is a Kuga mixed Shimura variety.  Its dimensions are

\[
 \dim Y(N)=1,qquad\dim\mathcal E(N)=2.                  \tag{5.2}
\]

In the uniformizing space \(\mathfrak H\times\mathbf C\), consider

\[
 \widetilde C_r=\{(\tau_E,z):z=r\}.                    \tag{5.3}
\]

It has dimension one.  If \(r\in\mathbf Q\), its image is a torsion
section and its smallest bi-algebraic closure has dimension one.  If
\(r\notin\mathbf Q\), the classification of bi-algebraic subvarieties gives

\[
 \overline{u(\widetilde C_r)}^{\rm Zar}=\mathcal E(N),qquad
 \dim=2.                                                \tag{5.4}
\]

For non-torsion algebraic \(\alpha\), \(r\notin\mathbf Q\).  In fact
Gel'fond--Schneider gives the stronger fact that \(r\) is transcendental.

Gao's mixed Ax--Schanuel inequality for the graph of the uniformization is

\[
 \dim Z^{\rm Zar}-\dim Z
 \ge \dim\langle u(Z)\rangle_{\rm bi}.                 \tag{5.5}
\]

For the graph over (5.3), the right-hand side is two and \(\dim Z=1\), so

\[
 \dim Z^{\rm Zar}\ge3.                                 \tag{5.6}
\]

The evident algebraic carrier \(\{z=r\}\times\mathcal E(N)\) already has
dimension three.  Hence the Tate arc realizes the expected Ax--Schanuel
dimension exactly.  There is no deficit and no exceptional component from
which specialness could be inferred.

This dimension count also prevents a common reversal of logic.  Mixed
Ax--Schanuel classifies a dimension excess after an algebraic incidence has
been supplied.  It does not algebraize the dense analytic section
\(u(\widetilde C_r)\).

## 6. Ordinary mixed Shimura geometry loses the Hodge scale

The normalized universal elliptic curve sees \(\tau_E\) and
\(r=b/\Omega\).  It does not separately remember \(b\) and \(\Omega\),
because rescaling an invariant differential rescales every period and
elliptic logarithm together.  But

\[
 r=\frac{\log\alpha}{2\pi i}\text{ is transcendental}              \tag{6.1}
\]

is already known; it is strictly weaker than algebraic independence of
\(b\) and \(\Omega\).  Note 2041 identifies the missing information as
cross-degree separation.

To retain the scale one must pass at least to the nonzero Hodge bundle and
the pointed universal curve

\[
 \mathcal E(N)\times_{Y(N)}\lambda^\times,qquad\dim=3.             \tag{6.2}
\]

or to an enlarged mixed Shimura/universal vector-extension period space.
The choice \(du/u\), whose cycle period is exactly \(2\pi i\), is canonical
in the formal Tate chart but not a global algebraic trivialization of the
Hodge bundle.  The selected equality \(\Omega=2\pi i\) is a comparison
period, not an algebraic coordinate on \(Y(N)\).

Thus adding a Hodge frame restores the target numbers but also restores the
original period problem.  No current enlarged mixed Ax--Schanuel theorem
says that an isolated polynomial relation among the fixed comparison
periods is a Hodge tensor or a special subvariety.

## 7. Elliptic logarithm and period theorems

For an elliptic curve \(E/\overline{\mathbf Q}\), algebraic invariant
differential, and algebraic points, Wustholz's analytic subgroup theorem
gives powerful linear independence statements for elliptic periods and
elliptic logarithms.  Huber--Wustholz similarly classifies all
\(\overline{\mathbf Q}\)-linear relations among 1-periods.

They do not prove TLS for two reasons.

1. They control linear relations, whereas TLS begins with inhomogeneous
   polynomial relations between different tensor degrees.
2. If an algebraic elliptic fiber is identified analytically with \(E_q\),
   an algebraic invariant differential pulls back as
   \(c\,du/u\).  The theorems concern
   \(c\Omega,c\log q,cb\).  The scale \(c\) is not known algebraic, and the
   canonical Tate differential need not descend as the chosen algebraic
   differential.

Passing to tensor powers linearizes monomials but leaves the 1-motive
category at degree two, exactly as in Note 2033.  Elliptic degeneration does
not add a theorem identifying the resulting cross-weight numerical relation
with a motivic tensor.

## 8. The missing conditional bridge

One can state the desired new input precisely.

> **Boundary Kummer speciality \(\mathrm{BKS}_\alpha\) (OPEN).**  If a
> polynomial \(F\in\overline{\mathbf Q}[X,Y]\setminus\{0\}\) satisfies
> \(F(\log\alpha,2\pi i)=0\), then the formal Tate period arc
> \((\operatorname{Tate}(q),P_\alpha(q),du/u)\) is contained in a proper
> algebraic special subvariety of a framed mixed-period space, and this
> special subvariety descends to the Kummer boundary motive.

For non-torsion \(\alpha\), the bi-algebraic audit above leaves no proper
special subvariety in the unframed universal elliptic curve.  A framed
version of BKS would therefore force a new rational tensor and contradict
the Kummer motive's expected genericity, proving TLS.  But BKS is not a
consequence of mixed Ax--Schanuel: it promotes one nonlinear numerical
relation at a boundary comparison point to an algebraic Hodge locus.

The cleanest conditional arrow remains the direct one:

\[
 \boxed{\text{Grothendieck period conjecture for }[\mathbf Z\to\mathbf G_m]}
 \Longrightarrow
 \operatorname {trdeg}_{\overline{\mathbf Q}}
 \overline{\mathbf Q}(\Omega,b)=2
 \Longrightarrow\mathrm {TLS}_1.                       \tag{8.1}
\]

Uniformly in several independent \(\alpha_i\), this is the toric Kummer
period-torsor condition already isolated in Notes 2024 and 2030.  The
elliptic family is a useful geometric compactification of the same motive,
not a weaker conditional hypothesis.

## 9. Status and decision ledger

| arrow | status | result |
|---|---|---|
| Kummer motive \(\to\) formal Tate family with \(b,\Omega\) constant | proved | exact degeneration exists |
| algebraic \(q\) and algebraic \(j(q)\) | impossible by Stephanois theorem | no arithmetic complex fiber from algebraic q |
| constant nonrational Betti section \(\to\) algebraic section | impossible in a nonisotrivial family | Manin-kernel obstruction |
| theta/q-expansion coefficients algebraic \(\to\) values algebraic | false | formal arithmetic is not value arithmetic |
| mixed Ax--Schanuel on the Tate arc | proved | exact expected dimension \(3\), no specialness |
| Wustholz/Huber--Wustholz | proved | linear 1-period layer only |
| BKS | open/new | would be the missing boundary-specialization theorem |
| Kummer GPC \(\to\) TLS | conditional | strongest clean closure |

The route is therefore worth retaining only in this sharpened form: seek a
boundary theorem that converts cross-weight comparison-period relations
into algebraic tensors.  More theta expansions or higher-order degeneration
calculations, without such a theorem, remain on the formal nonalgebraic arc
and cannot trigger mixed Shimura specialness.

## 10. Primary sources

1. J. Tate,
   [*A review of non-Archimedean elliptic functions*](https://people.math.harvard.edu/~ctm/home/text/others/tate/tate-unif/tate-unif.pdf),
   including the universal curve over \(\mathbf Z[[q]][q^{-1}]\), theta
   functions, and \(\mathbf G_m/q^{\mathbf Z}\) uniformization.
2. K. Barre-Sirieix, G. Diaz, F. Gramain, and G. Philibert,
   [*Une preuve de la conjecture de Mahler--Manin*](https://doi.org/10.1007/S002220050044),
   Invent. Math. **124** (1996), 1--9.
3. Yu. V. Nesterenko,
   [*Modular functions and transcendence questions*](https://www.mathnet.ru/eng/sm158),
   Sb. Math. **187** (1996), 1319--1348.
4. Z. Gao,
   [*Mixed Ax--Schanuel for the universal abelian varieties and some applications*](https://arxiv.org/abs/1806.01408),
   Compos. Math. **156** (2020), 2263--2297.
5. Y. Andre, P. Corvaja, and U. Zannier,
   [*The Betti map associated to a section of an abelian scheme*](https://arxiv.org/abs/1802.03204),
   Invent. Math. **222** (2020), 161--202.
6. G. Wustholz,
   [*Algebraische Punkte auf analytischen Untergruppen algebraischer Gruppen*](https://annals.math.princeton.edu/1989/129-3/p03),
   Ann. of Math. **129** (1989), 501--517.
7. A. Huber and G. Wustholz,
   [*Transcendence and linear relations of 1-periods*](https://arxiv.org/abs/1805.10104).

Run

    python tools/check-note2039-tate-elliptic-degeneration.py

# Note 1773. The two weak endpoints remain open and have different missing bridges

## 1. Verdict

Put

\[
 x=\log 2,\qquad y=\log 3.
\]

Neither

\[
 xy\notin\mathbf Q
 \quad\hbox{nor}\quad
 \pi+e\notin\mathbf Q                                      \tag{1.1}
\]

is presently known.  In fact, the stronger assertions that (xy) is
transcendental and that \(\pi+e\) is transcendental are also open.  This is
not changed by the six exponentials theorem, the four exponentials
conjecture in its standard form, Lindemann--Weierstrass,
Gelfond--Schneider, Baker's theorem, Nesterenko's modular theorem, the
Grothendieck period conjecture as a conjecture, or the September 2026
OpenAI preprint on the irrationality exponent of \(\pi\).

The two targets have different shapes.

* (xy) is a degree-two **mixed Kummer period**.  Its contradiction
  hypothesis gives the reciprocal orbit

  \[
     x=\sqrt q,s,\qquad y={\sqrt q\over s},qquad q=xy\in\overline{\mathbf Q}.
                                                               \tag{1.2}
  \]

* \(\pi+e\) mixes a Tate period with an exponential value.  Ordinary
  pure-period results do not contain (e), while a toric 1-motive that
  contains (e=e^1) has (e) in its field of definition.

Consequently the current real anchored theorem, even if its missing
Hermite--Pluecker height lemma were proved, implies neither endpoint.

## 2. The exact unconditional baseline for \(\log2,\log3\)

Unique factorization gives the rational linear independence of (x,y):

\[
 ax+by=0,quad a,b\in\mathbf Z
 \Longrightarrow 2^a3^b=1
 \Longrightarrow a=b=0.                                  \tag{2.1}
\]

Gelfond--Schneider strengthens the quotient statement to

\[
                         {x\over y}\ \hbox{transcendental}. \tag{2.2}
\]

Indeed, if (x/y\) were algebraic, it could not be rational by (2.1), and

\[
                         3^{x/y}=2                         \tag{2.3}
\]

would contradict Gelfond--Schneider.  Baker's nonhomogeneous linear-forms
theorem gives the still stronger linear statement

\[
                 1,x,y\quad\hbox{linearly independent over }
                 \overline{\mathbf Q}.                    \tag{2.4}
\]

None of (2.1)--(2.4) controls the quadratic monomial (xy).  In
particular, the provisional equation

\[
                          xy=q\in\overline{\mathbf Q}^{*}  \tag{2.5}
\]

is compatible with (2.4): it is not a linear relation among (1,x,y).
The 2024 Calegari--Dimitrov--Tang paper explicitly records that even the
irrationality of \(\log2\log3\) is unknown.  Its Theorem C proves instead
the irrationality of

\[
 \log(1+1/m)\log(1+1/n)
 \quad\text{when}\quad |m/n-1|<10^{-6},                    \tag{2.6}
\]

for the stated integral parameters.  The endpoint ((2,3)) is not in
that near-diagonal family.

## 3. The shortest conditional chain for the logarithm product

Because (x,y) are rationally independent and (e^x=2,e^y=3) are
algebraic, the rank-two instance of Schanuel gives

\[
 \operatorname {trdeg}_{\mathbf Q}\mathbf Q(x,y,2,3)\ge2,
 \quad\text{hence}\quad
 \operatorname {trdeg}_{\mathbf Q}\mathbf Q(x,y)=2.        \tag{3.1}
\]

Thus the shortest standard chain is

\[
 \boxed{\operatorname{SC}(x,y)
   \Longrightarrow x,y\text{ algebraically independent}
   \Longrightarrow xy\text{ transcendental}.}             \tag{3.2}
\]

The generalized period conjecture for the Kummer 1-motive carrying the
points (2,3) gives the same conclusion.  Here that motive is defined
over \(\overline{\mathbf Q}\), so unlike the \(\pi+e\) case there is no
transcendental base-field anchor.  This is nevertheless conditional: the
required mixed 1-motive period inequality is not a theorem supplied by
the recent pure abelian-CM result.

### 3.1 Why six exponentials does not close (2.5)

The six exponentials theorem says that if (u_1,u_2) and
(v_1,v_2,v_3) are separately rationally independent, at least one of
the six \(e^{u_i v_j}\) is transcendental.  Under (2.5), the most direct
grids already contain a known transcendental entry.  For example the
columns (1,x,y) give (e^{xy}=e^q), transcendental by
Lindemann--Weierstrass.  The reciprocal columns (1,1/x,1/y) give the
entry (e).  Thus the theorem's conclusion is satisfied rather than
contradicted.

This is the exact qualitative mismatch: six exponentials certifies one
transcendental exponential in a (2\times3) grid; (2.5) asks it to
exclude a specified quadratic relation between two logarithms.

### 3.2 Four exponentials is not the missing product theorem

The standard four exponentials conjecture only replaces the (2\times3)
grid by a (2\times2) grid and concludes that one exponential is
transcendental.  Applying it to the natural grids above again permits
the already known entries (e) or (e^q) to witness the conclusion.
It does not assert that a determinant or a product of two logarithms is
transcendental.  Stronger algebraic-independence conjectures for
logarithms would imply the target, but those are essentially the missing
input rather than a proved four-exponentials consequence.

## 4. The anchored theorem and OTCRC do not imply the log product

The conditional conclusion of Note 1724 has the form

\[
 \log b\quad\text{and}\quad b^\alpha
 \quad\text{are algebraically independent},                \tag{4.1}
\]

where (b>0) is algebraic and \(\alpha\) is a real algebraic irrational.
If (2.5) holds and (b=2), then representing (3) as a power of (2)
requires

\[
                         \alpha={y\over x}={q\over x^2}.    \tag{4.2}
\]

The number in (4.2) is transcendental by (2.2), not algebraic.  Hence
(4.1) cannot be applied.  Equivalently, after choosing a square root of
(q), (1.2) has reciprocal directions (s,1/s), not one algebraic
projective direction.

OTCRC also does not follow from (2.5).  On the radial orbit

\[
 (tx,ty,2^t,3^t)
\]

the equation (X_1X_2=q) holds only at (t=1), not on an accumulating
set.  After adjoining the scalar (T=t), the fixed equation

\[
                         X_1X_2-qT^2=0                       \tag{4.3}
\]

is purely additive.  It supplies no Laurent equation in the toric
coordinates and therefore no genuine toric cut.  The fixed-exact-cut
theorem of Note 1762 correctly leaves (4.3) untouched.

The exact weaker theorem that would suffice is a **reciprocal Kummer
exclusion**:

> For multiplicatively independent positive algebraic (b,c), no
> nonzero algebraic (q) satisfies
> \((\log b)(\log c)=q\).

For the single target it is enough to prove

\[
       \alpha\in\overline{\mathbf Q}^{*}
       \Longrightarrow
       \exp\!\left({\alpha\over\log2}\right)\ne3.          \tag{4.4}
\]

This is much weaker than Schanuel but is not a consequence of the
current anchored theorem.  The reciprocal Ferrers packet in Notes
730--749 genuinely addresses this geometry: arbitrary fixed Ferrers
shapes are sign-regular in a sufficiently small cusp chamber.  Notes
747 and 908 show why this is not yet an irrationality proof: a fixed
large chamber fails, while the proved cusp width and outer-radius growth
do not give the required arithmetic surplus.  Thus the honest current
output is finite-shape determinant nonvanishing, not (4.4).

## 5. The exact unconditional baseline for \(\pi+e\)

Lindemann--Weierstrass proves separately that (e) and \(\pi) are
transcendental.  It does not control their sum.  An elementary symmetric
polynomial argument does give the useful disjunction

\[
             \boxed{\text{at least one of }\pi+e,\ \pi e
                    \text{ is transcendental}.}             \tag{5.1}
\]

Indeed, if both the sum and product were algebraic, then (e,\pi) would
be roots of a quadratic polynomial over \(\overline{\mathbf Q}\), hence
algebraic.  More precisely,

\[
 \pi+e\in\overline{\mathbf Q}\Longrightarrow \pi e
 \notin\overline{\mathbf Q},                                \tag{5.2}
\]

and conversely.  This does not select which member is transcendental.

Schanuel applied to the rationally independent numbers (1,i\pi) gives

\[
 \operatorname {trdeg}_{\mathbf Q}
 \mathbf Q(1,i\pi,e,-1)\ge2,
\]

so \(\pi,e\) are algebraically independent.  Hence the shortest
conditional chain is

\[
 \boxed{\operatorname{SC}(1,i\pi)
   \Longrightarrow \pi,e\text{ algebraically independent}
   \Longrightarrow \pi+e\text{ transcendental}.}           \tag{5.3}
\]

Nesterenko proved that \(\pi\) and (e^\pi) are algebraically independent.
This does not replace (e^\pi) by (e).  If
\(\pi+e=a\in\overline{\mathbf Q}\), then

\[
 e^\pi=e^{a-e},                                             \tag{5.4}
\]

which supplies no algebraic relation between \(\pi\) and (e^\pi).
Gelfond--Schneider proves the transcendence of (e^\pi=(-1)^{-i}), but
again does not couple (e=e^1) to \(\pi\).

The generalized 1-motive formulation of (5.3) is also still
conjectural.  The toric point is ((e,-1)), so the natural field of
definition already contains (e).  A numerical generalized-period
inequality must couple this base-field element to the Tate period.  The
proved function-field Ax--Schanuel and pure abelian-CM results do not give
that isolated numerical coupling.

## 6. Why the OpenAI \(\mu(\pi)=2\) method does not prove \(\pi+e\)

Grant the main theorem of the September 24, 2026 OpenAI preprint:

\[
                             \mu(\pi)=2.                       \tag{6.1}
\]

Its arithmetic determinant is designed for rational approximants
(p/q\) to \(\pi\).  After denominator clearing, the selected determinant
is a nonzero Gaussian integer; translation by (2\pi i) and a collision
estimate then contradict approximations of exponent (>2).  This proves
a one-number rational-approximation statement, not an algebraic relation
between \(\pi\) and (e).

There is an especially sharp compatibility check.  The classical
continued fraction of (e) gives

\[
                              \mu(e)=2.                         \tag{6.2}
\]

For rational (r), irrationality exponent is invariant under the affine
map (z\mapsto r-z).  Therefore

\[
 \pi+e=r\in\mathbf Q
 \quad\Longrightarrow\quad
 \mu(\pi)=\mu(r-e)=\mu(e)=2,                                \tag{6.3}
\]

which agrees exactly with (6.1).  Thus even the rational-sum
contradiction hypothesis does not violate the sharp exponent theorem.
For an algebraic irrational sum there is not even this rational affine
invariance.  To use the determinant for \(\pi+e\), one would need a new
fixed-number-field determinant simultaneously encoding rational
approximants and the exponential identity (e=e^1); the preprint
contains no such coupling.

## 7. Strict status table

| Input | What it proves | (xy) | \(\pi+e\) |
|---|---|---:|---:|
| Lindemann--Weierstrass | nonzero algebraic exponent has transcendental exponential | no | separate transcendence only |
| Gelfond--Schneider | algebraic irrational powers of algebraic bases | (x/y) transcendental, not (xy) | (e^\pi) transcendental, not the sum |
| Baker | algebraic linear independence of (1,x,y) | quadratic relation survives | no common logarithmic packet |
| six exponentials | one transcendental entry in (2\times3) grid | conclusion already witnessed | conclusion already witnessed by (e) |
| four exponentials | conjectural one-entry conclusion in (2\times2) grid | too qualitative in natural grid | too qualitative in natural grid |
| Nesterenko | \(\pi,e^\pi\) algebraically independent | unrelated | does not replace (e^\pi) by (e) |
| generalized period conjecture | expected dimension inequality | would prove it | would prove it, but base contains (e) |
| OpenAI \(\mu(\pi)=2\) preprint | sharp rational approximation to \(\pi\) | unrelated | compatible with a rational sum |
| conditional anchored theorem, Note 1724 | independence of \(\log b,b^\alpha\), algebraic \(\alpha\) | reciprocal parameter is transcendental | wrong anchor shape |
| fixed exact cut, Note 1762 | classifies a fixed accumulating radial equation | (4.3) is additive | no fixed arithmetic cut supplied |

## 8. Honest next targets

There are three noncircular targets, in increasing strength.

1. **Already unconditional:** retain (2.2), (2.4), and (5.1)--(5.2) as
   the exact baseline.  These are not the desired irrationalities.
2. **Reciprocal packet target:** prove (4.4), equivalently the
   (b=2,c=3) reciprocal Kummer exclusion.  The present package supplies
   finite-shape cusp nonvanishing but still lacks a polynomial-width
   arithmetic chamber or an equivalent uniform content gain.
3. **Mixed Tate--exponential target for \(\pi+e\):** construct a
   determinant whose nonzero lower bound lives in one fixed number field
   and whose analytic upper bound uses both (e^1=e) and
   (e^{i\pi}=-1).  A determinant involving only rational approximation
   to \(\pi) cannot distinguish the hypothetical rational affine
   relation (6.3).

The logarithm product is therefore the closer target for this repository:
its reciprocal Ferrers geometry is already present.  It is not close in
the sense of a proved irrationality theorem; the missing uniform
arithmetic surplus remains a genuine theorem, not a finite computation.

## 9. Primary sources

* A. Baker, *Linear forms in the logarithms of algebraic numbers*,
  Mathematika **13** (1966), 204--216,
  https://doi.org/10.1112/S0025579300003971.
* K. Ramachandra, *Contributions to the theory of transcendental numbers
  I*, Acta Arith. **14** (1968), 65--72,
  https://doi.org/10.4064/aa-14-1-65-72.  This is an original source for
  the six exponentials theorem; the result was also announced by Lang.
* M. Waldschmidt, *Linear Independence of Logarithms*, especially
  Theorem 1.7 and Conjecture 1.8,
  https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/LIL.pdf.
* Yu. V. Nesterenko, *Modular functions and transcendence questions*,
  Sb. Math. **187** (1996), 1319--1348,
  https://doi.org/10.1070/SM1996v187n09ABEH000158.
* C. Bertolin, *Periodes de 1-motifs et transcendance*, J. Number Theory
  **97** (2002), 204--221,
  https://iris.unito.it/bitstream/2318/103562/1/JournalOfNumberTheory1.pdf.
* F. Calegari, V. Dimitrov, Y. Tang, *The linear independence of
  (1,\zeta(2),L(2,\chi_{-3}))*, Section 14, arXiv:2408.15403v2,
  https://arxiv.org/abs/2408.15403.
* OpenAI, *The irrationality exponent of \(\pi\) is 2*, September 24,
  2026 preprint,
  https://github.com/openai/math/tree/main/preprints/The-irrationality-exponent-of-pi-is-2-September-24-2026.

The last item is a recent preprint.  The interface conclusions in Section
6 remain valid even if its main theorem is granted in full.

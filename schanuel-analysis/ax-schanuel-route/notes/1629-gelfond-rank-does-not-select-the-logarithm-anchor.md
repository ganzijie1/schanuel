# Note 1629. Gel'fond rank does not select the logarithm anchor

## 1. The packet and the target

Let

\[
 \beta\in\overline{\mathbf Q}^{\times}\setminus\{1\},\qquad
 \lambda=\log\beta,\qquad
 \alpha\in\overline{\mathbf Q},\qquad
 d=[\mathbf Q(\alpha):\mathbf Q],
                                                               \tag{1.1}
\]

and define, using the fixed branch \(\lambda\),

\[
 \theta_j=\beta^{\alpha^j}=e^{\alpha^j\lambda}
 \qquad(1\le j\le d-1).                                     \tag{1.2}
\]

The desired \(RAI_2\) assertion is the algebraic independence of the
specified pair

\[
                              (\lambda,\theta_1).             \tag{1.3}
\]

Gel'fond's stronger conjecture predicts that all \(d\) numbers

\[
                    \lambda,\theta_1,\ldots,\theta_{d-1}      \tag{1.4}
\]

are algebraically independent.  This conjecture is open.  Existing
theorems about a lower bound for the transcendence degree of a whole
packet must not be confused with (1.3).

## 2. What Gel'fond's theorem actually gives

Gel'fond proved that if \(d\ge3\), at least two among

\[
                         \theta_1,\ldots,\theta_{d-1}         \tag{2.1}
\]

are algebraically independent.  In the cubic case there are only two
entries, so the conclusion is the specified and genuinely strong theorem

\[
 d=3\quad\Longrightarrow\quad
                    \theta_1,\theta_2
 \text{ are algebraically independent}.                     \tag{2.2}
\]

For example, if \(\alpha=\sqrt[3]{2}\), then

\[
              \beta^{\sqrt[3]{2}},\quad
              \beta^{\sqrt[3]{4}}                            \tag{2.3}
\]

are algebraically independent.  This is the clean degree-three positive
subcase.

Later large-transcendence-degree results improve the number of independent
coordinates in longer exponential packets (under their stated technical
hypotheses), and quantitative versions give algebraic-independence
measures.  Their conclusion is still a rank or ideal-distance statement
for the enlarged point.  It does not identify \(\lambda\) as one of the
independent coordinates.

## 3. The exact selection obstruction

Put

\[
 \Xi_d=(\lambda,\theta_1,\ldots,\theta_{d-1}).                \tag{3.1}
\]

If the bad anchor relation holds, then

\[
 \operatorname {trdeg}_{\overline{\mathbf Q}}
 \overline{\mathbf Q}(\lambda,\theta_1)\le1.                 \tag{3.2}
\]

The remaining \(d-2\) coordinates can each contribute one new
transcendence degree, so (3.2) permits

\[
 \operatorname {trdeg}_{\overline{\mathbf Q}}
 \overline{\mathbf Q}(\Xi_d)\le d-1.                         \tag{3.3}
\]

Therefore a packet theorem rules out the bad anchor relation by rank alone
only if it proves the full lower bound

\[
 \operatorname {trdeg}_{\overline{\mathbf Q}}
 \overline{\mathbf Q}(\Xi_d)\ge d.                           \tag{3.4}
\]

But (3.4) is exactly the full Gel'fond--Schneider algebraic-independence
conjecture for this packet.  Any lower bound \(r\le d-1\), regardless of
how difficult or quantitative its proof is, is logically compatible with
the bad anchor.

The cubic case makes the obstruction sharp.  Gel'fond gives

\[
 \operatorname {trdeg}\overline{\mathbf Q}(\theta_1,\theta_2)=2.
                                                               \tag{3.5}
\]

If \(\lambda\) were algebraic over \(\overline{\mathbf Q}(\theta_1)\),
then

\[
 \operatorname {trdeg}\overline{\mathbf Q}
 (\lambda,\theta_1,\theta_2)=2,                              \tag{3.6}
\]

so (3.5) would still hold with equality.  The abstract model

\[
                     (\lambda,\theta_1,\theta_2)=(t,t^2,u)   \tag{3.7}
\]

with algebraically independent \(t,u\) has exactly this rank pattern:
the anchor has rank one, the two theta-coordinates have rank two, and the
full triple has rank two.  Thus no rank-only argument can bridge (3.5) to
(1.3).

In algebraic-matroid language, known results bound the rank of the ground
set; \(RAI_2\) asks for the rank of one named two-element restriction.
Ground-set rank does not determine that restriction.

## 4. Why quantitative criteria do not repair selection automatically

Nesterenko--Philippon type criteria start from height-controlled
auxiliary polynomials or ideals taking very small values at a vector
\(\omega\), and conclude a lower bound for its transcendence degree or an
algebraic-independence measure.  The output is only as coordinate-specific
as the input auxiliary system.

For

\[
                 \omega=(\theta_1,\ldots,\theta_{d-1}),      \tag{4.1}
\]

a measure for the whole vector can be restricted to polynomials depending
only on \(\theta_1\).  This may supply a quantitative transcendence
measure

\[
 -\log|R(\theta_1)|
 \le {\cal M}_{\theta_1}(\deg R,h(R)),                        \tag{4.2}
\]

and hence can be inserted into the conditional threshold (TM) of Note
1620.  This is a legitimate possible use of the cubic Gel'fond measure.
It is not the missing number-field degree:

1. \(R(\theta_1)\) remains transcendental, so there is no field norm or
   Weil-height product formula;
2. the full multivariable estimate becomes a one-coordinate estimate when
   all other polynomial degrees are zero;
3. no lower bound for polynomials in \((\lambda,\theta_1)\) follows unless
   the auxiliary construction itself includes \(\lambda\) with the needed
   degree and height control.

Concretely, a bidegree-\((B,C)\) auxiliary space has
\((B+1)(C+1)\) monomials.  The resultant from Note 1620 is
\(R(Z_1)\), hence has bidegree \((B,0)\) after adjoining \(Z_2=\theta_2\);
its monomial count remains only \(B+1\).  The hoped-for extra factor
\(C+1\) is exactly one.  This is the missing-degree-factor obstruction in
its simplest numerical form.

Geometrically, a polynomial \(R(Z_1)\) in an \(m\)-coordinate ambient
space cuts out the cylinder

\[
                    R(Z_1)=0,\qquad\dim=m-1.                 \tag{4.3}
\]

Extra theta-coordinates do not increase its degree in the selected
direction.  A criterion proving that the point avoids low-dimensional
varieties can therefore leave this hypersurface direction at precisely
the old one-variable cost.  The missing degree factor cannot be obtained
by merely padding the vector with unused coordinates.

## 5. Powers beyond \(d-1\) do not add a free coordinate

Let the minimal polynomial of \(\alpha\) be

\[
 X^d+c_{d-1}X^{d-1}+\cdots+c_1X+c_0.                         \tag{5.1}
\]

Then

\[
 \alpha^d=-c_0-c_1\alpha-\cdots-c_{d-1}\alpha^{d-1},         \tag{5.2}
\]

and therefore, after clearing rational denominators if necessary,
\(\theta_d=\beta^{\alpha^d}\) is algebraic over the multiplicative field
generated by \(\theta_1,\ldots,\theta_{d-1}\).  For integral coefficients
the identity is explicit:

\[
 \theta_d=\beta^{-c_0}
           \theta_1^{-c_1}\cdots\theta_{d-1}^{-c_{d-1}}.     \tag{5.3}
\]

Thus adjoining further powers does not create indefinitely many
independent slots with which to overwhelm the anchor defect.

## 6. Conjugate powers have the same selection problem

Let \(\alpha_1,\ldots,\alpha_d\) be the conjugates of \(\alpha\), and put

\[
                         \zeta_i=\beta^{\alpha_i}.            \tag{6.1}
\]

Their product is already algebraic:

\[
 \prod_{i=1}^d\zeta_i
 =\beta^{\operatorname {Tr}(\alpha)}
 \in\overline{\mathbf Q}^{\times}.                           \tag{6.2}
\]

Hence the conjugate packet has rank at most \(d-1\).  Even an optimal
rank-\(d-1\) theorem for it would be compatible with one prescribed
dependent pair.  Moreover, an automorphism sending
\(\alpha\) to a conjugate does not act on the chosen complex logarithm and
exponential values in a way that sends \(\theta_1\) to \(\zeta_i\).
Algebraic conjugation therefore cannot transport independence back to the
specified anchor.

For \(d=3\), (6.2) says

\[
                         \zeta_1\zeta_2\zeta_3
 \in\overline{\mathbf Q}^{\times}.                           \tag{6.3}
\]

This provides a useful two-dimensional packet, but no theorem selecting
\((\lambda,\zeta_1)\).

## 7. Exact outcome

The audit separates three statements:

| statement | status | relevance to the anchor |
|---|---|---|
| \(\theta_1\) is transcendental | Gel'fond--Schneider, proved | rank one only |
| cubic \(\theta_1,\theta_2\) are algebraically independent | Gel'fond, proved | useful quantitative two-theta subcase, but compatible with anchor dependence |
| \(\lambda,\theta_1,\ldots,\theta_{d-1}\) are all independent | Gel'fond--Schneider conjecture | would solve the anchor problem, but open |

Thus degree three gives a real positive theorem, not a solution of
\(RAI_2\).  Its best possible use in the present route is quantitative:
extract an explicit one-coordinate measure from the
\((\theta_1,\theta_2)\) measure and test it against (TM) of Note 1620.
The selection obstruction remains until an auxiliary system contains
\(\lambda\) and proves full rank in the named anchor direction.

The checker tools/check-gelfond-anchor-selection-obstruction.py verifies
the rank ledger, the cubic model, minimal-polynomial redundancy, conjugate
trace relation, and the cylinder-dimension obstruction.

## 8. Sources

- M. Waldschmidt, [*Gel'fond's Method and Its Developments*](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/PerspectiveMath1984), in *Perspectives in Mathematics* (1984), pp. 551--573.
- M. Waldschmidt, [lecture notes stating the full Gel'fond--Schneider algebraic-independence conjecture](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/AWSLecture5.pdf), Conjecture 5.15.
- G. Diaz, [*Grands degrés de transcendance pour la fonction exponentielle*](https://www.numdam.org/item/AFST_1996_6_5_1_57_0.pdf), Annales de la Faculté des sciences de Toulouse 5 (1996), 57--71.

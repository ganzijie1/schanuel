# Note 1805. One exponential value and one algebraic logarithm remain open

## 1. Verdict as of 2026-12-05

Let

\[
 \alpha,\beta\in\overline{\mathbf Q},\qquad
 \alpha\ne0,\qquad \beta\ne0,1,
\]

and fix any branch value (L=\Log\beta), so (e^L=\beta).  No
unconditional theorem located in the primary literature proves, in this
generality, that

\[
                         e^\alpha\quad\hbox{and}\quad L              \tag{1.1}
\]

are algebraically independent.  This includes the concrete pair
(e^2,\log2), equivalently (e,\log2), from Note 1804.

What is unconditional is only the separate transcendence of both entries.
Lindemann--Weierstrass gives the transcendence of (e^\alpha).  It also
shows that (L) is transcendental: if the nonzero (L) were algebraic,
then (e^L=\beta) would be transcendental.  Separate transcendence does
not exclude a polynomial relation between the two numbers.

Changing the branch replaces (L) by (L+2\pi i k).  The verdict and the
Schanuel implication below hold for every branch, but algebraic
independence for one branch should not silently be identified with that
for every other branch.

## 2. Exact Schanuel consequence

The numbers (\alpha,L) are linearly independent over (\mathbf Q): a
nontrivial rational relation would make (L) algebraic.  Schanuel's
conjecture applied to this pair says

\[
 \operatorname {trdeg}_{\mathbf Q}
 \mathbf Q(\alpha,L,e^\alpha,e^L)\ge2.
\]

Since (\alpha) and (e^L=\beta) are algebraic, this is exactly

\[
 \operatorname {trdeg}_{\mathbf Q}\mathbf Q(L,e^\alpha)=2.          \tag{2.1}
\]

Thus (1.1) is a direct two-variable special case of Schanuel, rather than
a presently known preliminary theorem.  Taking (\beta=-1) gives
(L=(2k+1)i\pi); the assertion would then include the algebraic
independence of (\pi) and (e^\alpha) for every nonzero algebraic
(\alpha).

## 3. Why Siegel--Shidlovsky does not join the two entries

The refined Siegel--Shidlovsky theorem controls algebraic relations among
values at a nonzero algebraic point of E-functions satisfying a common
linear differential system.  Beukers' lifting theorem says, at a regular
algebraic point, that polynomial relations among the values lift from
functional relations.  Here (e^\alpha) is the value of the E-function
(e^z) at the algebraic point (\alpha).

The standard function producing the other entry is instead

\[
                 -\log(1-z)=\sum_{n\ge1}{z^n\over n},                \tag{3.1}
\]

a G-function, evaluated (with analytic continuation and a path/branch)
at the algebraic point (1-\beta).  The E-function lifting theorem is not
a mixed E/G theorem.  In particular, the known E-representation of the
first number and G-representation of the second do not place the pair in
one Siegel--Shidlovsky system.  Adamczewski--Faverjon's 2026 revisit proves
the E-function results, including algebraic-independence measures for
E-values already known to be independent; it does not state a mixed
E/G special-value theorem that yields (1.1).

The available general G-function results are also of a different shape.
Fischler--Rivoal prove representation and linear-independence results for
G-values and for constructed families of values.  They do not provide a
G-analogue of the E-function lifting theorem that makes an arbitrary
G-value algebraically independent from an unrelated E-value.  Therefore
calling (L) a G-value is a classification, not a proof of (1.1).

This distinction has three levels which must not be merged:

1. algebraic independence of functions over a rational-function field;
2. specialization theorems for complex E-values at algebraic points;
3. p-adic E/G-function or p-adic logarithm statements in a chosen
   non-Archimedean completion.

A theorem at level 1 needs a valid specialization theorem to reach level
2.  A p-adic value theorem concerns a different absolute value and does
not transfer a complex polynomial relation without an additional global
argument.  None of the cited E/G results supplies that missing mixed,
Archimedean specialization step for (1.1).

## 4. Baker, six exponentials, and Nesterenko

Baker's theorem detects nonzero linear forms in logarithms of algebraic
numbers.  It proves powerful linear independence statements for such
logarithms, but a hypothetical relation
(P(e^\alpha,L)=0) has polynomial powers of both entries and is not a
linear form in algebraic logarithms.

The six-exponentials theorem gives transcendence of at least one member
of a sufficiently large exponential grid.  The four-exponentials version
for a (2\times2) grid remains a conjecture.  Even the proved six-number
statement is existential; a grid containing the already transcendental
(e^\alpha) does not isolate a polynomial relation between (e^\alpha)
and (L).  Hence neither statement proves (1.1).

Nesterenko's modular-function theorem proves, in particular, that
(\pi) and (e^\pi) are algebraically independent.  Its modular
differential structure ties the same modular parameter to the
exponential.  It does not replace (e^\pi) by (e^\alpha) for arbitrary
algebraic (\alpha), and therefore does not settle even the
(\beta=-1) subfamily above.

## 5. A genuinely close conditional theorem

The closest directly matching primary statement found is Corollary 5.5
of Waldschmidt's 1970--71 Bordeaux seminar article.  In current notation
it states that, for algebraic (\alpha\ne0) and algebraic
(\beta\ne0,1),

\[
 \exp\!\left({(\Log\beta)^2\over\alpha}\right)
 \in\overline{\mathbf Q}
 \quad\Longrightarrow\quad
 e^\alpha\ \hbox{and}\ \Log\beta
 \text{ are algebraically independent}.                            \tag{5.1}
\]

This is close but conditional in precisely the difficult direction: the
extra exponential in (5.1) is not known to be algebraic in general.  The
same article records as open Schanuel consequences neighboring examples
including (\pi) and (e).  Thus (5.1) must not be quoted as an
unconditional solution of Note 1804.

## 6. Status ledger

| input or method | unconditional output | does it prove (1.1)? |
|---|---|---|
| Lindemann--Weierstrass | each entry separately transcendental | no |
| Baker logarithms | linear forms in logarithms | no |
| E-function Siegel--Shidlovsky/Beukers | relations among E-values in one differential system | no mixed E/G input |
| G-function value theory | representation and selected linear-independence results | no general mixed algebraic independence |
| p-adic E/G or logarithm results | statements in a non-Archimedean completion | no complex specialization transfer |
| six exponentials | one transcendental in a larger grid | no |
| four exponentials | conjectural (2\times2) strengthening | not an available theorem |
| Nesterenko modular method | e.g. (\pi,e^\pi) algebraically independent | no arbitrary algebraic exponent |
| Waldschmidt Cor. 5.5 | (1.1), assuming the extra number in (5.1) is algebraic | conditional only |
| Schanuel | (1.1) for every allowed (\alpha,\beta,L) | yes, conjecturally |

Accordingly, the triangular IPS instance of Note 1804 is not discharged
by existing E-functions, G-functions, logarithmic-form, exponential-grid,
or modular-value theorems.  It reaches a genuine open arithmetic boundary.

## 7. Primary sources

* F. Beukers, [*A refined version of the Siegel--Shidlovskii theorem*](https://arxiv.org/abs/math/0405549), 2004.
* B. Adamczewski and C. Faverjon, [*The Siegel--Shidlovskii Method Revisited*](https://arxiv.org/abs/2611.02907), 2026.
* S. Fischler and T. Rivoal, [*On the values of G-functions*](https://arxiv.org/abs/1103.6022), and [*Linear independence of values of G-functions*](https://arxiv.org/abs/1701.09051), with [Part II](https://arxiv.org/abs/1811.08758).
* A. Baker, [*Linear forms in the logarithms of algebraic numbers*](https://doi.org/10.1112/S0025579300003971), *Mathematika* **13** (1966), 204--216.
* Yu. V. Nesterenko, [*Modular functions and transcendence questions*](https://doi.org/10.1070/SM1996v187n09ABEH000158), *Sb. Math.* **187** (1996), 1319--1348.
* M. Waldschmidt, [*Indépendance algébrique d'exponentielles*](https://www.numdam.org/item/STNB_1970-1971____A2_0/), Séminaire de théorie des nombres de Bordeaux (1970--71), exposé 2, especially Corollary 5.5.
* For a modern primary proof and statement of Lindemann--Weierstrass, [arXiv:2306.14352](https://arxiv.org/abs/2306.14352).


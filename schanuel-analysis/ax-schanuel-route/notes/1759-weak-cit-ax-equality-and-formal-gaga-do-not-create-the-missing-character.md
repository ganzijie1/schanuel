# Note 1759. Weak CIT, Ax equality, and formal GAGA do not create the missing character

## 1. Audit verdict

This note re-audits the two pre-Hermite gaps in Note 1724:

* `G3`: a fixed controlled `Qbar`-envelope for accumulating rational
  scalar multiples of a minimal counterexample;
* `G6`: existence of a nonzero integral character whose exponential value
  is algebraic.

The verdict is negative for the proposed off-the-shelf mechanisms.

1. Weak CIT and weak Zilber--Pink control subgroup directions of
   **already existing positive-dimensional atypical components**.  They do
   not turn the isolated exponential point of Note 1579 into such a
   component, and they do not make a translating coset algebraic over
   `Qbar`.
2. Differential or analytic Ax--Schanuel applies to a nonconstant
   differential/analytic germ.  At a static complex point the constant
   field is all of `C`, so its constant-character conclusion has no
   arithmetic content.  On the radial germ its equality case is the full
   torus cylinder calculated in Note 1604, not a toric character.
3. Formal GAGA does not algebraize an arbitrary formal exponential graph.
   The properness, effectivity, descent, and closure-dimension hypotheses
   needed by algebraization theorems are precisely the missing parts of
   `G3`.
4. Exponential algebraic closure puts an essential counterexample in a
   countable exponential-algebraic closure, but exponential-polynomial
   isolation does not binomialize its toric locus.

No known theorem among these sources proves `G3` or `G6`.  In particular,
there is no honest deduction of the ACE assertion of Note 1727.

There is, however, a genuinely weaker replacement for `G3` which is
sufficient for the main contradiction: a fixed envelope may have
dimension `n+1`, provided it retains one genuine toric cut and is not the
full torus cylinder.  Section 5 states the exact theorem.  This route
bypasses `G6`; it does not manufacture a character.

## 2. What the cited theorems actually say

### 2.1 Ax--Schanuel

For a differential field with constant field `C`, the exponential
Ax--Schanuel theorem says, in one standard form, that an exponential point
lying on a `C`-variety of dimension at most `n` lies in a `C`-coset of the
tangent bundle of a proper algebraic subgroup.  See Ax's theorem as stated
in [Aslanyan, Theorems 2.1--2.2](https://arxiv.org/abs/1603.04712), and the
analytic semiabelian version in
[Noguchi](https://arxiv.org/abs/2203.00470).

There are two reasons this does not prove `G6`.

First, putting a static tuple `(alpha lambda,b)` in the constant
differential field makes every coordinate a constant.  A conclusion
`b^m in C^*` is then automatic for every `m` and says nothing about
`b^m in Qbar^*`.

Second, the natural nonconstant lift is the radial germ

\[
 t\longmapsto(t\alpha_1\lambda,\ldots,t\alpha_n\lambda,
 e^{t\alpha_1\lambda},\ldots,e^{t\alpha_n\lambda}).    \tag{2.1}
\]

When the `alpha_i` are rationally independent, its toric coordinate
functions have no nonzero integral character which is constant.  Its
`Qbar`-Zariski closure has dimension `n+1+rho`, where `rho` is the
transcendence degree of the projective direction; at equality `rho=0` the
closure is exactly

\[
 L_\alpha\times G_m^n.                                  \tag{2.2}
\]

Thus equality supplies the algebraic additive line (`G4`) and no toric
equation.  This is an explicit equality classification, not merely a lack
of a sufficiently strong general theorem.

### 2.2 Weak CIT and weak Zilber--Pink

The semiabelian weak Zilber--Pink theorem gives, for a constructible
family, a finite list of proper subgroup directions containing every
positive-dimensional atypical component.  A convenient precise statement
is [Bays--Kirby, Fact 11.3 and Theorem 11.4](https://arxiv.org/abs/1512.04262).
See also [Aslanyan, Theorem 1.3](https://arxiv.org/abs/1905.00827) for the
standard semiabelian formulation.

The hypotheses already contain an atypical component `X`.  For the
minimal counterexample the intersection with the exponential graph is an
isolated point.  Applying the theorem to a zero-dimensional component
does not create a positive-dimensional `X`.  Moreover the weak theorem
places `X` in a coset translated by its point; it controls the subgroup
direction, not the arithmetic field of the translate.  A containment

\[
 b\in bH                                                   \tag{2.3}
\]

does not imply that `bH` is defined over `Qbar`, and hence does not imply
`b^m in Qbar^*`.

Full Zilber--Pink would not repair this logical mismatch by itself.  It is
a finiteness/structure statement for special or weakly special
intersections.  The radial one-parameter set in algebraic irrational
direction is not an algebraic one-parameter subtorus, and the isolated
generic point in Note 1727 is not promoted to a special component by the
conjecture's statement.

### 2.3 Exponential algebraic closure

[Kirby, Theorem 1.2 and Proposition 7.2](https://arxiv.org/abs/0810.4285)
prove that exponential algebraic closure is a pregeometry and that an
essential counterexample lies in `ecl(emptyset)`; in the classical complex
field there are consequently only countably many essential
counterexamples.  Exponential algebraicity means isolation by a square
system of exponential-polynomial equations with nonsingular Jacobian.
Those equations need not be binomials.  The partial-exponential models of
Note 1727 satisfy the same formal distinction: isolated exponential
algebraicity and a defect ledger do not imply an algebraic character.

Thus `ecl` is a useful countability reduction, not `G6`.

## 3. Why exceptional-intersection geometry stops at the translate

Let

\[
 B=\operatorname {Zcl}_{\overline{\mathbf Q}}(b)
 \subseteq G_m^n.                                       \tag{3.1}
\]

An algebraic character is equivalent to containment

\[
 B\subseteq\{Y:Y^m=c\},
 \qquad 0\ne m\in\mathbf Z^n,\quad c\in\overline{\mathbf Q}^*. \tag{3.2}
\]

Weak CIT can provide candidate subgroup directions only after an atypical
component has been supplied.  Even if it produced a codimension-one
subgroup `H=ker(Y^m)`, containment in the point-translated coset `bH`
would read

\[
 Y^m=b^m.                                                \tag{3.3}
\]

The desired conclusion is exactly the additional descent
`b^m in Qbar^*`.  No dimension calculation or stabilizer statement turns
the right side of (3.3) into an algebraic number.  Calling (3.3) a special
coset before proving that descent is circular.

This identifies the irreducible arithmetic core of `G6`: not merely a
subgroup direction, but `Qbar`-descent of the translating constant.

## 4. Formal GAGA does not supply G3

Grothendieck existence/formal GAGA algebraizes coherent data in a proper
algebraic setting under specified adic completeness and effectivity
hypotheses.  It is not a theorem that every finitely generated ideal in a
formal power-series ring is the completion of a polynomial ideal.

The example

\[
 (Y-e^X)\subset\mathbf Q[[X,Y]],
 \qquad (Y-e^X)\cap\mathbf Q[X,Y]=0                    \tag{4.1}
\]

already separates formal finite generation from algebraization.  The
formal graph is smooth and convergent, but its algebraic closure has the
larger dimension.  Algebraization criteria for formal subschemes explicitly
include control of that closure; see Bost's Appendix A, especially the
closure-dimension criterion in
[Bost, Appendix A.1](https://arxiv.org/abs/1404.7838).

For the packet route, formal GAGA would become applicable only after one
has proved all of the following:

1. one compatible formal ideal in a fixed completion;
2. `Qbar`-descent rather than coefficients in `Qbar(P)`;
3. effectivity/algebraizability of that ideal;
4. preservation of height at least `n-1` (or the toric cut of Section 5);
5. control of the relevant global component.

These are the C1--C6 conditions of Note 1730.  Invoking formal GAGA after
assuming them is valid, but conditions 2--5 already contain the missing
compression theorem.  Invoking it before them is circular.

## 5. A genuinely weaker sufficient replacement for G3

The following statement is strictly weaker than the dimension-`n`
envelope demanded in Note 1603.

> **One-toric-cut radial compression (OTCRC).**  For the selected
> minimal counterexample `P=(a,e^a)`, there are a rational scalar set
> `S` with a nonzero accumulation point and a fixed `Qbar`-subvariety
> `W` containing `[q]P` for every `q in S`, such that the irreducible
> component `W^circ` containing the radial analytic germ has
> `dim W^circ<=n+1`, and `W^circ` is not the full cylinder
> `L_a times G_m^n` when `L_a` is a `Qbar`-line.

Equivalently, in the equality case it is enough that one nonzero Laurent
equation survives on the generic toric fibre over `L_a`.

### Proposition 5.1

OTCRC excludes a minimal counterexample.

### Proof

The identity theorem puts the complete radial germ in `W^circ`.  Its
`Qbar`-Zariski closure has dimension `n+1+rho` by Note 1604.  If `rho>0`,
this contradicts `dim W^circ<=n+1`.  If `rho=0`, the closure is the
irreducible cylinder `L_a times G_m^n` of dimension `n+1`.  Equal
dimensions force `W^circ` to be that cylinder, contrary to the final
OTCRC clause.  \(\square\)

OTCRC is genuinely weaker than `G3`: it permits dimension `n+1` rather
than `n`.  It is also weaker than the fixed-support compression theorem
of Note 1730, which asked that the common zero locus have dimension at
most `n`.  OTCRC does not imply an algebraic character and does not need
one; it bypasses `G4--G6` by contradicting the radial closure directly.

This is the cleanest noncircular geometric target found by the audit.

## 6. What fixed-support Hermite compression would have to prove

A finite-dimensional unanchored version of the packet construction would
prove OTCRC if it supplied one fixed `Qbar`-space `E` of ambient
polynomials, stabilized exact kernels on one accumulating scalar sequence,
and the two geometric facts

\[
 \dim Z(L_*)\le n+1,\qquad
 Z(L_*)^\circ\ne L_a\times G_m^n.                       \tag{6.1}
\]

The second condition is weaker than gaining a whole extra codimension: it
asks only that the stabilized equations retain one toric cut after
restriction to the additive line.

The existing Hermite packets do not prove (6.1).  They are constructed
after choosing an algebraic exponential anchor and a real algebraic
direction.  Using them to derive the existence of that anchor is therefore
circular.  Their supports also grow with packet order, and their small
residuals are not exact equations on an unanchored scalar orbit.

There is a useful exact warning.  Let `U subset Z^n` have size `s`, and
suppose one fixed nonzero Laurent polynomial

\[
 F(Y)=\sum_{u\in U}c_uY^u,\qquad c_u\in\overline{\mathbf Q}, \tag{6.2}
\]

vanishes at `b^k` for `k=0,...,s-1`.  Then the coefficient vector lies in
the kernel of the Vandermonde matrix

\[
 ((b^u)^k)_{0\le k<s,\,u\in U}.                        \tag{6.3}
\]

Its determinant is

\[
 \prod_{u<v}(b^v-b^u),                                 \tag{6.4}
\]

so some `b^(v-u)=1`; this is an algebraic character.  Thus a toric-only
fixed-support packet with `s` exact consecutive scalar zeros would prove
a cyclotomic form of `G6` immediately.

But (6.2)--(6.3) is not a weaker hidden consequence of the present
packets.  It is already a character-detection theorem in Vandermonde
form, stronger than the conclusion needed from ACE.  Approximate zeros,
changing supports, or a different kernel vector at each order do not give
(6.3).  This prevents fixed-support terminology from concealing ACE.

## 7. Recent-source check

The recent literature located in this audit does not change the verdict.

* [Bays, *SEAC from EAC modulo Schanuel: reduction to algebraic
  exponentials*](https://arxiv.org/abs/2610.27963) assumes Schanuel's
  conjecture and studies a reduction for strong exponential-algebraic
  closedness.  Its reduction to algebraic exponentials cannot be used to
  prove Schanuel or ACE without reversing an assumption.
* [D'Aquino--Eterovic, *Revisiting the conjectures of Shapiro and
  Schanuel*](https://arxiv.org/abs/2611.11404) derives an exponential-
  polynomial common-zero result from Schanuel's conjecture; it likewise
  does not provide the missing implication toward Schanuel.
* The analytic Ax--Schanuel theorem for semiabelian varieties
  [Noguchi](https://arxiv.org/abs/2203.00470) proves the expected functional
  lower bound for nondegenerate entire curves.  The radial curve already
  realizes that bound sharply, as in (2.2).

These are primary arXiv sources checked through 5 December 2026.  None
states that an isolated classical exponential point of defect one lies in
a `Qbar`-torus coset.

## 8. Dependency conclusion

The corrected main-chain ledger is:

\[
\begin{array}{c}
\text{minimal counterexample}\\
\Downarrow\quad\text{proved: isolated defect-one point}\\
\text{either OTCRC}\\
\dashrightarrow\quad\text{open unanchored exact compression}\\
\text{direct contradiction, bypassing G4 and G6},
\end{array}                                             \tag{8.1}
\]

or

\[
\begin{array}{c}
\text{minimal counterexample}\\
\dashrightarrow\ G3\ \dashrightarrow\ G4\\
\dashrightarrow\ \text{ACE/G6}\\
\dashrightarrow\ \text{anchored Hermite route}.
\end{array}                                             \tag{8.2}
\]

Weak CIT, Ax equality, exponential algebraic closure, and formal GAGA do
not fill either dashed arrow in (8.2).  OTCRC is the strictly weaker and
honest geometric target.  Producing an algebraic character remains a
separate arithmetic theorem; no relabelling as an atypical component,
formal ideal, or fixed-support packet removes that requirement.

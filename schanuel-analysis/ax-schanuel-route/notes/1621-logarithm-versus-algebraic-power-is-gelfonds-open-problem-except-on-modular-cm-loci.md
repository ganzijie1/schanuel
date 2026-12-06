# Note 1621. A logarithm versus an algebraic power is Gel'fond's open problem, except on modular CM loci

## 1. The exact question

Let

\[
 \beta\in\overline{\mathbf Q}^{\times},\qquad
 \beta\ne1,qquad
 x=\log\beta\ne0,qquad
 \alpha\in\overline{\mathbf Q}\setminus\mathbf Q,       \tag{1.1}
\]

where a branch of the logarithm is fixed, and put

\[
 y=\beta^\alpha:=e^{\alpha x}.                           \tag{1.2}
\]

The target

\[
 \boxed{\operatorname {trdeg}_{\mathbf Q}\mathbf Q(x,y)=2} \tag{1.3}
\]

is not a known general refinement of the Gel'fond--Schneider theorem.  It is
precisely **Gel'fond's algebraic-independence conjecture**.  Waldschmidt's
paper on open Diophantine problems states it in the notation
`log(base), base^(irrational algebraic exponent)` as Conjecture 3.8, and
states the still stronger Gel'fond--Schneider family conjecture as
Conjecture 3.10.

The unconditional status is:

1. $x$ is transcendental, since $e^x=\beta$ is nonzero algebraic;
2. $y$ is transcendental by Gel'fond--Schneider;
3. the algebraic independence of the pair $(x,y)$ is open in general;
4. special CM modular choices, including $(i\pi,e^{\pi\sqrt D})$, are known.

Thus separate transcendence does not prove (1.3): two transcendental numbers
may generate a field of transcendence degree one.

Primary/status sources:

- M. Waldschmidt, [Open Diophantine Problems](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/ODP-MoscowMathJ.pdf), Conjectures 3.8--3.10 and the discussion immediately following them.
- Yu. V. Nesterenko, [Modular functions and transcendence questions](https://www.mathnet.ru/links/14cb2e3131de83d7fbb9a1cd521d43f3/sm158_eng.pdf), Theorem 1 and Corollaries 4--6.

## 2. Exact relation with Schanuel

The two numbers $x$ and $\alpha x$ are linearly independent over
$\mathbf Q$: a relation $r x+s\alpha x=0$, with $r,s\in\mathbf Q$, would
give $r+s\alpha=0$.  Schanuel applied to this pair gives

\[
 \operatorname {trdeg}_{\mathbf Q}
 \mathbf Q(x,\alpha x,e^x,e^{\alpha x})\ge2.             \tag{2.1}
\]

But $\alpha$ and $e^x=\beta$ are algebraic, and $\alpha x$ is algebraic
over $\mathbf Q(x)$.  Therefore (2.1) is exactly

\[
 \operatorname {trdeg}_{\mathbf Q}\mathbf Q(x,y)=2.     \tag{2.2}
\]

So the target is a clean arity-two consequence of Schanuel.  Conversely,
it proves only this special algebraic-direction family, not full arity-two
Schanuel.

The irrationality of $\alpha$ is essential.  If $\alpha\in\mathbf Q$, then
$\beta^\alpha$ is algebraic and

\[
 \operatorname {trdeg}_{\mathbf Q}\mathbf Q(x,\beta^\alpha)=1. \tag{2.3}
\]

The formulation is also branch-sensitive: replacing $x$ by
$x+2\pi i k$ replaces $y$ by $y e^{2\pi i k\alpha}$.  Gel'fond's conjecture
is stated for a chosen nonzero logarithm, exactly as in (1.1).

## 3. What Gel'fond--Schneider and its array refinements prove

Gel'fond--Schneider proves

\[
                         e^{\alpha x}\notin\overline{\mathbf Q}. \tag{3.1}
\]

It can equivalently be viewed as the fact that two logarithms of algebraic
numbers which are linearly independent over $\mathbf Q$ remain linearly
independent over $\overline{\mathbf Q}$.  This is a linear statement about
logarithms; it does not exclude a nonlinear polynomial relation
$F(x,e^{\alpha x})=0$.

Gel'fond and Schneider also asked for algebraic independence among

\[
 \beta^\alpha,\ \beta^{\alpha^2},\ldots,
 \beta^{\alpha^{d-1}},qquad d=[\mathbf Q(\alpha):\mathbf Q]. \tag{3.2}
\]

Nesterenko proved a substantial but differently anchored partial result:
among the $d-1$ numbers in (3.2), at least

\[
                         \lfloor\log _2(d+1)\rfloor       \tag{3.3}
\]

are algebraically independent.  See Yu. V. Nesterenko,
[On algebraic independence of algebraic powers of algebraic
numbers](https://www.mathnet.ru/links/274a1dac4ce99a6670c53375485f815c/sm2030_eng.pdf),
Math. USSR-Sb. 51 (1985), 429--454.  In degree two this lower bound is
one, so it gives no more than transcendence for the sole listed power.  In
degree three it is two, and therefore proves that
$\beta^\alpha$ and $\beta^{\alpha^2}$ are algebraically independent.

This theorem is highly relevant evidence that enlarging the orbit can
produce genuine algebraic-independence rank.  But its entire list consists
of powers: it contains no chosen logarithm $x=\log\beta$.  Consequently it
does not imply the distinguished two-number statement
$\operatorname {trdeg}_{\mathbf Q}\mathbf Q(x,\beta^\alpha)=2$, even when
$d\ge3$.

The six-exponentials theorem and its higher-transcendence-degree variants
give partial results for sufficiently large rectangular arrays
$e^{x_i y_j}$.  They do not settle the two-number boundary (1.3).  In
particular, enlarging the packet supplies conclusions such as “at least two
members of a sufficiently large array are algebraically independent”; it
does not identify the required pair $(x,e^{\alpha x})$.

This is the same selection problem encountered in the rational-isogeny
packets: a large-rank conclusion does not preserve the distinguished anchor.

## 4. The genuine Nesterenko CM family

Nesterenko's 1996 theorem says that at least three of

\[
 q, P(q), Q(q), R(q)                                 \tag{4.1}
\]

are algebraically independent, where $P,Q,R$ are Ramanujan's functions.
At imaginary-quadratic modular parameters, CM identities and the Legendre
relation convert this into algebraic independence involving $\pi$ and $q$.
His Corollary 4 gives, for an imaginary quadratic field $k$ and
$\tau\in k$ with $\operatorname {Im}\tau\ne0$,

\[
                         \pi,\ e^{2\pi i\tau}           \tag{4.2}
\]

algebraically independent.  Corollary 6 specializes this to

\[
                         \pi,\ e^{\pi\sqrt D}           \tag{4.3}
\]

for every positive integer $D$.

This is an exact subfamily of (1.3).  Choose

\[
 \beta=-1,\qquad x=\log(-1)=i\pi,qquad
 \alpha=-i\sqrt D.                                    \tag{4.4}
\]

Then

\[
 \beta^\alpha=e^{\alpha x}=e^{\pi\sqrt D},             \tag{4.5}
\]

and multiplication of $\pi$ by the nonzero algebraic number $i$ does not
change transcendence degree.  Hence Nesterenko proves

\[
 \operatorname {trdeg}_{\mathbf Q}
 \mathbf Q\bigl(\log(-1),(-1)^{-i\sqrt D}\bigr)=2.      \tag{4.6}
\]

More generally, taking $\alpha=2\tau$ in (4.4) realizes the CM values
$e^{2\pi i\tau}$.

The mechanism is not a uniform theorem about algebraic powers.  It uses
extra modular functions whose values at CM points satisfy algebraic period
relations.  A general logarithm $\log\beta$ is not known to be such a CM
period parameter, so no specialization or rational isogeny transports
(4.6) to arbitrary $\beta$.

## 5. Nesterenko and Philippon criteria are interfaces, not missing theorems

Nesterenko's general criterion starts from a sequence of integer
polynomials with controlled degree and height and **two-sided** estimates for
their nonzero values at the target point.  Its conclusion is a lower bound
for transcendence degree.  The original paper's abstract explicitly makes
this input conditional:

- Yu. V. Nesterenko, [A sufficient condition for algebraic independence of numbers](https://www.mathnet.ru/eng/vmumm3515), Vestnik Moskov. Univ. 1983.

Philippon's criteria replace a single sequence by ideals/cycles and
quantitative distance or small-value conditions, together with degree,
height, and multiplicity control:

- P. Philippon, [Critères pour l'indépendance algébrique](https://www.numdam.org/articles/10.1007/BF02699191/), Publ. Math. IHES 64 (1986), 5--52.

Neither criterion constructs the required auxiliary polynomials for
$(x,e^{\alpha x})$.  To use either one here, one still has to prove estimates
of the schematic form

\[
 0<|P_L(x,e^{\alpha x})|\le e^{-A_L},qquad
 \deg P_L\le D_L,qquad h(P_L)\le H_L,                  \tag{5.1}
\]

with $A_L$ large enough relative to $D_L,H_L$, plus the necessary
multiplicity/avoidance conditions.  Gel'fond--Schneider supplies only the
nonvanishing of particular linear-form constructions; it does not supply
the two-variable asymptotic surplus required for transcendence degree two.

For our Ax--Schanuel route, the exact failure is already familiar.  The
confluent rational-grid determinant is nonzero, but its inverse factors

\[
 e^{(m'-m)x/Q}-1                                       \tag{5.2}
\]

live over the transcendental anchor and have no number-field Weil height.
Invoking an algebraic-independence criterion merely renames the need for a
height-controlled anchored determinant.

## 6. Why E-functions do not reach the generic pair

The refined Siegel--Shidlovskii theorem characterizes algebraic relations
among values of E-functions at **nonzero algebraic arguments**:

- F. Beukers, [A refined version of the Siegel--Shidlovskii theorem](https://annals.math.princeton.edu/2006/163-1/p08), Annals of Mathematics 163 (2006), 369--379.

Although $e^z$ is an E-function, the argument in (1.2) is

\[
                            z=\alpha\log\beta,           \tag{6.1}
\]

which is transcendental.  Thus the specialization theorem does not apply.
Trying instead to regard

\[
                         e^{\alpha x t}                 \tag{6.2}
\]

as an E-function of $t$ fails at the definition: its Taylor coefficients
$(\alpha x)^k$ are not algebraic.  Likewise $\log\beta$ is a logarithmic
period/G-function value, not an E-function value at an algebraic point in a
common algebraic-coefficient differential system with $e^{\alpha x}$.

Therefore the E-function lifting theorem neither proves the general target
nor supplies the missing anchored auxiliary polynomials.  The Nesterenko CM
examples come from quasi-modular differential equations, a different and
more rigid structure.

## 7. Consequence for the research route

The pair (1.3) is a legitimate smaller target than full Schanuel, but it is
not presently an easier theorem available from standard transcendence
machinery.  The sharp division is:

- **proved generally:** each of $\log\beta$ and $\beta^\alpha$ is
  transcendental;
- **proved on special CM loci:** selected pairs such as
  $\log(-1),(-1)^{-i\sqrt D}$ are algebraically independent;
- **open generally:** their joint transcendence degree is two;
- **usable criteria:** Nesterenko/Philippon, only after constructing a new
  two-sided, height-controlled anchored auxiliary sequence;
- **not applicable generically:** E-function specialization, because the
  exponential argument and/or Taylor coefficients are transcendental.

Accordingly, the most promising transferable lesson from Nesterenko is not
the CM conclusion itself but its proof architecture: an algebraically
independent differential-function system, a sharp zero estimate, and
arithmetic auxiliary polynomials whose values have both upper and lower
bounds.  In the current project the absent analogue remains the third item
at the selected transcendental exponential anchor.

The checker `tools/check-log-algebraic-power-boundary.py` verifies the field
ledger, the Schanuel reduction, the CM substitutions, branch dependence,
and the exact domain mismatch for E-functions.

# Note 1646. The E/G-function repackaging breaks at an irrational local exponent or a transcendental argument

## 1. Question and verdict

Let

\[
 b\in \overline{\mathbf Q}^{\times}\setminus\{1\},\qquad
 \lambda=\log b\ne0,\qquad
 \alpha\in\overline{\mathbf Q}\setminus\mathbf Q,
 \qquad \theta=b^\alpha=e^{\alpha\lambda},
\]

with compatible branches.  Two natural repackagings are

\[
 L(x)=\log(1+x),\quad F_\alpha(x)=(1+x)^\alpha,
 \quad x=b-1,
\]

and

\[
 E_\alpha(z)=e^{\alpha z},\quad z=\lambda.
\]

The audit gives a sharp negative answer for the general pair, but also one
important special positive family.

* `L` is a G-function.
* `F_alpha` is **not** a G-function when `alpha` is algebraic irrational.
  This is not merely a missing denominator estimate: its minimal differential
  operator has irrational local exponent `alpha`, whereas a G-operator has
  rational local exponents.
* `E_alpha` is an E-function, but its argument `lambda=log b` is transcendental.
  Siegel--Shidlovsky and Beukers specialize at nonzero **algebraic** arguments,
  so their lifting theorem does not apply.
* Nesterenko's modular theorem nevertheless proves the target for the CM
  subfamily `b=-1`, `lambda=i*pi`, `alpha=-i*sqrt(D)`: then
  `theta=e^(pi*sqrt(D))`, and `lambda,theta` are algebraically independent.

Thus E/G-function language identifies the exact missing bridge; it does not
currently provide that bridge for a general algebraic base.

## 2. The logarithm side really is a G-function

At the origin,

\[
 L(x)=\sum_{n\ge1}\frac{(-1)^{n+1}}n x^n,
 \qquad (1+x)L'(x)=1.
\]

The coefficient heights are `O(log n)`, the common denominator through degree
`n` divides `lcm(1,...,n)=exp(O(n))`, and `L` satisfies a homogeneous linear
differential equation, for example

\[
 (1+x)L''+L'=0.
\]

Hence `L` is a G-function germ.  Since `b != 0`, the point `x=b-1` is not its
singularity `x=-1`; analytic continuation along a chosen path gives the chosen
branch `log b`.

This observation alone has little lifting power.  General G-function values at
algebraic points include periods, and no analogue of the full
Siegel--Shidlovsky value theorem is known that would turn functional algebraic
independence into algebraic independence of arbitrary G-values.  Such a claim
would contain major period conjectures.

## 3. The power function fails the G-function test exactly

The binomial germ

\[
 F_\alpha(x)=\sum_{n\ge0}{\alpha\choose n}x^n
\]

satisfies the first-order equation

\[
 ((1+x)\partial_x-\alpha)F_\alpha=0.                 \tag{3.1}
\]

This is its minimal nonzero differential operator.  At `x=-1`, writing
`t=1+x`, equation (3.1) is `t y'-alpha y=0`, so its local exponent is `alpha`.

The André--Chudnovsky--Katz structure theorem says that the minimal operator
annihilating a G-function is a G-operator, and G-operators are Fuchsian with
rational local exponents.  Therefore

\[
 \alpha\notin\mathbf Q\quad\Longrightarrow\quad
 (1+x)^\alpha\text{ is not a G-function}.            \tag{3.2}
\]

This is the decisive obstruction to treating the two coordinates as values of
one G-function system.  The fact that (3.1) has algebraic coefficients and is
D-finite is insufficient: global arithmetic nilpotence is what fails.

For precise provenance, Chudnovsky's theorem supplies the Galochkin condition
for the minimal operator of a G-function, André--Bombieri identifies the needed
global condition, and Katz's nilpotence theorem yields regular singularities
and rational exponents.  A modern proof map is Gabriel Lepetit,
[*Le théorème d'André--Chudnovsky--Katz*](https://arxiv.org/abs/2109.10239),
especially its statement of the chain.  Katz's original source is
[*Nilpotent connections and the monodromy theorem*](https://web.math.princeton.edu/~nmk/old/nilpconn.pdf),
Theorem 13.0.1.

## 4. The E-function rewrite moves the defect into the argument

The exponential

\[
 E_\alpha(z)=e^{\alpha z}
 =\sum_{n\ge0}\alpha^n\frac{z^n}{n!}
\]

is an E-function: its normalized coefficients `alpha^n` have logarithmic
height `O(n)`, and it satisfies `E_alpha'=alpha E_alpha`.  But

\[
 e^\lambda=b\in\overline{\mathbf Q},\quad b\ne1
 \quad\Longrightarrow\quad \lambda\notin\overline{\mathbf Q}
\]

by Hermite--Lindemann.  Therefore `theta=E_alpha(lambda)` is an E-function
value at a transcendental argument.

Beukers' refined Siegel--Shidlovsky theorem is exact about this quantifier.  For
E-functions solving `Y'=A(z)Y`, it lifts algebraic relations among their values
at `xi` only when

\[
 \xi\in\overline{\mathbf Q},\qquad \xi T(\xi)\ne0,
\]

where `T` clears the denominators of `A`.  See F. Beukers,
[*A refined version of the Siegel--Shidlovskii theorem*](https://arxiv.org/abs/math/0405549),
Theorems 1.1 and 1.3.  Our `xi=lambda` violates the first hypothesis.

The failure is structural, not cosmetic.  As functions, `e^z` and
`e^(alpha z)` are algebraically independent when `alpha` is irrational: their
monomials have distinct exponents `m+n alpha`.  Yet at `z=lambda`, the first
value is the algebraic number `b`.  Thus a theorem preserving the whole
functional transcendence degree at this transcendental point would already be
false.  If one instead uses the function pair `z,e^(alpha z)`, then a putative
relation `P(lambda,theta)=0` is exactly a non-lifted exceptional specialization
of the nonzero function `P(z,e^(alpha z))`; existing E-function theorems say
nothing at this `lambda`.

Equivalently, the desired new theorem would have to control an E-function at a
nonzero logarithm of an algebraic number.  In this rank-one case that proposed
extension is already the target relative algebraic-independence problem, so it
cannot be imported as a standard lifting lemma.

## 5. Functional independence does not repair specialization

The two functions `L(x)` and `F_alpha(x)` are functionally algebraically
independent over `Qbar(x)`.  One can see this from monodromy around `x=-1`:

\[
 L\longmapsto L+2\pi i,qquad
 F_\alpha\longmapsto e^{2\pi i\alpha}F_\alpha.
\]

Since algebraic irrational `alpha` is real or nonreal but never rational,
`e^(2*pi*i*alpha)` is not a root of unity (otherwise `alpha` would be rational,
using the kernel of the exponential).  Repeated monodromy gives infinitely many
distinct multiplicative eigenvalues, incompatible with a polynomial relation.

That functional fact is useful bookkeeping, but it does not specialize at
`x=b-1`: one member is not a G-function, and even a pair of G-functions would
not enjoy a general value-lifting theorem.  There are therefore **two** broken
bridges, not one.

## 6. A genuine special positive family from modular forms

Nesterenko proves that for every natural number `D`,

\[
 \pi\quad\text{and}\quad e^{\pi\sqrt D}
\]

are algebraically independent.  This is Corollary 6 of Yu. V. Nesterenko,
[*Modular functions and transcendence questions*](https://www.mathnet.ru/links/14cb2e3131de83d7fbb9a1cd521d43f3/sm158_eng.pdf),
Sbornik: Mathematics 187 (1996), 1319--1348.

It embeds exactly into our family.  Set

\[
 b=-1,\qquad \lambda=i\pi,\qquad
 \alpha=-i\sqrt D.
\]

Then `alpha` is algebraic irrational and

\[
 e^\lambda=-1=b,qquad
 b^\alpha=e^{\alpha\lambda}=e^{\pi\sqrt D}.
\]

Since multiplication by the nonzero algebraic number `i` preserves algebraic
independence, Nesterenko gives

\[
 \operatorname{trdeg}_{\overline{\mathbf Q}}
 \overline{\mathbf Q}(\lambda,b^\alpha)=2.           \tag{6.1}
\]

More generally, for any root of unity and any nonzero logarithm branch
`lambda=i*pi*q` with `q in Q^*`, choosing
`alpha=-i*sqrt(D)/q` reduces to the same theorem.

This exception is not produced by E/G lifting.  Nesterenko adds the modular
functions `P,Q,R`, uses Ramanujan's differential system, and proves the
multiplicity estimate

\[
 \operatorname{ord}_0 A(q,P(q),Q(q),R(q))
 \le 2\cdot10^{45}L_0L^3.
\]

Complex multiplication then supplies the algebraic specialization that
connects the modular values to `pi` and the nome.  For a general algebraic
`b`, no corresponding CM modular packet is available.

## 7. Consequence for the current frontier

The E/G route does not improve the critical Roy--Waldschmidt approximation
scale for a general `(log b,b^alpha)`.  Its exact ledger is

\[
\begin{array}{c|c|c}
\text{representation}&\text{valid arithmetic class}&\text{failed interface}\\ \hline
\log(1+x)&G&\text{no general G-value lifting}\\
(1+x)^\alpha&\text{D-finite, not G}&\text{irrational local exponent}\\
e^{\alpha z}&E&z=\log b\text{ is transcendental}\\
\text{CM modular packet}&\text{works for matched root-of-unity cases}&
\text{no general algebraic-base parametrization}
\end{array}
\]

So the actionable output is narrow but rigorous: retain Nesterenko's CM family
as a proved boundary case and as evidence for modular multiplicity methods, but
do not invoke E/G lifting in the general contradiction.  A genuinely new bridge
would have to be a controlled specialization theorem for E-functions at
algebraic logarithms, or a modular/automorphic parametrization attaching the
given general `b` and `alpha` to an arithmetic differential system.

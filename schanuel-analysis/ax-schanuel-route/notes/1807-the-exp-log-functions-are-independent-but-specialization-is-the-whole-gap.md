# Note 1807. The exp--log functions are independent, but specialization is the whole gap

## 1. Setup and verdict

Let

\[
 \alpha,\beta\in\overline{\mathbf Q},
 \qquad \alpha\ne0,
 \qquad \beta\ne0,1,                                  \tag{1.1}
\]

and put \(b=\beta-1\). On the germ at \(z=0\), define

\[
 E(z)=e^{\alpha z},
 \qquad
 G(z)=\Log(1+bz),                                     \tag{1.2}
\]

with \(G(0)=0\). Then

\[
 \boxed{E(z),G(z)\text{ are algebraically independent over }\mathbf C(z).}
                                                                  \tag{1.3}
\]

At the ordinary algebraic point \(z=1\), analytic continuation along a
path avoiding the logarithmic singularity gives

\[
                         E(1)=e^\alpha,qquad G(1)=\Log\beta.       \tag{1.4}
\]

Thus algebraic independence of the two special values is exactly the
triangular IPS target of Note 1804. Statement (1.3) does **not** prove that
target. The missing step is a specialization theorem carrying functional
independence of this mixed E/G pair to its selected complex value.

The exclusions in (1.1) are necessary for (1.3): if \(\alpha=0\), then
\(E=1\); if \(\beta=1\), then \(G=0\). The condition \(\beta\ne0\) keeps
\(z=1\) away from the logarithmic zero and matches Note 1804's torus
specialization.

## 2. Infinite logarithmic monodromy removes every power of \(G\)

The only finite singularity of the chosen logarithmic germ is

\[
                         z_0=-{1\over b}.              \tag{2.1}
\]

Positive analytic continuation once around \(z_0\) sends

\[
                         G\longmapsto G+2\pi i,        \tag{2.2}
\]

while \(z\), every rational function of \(z\), and the entire function
\(E\) return to their original values.

Suppose, toward a contradiction, that

\[
 P(z,E,G)=0,
 \qquad
 P\in\mathbf C(z)[U,V]\setminus\{0\}.                \tag{2.3}
\]

Write

\[
                         P(z,U,V)=\sum_{j=0}^d Q_j(z,U)V^j,          \tag{2.4}
\]

with \(Q_d\ne0\). Continuing (2.3) around the loop \(k\) times gives

\[
                         P(z,E,G+2\pi i k)=0
                         \qquad(k\in\mathbf Z).        \tag{2.5}
\]

Fix a regular point in a small open set reached by these continuations.
For that point, the left side of (2.5) is a polynomial of degree at most
\(d\) in the scalar variable \(2\pi i k\), and it vanishes for every
integer \(k\). Hence all its coefficients vanish. Equivalently, repeated
finite differences in the monodromy direction show successively that

\[
                         Q_d(z,E)=Q_{d-1}(z,E)=\cdots=Q_0(z,E)=0.   \tag{2.6}
\]

These are analytic identities, not merely pointwise equalities, because
the argument applies on an open set. It remains only to rule out a
nonzero polynomial relation between \(E\) and \(z\).

## 3. The exponential is transcendental over \(\mathbf C(z)\)

Suppose

\[
                         \sum_{j=0}^r R_j(z)E(z)^j=0,               \tag{3.1}
\]

where \(R_j\in\mathbf C(z)\), and choose \(r\) maximal with
\(R_r\ne0\). Clearing denominators gives polynomials
\(A_j\in\mathbf C[z]\) with \(A_r\ne0\) and

\[
                         \sum_{j=0}^r A_j(z)e^{j\alpha z}=0.       \tag{3.2}
\]

Take

\[
                         z=t{\overline\alpha\over|\alpha|},
                         \qquad t\longrightarrow+\infty.           \tag{3.3}
\]

Then \(\alpha z=|\alpha|t\) is positive real. Divide (3.2) by
\(e^{r\alpha z}\):

\[
 A_r(z)=-\sum_{j<r}A_j(z)e^{-(r-j)|\alpha|t}.          \tag{3.4}
\]

The right side tends to zero exponentially after multiplication by any
fixed power of \(t\), whereas a nonzero polynomial \(A_r\) restricted to
the ray (3.3) has magnitude asymptotic to a positive constant times a
power of \(t\). This is impossible. Therefore \(E\) is transcendental over
\(\mathbf C(z)\).

Applying this conclusion to each identity in (2.6) forces every
\(Q_j=0\), contradicting (2.3). This proves (1.3).

## 4. Why specialization at \(z=1\) is not formal

Evaluation can lower transcendence degree drastically. For example,
\(z\) and \(e^z\) are algebraically independent as functions, but at
\(z=0\) their values are \(0\) and \(1\). More generally, functional
monodromy supplies infinitely many analytic branches near \(z_0\); after
selecting one path and evaluating at \(z=1\), only the single number
\(\Log\beta\) remains. The translated branches
\(\Log\beta+2\pi i k\) are not Galois conjugates over a number field and
cannot simply be multiplied in a product formula.

Consequently (1.3) and (1.4) leave exactly the implication

\[
 \operatorname{trdeg}_{\mathbf C(z)}\mathbf C(z)(E,G)=2
 \quad\dashrightarrow\quad
 \operatorname{trdeg}_{\overline{\mathbf Q}}
 \overline{\mathbf Q}(E(1),G(1))=2.                  \tag{4.1}
\]

The dashed implication is the full open arithmetic content of this test
case. Calling it “specialization” does not prove it.

## 5. Why pure E-function Siegel--Shidlovsky does not apply

The exponential \(E(z)=e^{\alpha z}\) is an E-function and satisfies

\[
                         E'=\alpha E.                 \tag{5.1}
\]

Pure E-function Siegel--Shidlovsky theory controls values of a vector of
E-functions satisfying an E-system at suitable algebraic points. It
recovers the transcendence of \(e^\alpha\), but the logarithm in (1.2) is
not an E-function. Its Taylor series is

\[
 G(z)=\sum_{n\ge1}{(-1)^{n+1}b^n\over n}z^n.          \tag{5.2}
\]

In E-function normalization \(G=\sum a_nz^n/n!\), one has

\[
                         a_n=(-1)^{n+1}(n-1)!b^n,      \tag{5.3}
\]

whose conjugate sizes have factorial rather than exponential growth. Thus
\(G\) lies outside the E-function hypotheses. It is instead a G-function,
satisfying the inhomogeneous Fuchsian equation

\[
                         (1+bz)G'=b.                  \tag{5.4}
\]

Adjoining the constant function makes (5.4) a first-order triangular
G-system, but it does not convert the E-function into a G-function vector
to which a pure theorem automatically applies. The mixed pair is exactly
the issue.

## 6. Why function-level p-adic E/G information does not select the complex value

At a finite place \(v\), the local logarithm at \(z=1\) is represented by
the series (5.2) only when \(|\beta-1|_v<1\). The local exponential is
represented by its p-adic series only when \(|\alpha|_v\) lies inside the
p-adic exponential radius. These conditions need not hold simultaneously,
and they occur only at a restricted set of places for fixed nonzero
algebraic \(\alpha\) and \(\beta-1\).

Even where both series converge, their p-adic values are local analytic
values. They are not Galois conjugates of the selected complex numbers
\(e^\alpha\) and \(\Log\beta\). An embedding of algebraic coefficients
does not transport a transcendental complex exponential or a chosen
complex logarithm branch to the corresponding p-adic analytic value.

Therefore a p-adic functional independence theorem, or local p-adic
independence of the two analytic functions, still proves a statement in a
function or local analytic field. To deduce (4.1), one additionally needs
an arithmetic comparison or product-formula construction whose entries are
algebraic and whose archimedean component is the selected complex branch.
No such comparison is supplied merely by the differential equations
(5.1), (5.4), or by the monodromy proof above.

## 7. The minimal mixed Hermite--Pade specialization bridge

A mixed Hermite--Pade construction can exploit (5.1), (5.4) to build
algebraic-coefficient auxiliary forms

\[
 R_N(z)=\sum_{(i,j)\in S_N}A_{ij,N}(z)E(z)^iG(z)^j   \tag{7.1}
\]

with high-order vanishing at an algebraic center and controlled degree and
height. Functional algebraic independence helps prove that a suitable
form, determinant, or derivative is not identically zero. These are
function-level facts only.

The minimal qualitative bridge would be a mixed E/G specialization
theorem:

> **MEGS.** At an algebraic ordinary point \(\xi\), every algebraic
> relation over \(\overline{\mathbf Q}\) among the selected complex values
> of an E/G solution vector is the specialization of a functional
> algebraic relation over \(\overline{\mathbf Q}(z)\).

For the pair (1.2) at \(\xi=1\), MEGS and (1.3) would immediately prove
the Note 1804 target. MEGS is not a theorem established here; in this
generality it is precisely the missing specialization assertion.

An effective Hermite--Pade proof needs the following quantitative form of
the same bridge.

1. **Nonvanishing at the selected point.** A zero estimate must select an
   auxiliary determinant or derivative that is nonzero after evaluation at
   \(z=1\), not merely nonzero as a function.
2. **Arithmetic descent under a hypothetical value relation.** Assuming
   an irreducible relation
   \(H(E(1),G(1))=0\), the selected auxiliary packet must yield a nonzero
   algebraic resultant or norm in a number field of controlled degree and
   height. Remaining dependence on one transcendental coordinate is not a
   product-formula input.
3. **Strict adelic surplus.** The archimedean smallness must exceed the
   coefficient-height, denominator, finite-place, and interpolation costs
   of that algebraic resultant.

Items 1 and 3 are the familiar zero-estimate and slope obligations. Item 2
is the actual specialization bridge. Function independence, monodromy, and
local p-adic convergence do not provide it. Conversely, postulating Item 2
without constructing the algebraic resultant merely restates the unknown
special-value problem.

## 8. Consequences for the concrete tests

For \(\alpha=2,\beta=2\),

\[
                         E(1)=e^2,qquad G(1)=\log2.    \tag{8.1}
\]

The functions are unconditionally independent by (1.3), while independence
of these values is exactly Note 1804's smallest positive-real IPS target.
For \(\alpha=1,\beta=-1\), continuation to the branch
\(G(1)=i\pi\) gives the \((e,\pi)\) target. In both cases the functional
theorem is complete and the value theorem remains open.

## 9. Reproducibility

Run

    python tools/check-exp-log-functional-independence.py

The checker verifies the differential equations, Taylor coefficients,
specialization identities, monodromy finite-difference leading term, and
the exponential-polynomial Wronskian ledger. The analytic monodromy
argument and the specialization gap are mathematical proofs and logical
audits, not claims that symbolic computation proves an unknown value
theorem.

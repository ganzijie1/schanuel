# Note 1866. A global Hermite--Chow packet would close the height gate

## 1. Verdict

Write \(B_r=[r]B\), \(d_r=\deg B_r\), \(t=\dim B\), and
\(c=n-t\).  Note 1864 shows that the remaining height target is

\[
                         h(B_r)=o(r d_r).                         \tag{1.1}
\]

There is a precise sufficient packet for (1.1).  It has two independent
parts:

1. a **global exactification frame**, which converts standard-exponential
   estimates into exact membership in \(I(B_r)\); and
2. an **efficient intersection packet**, whose total intersection degree is
   only \(O(d_r)\).

The first part is the arithmetic gap.  The second part prevents a collection
of exact but very high-degree equations from losing the desired height scale.
Interpolation determinants address linear independence inside an auxiliary
function space, but do not currently provide either part.

## 2. The efficient-intersection theorem

Fix a number field containing the coefficients of \(B_r\).  Suppose that for
an unbounded set of \(r\) there are homogeneous equations

\[
 F_{r,1},\ldots,F_{r,c},\qquad
 \delta_{r,j}=\deg F_{r,j},\qquad H_{r,j}=h(F_{r,j}),              \tag{2.1}
\]

such that:

\[
 F_{r,j}\in I(B_r),                                               \tag{2.2}
\]

\(B_r\) is an isolated component of their proper intersection, and

\[
 \Delta_r:=\prod_{j=1}^{c}\delta_{r,j}=O(d_r).                    \tag{2.3}
\]

Arithmetic Bezout, followed by the standard height bound for a factor of a
Chow form, gives (with a constant depending only on the ambient dimension)

\[
 \frac{h(B_r)}{d_r}
 \le {\Delta_r\over d_r}
 \left\{
   \sum_{j=1}^{c}{H_{r,j}\over\delta_{r,j}}
   +O_n\!\left(1+\sum_j\log(\delta_{r,j}+1)\right)
 \right\}.                                                       \tag{2.4}
\]

Consequently the conditions

\[
 {\Delta_r\over d_r}=O(1),\qquad
 \sum_j{H_{r,j}\over\delta_{r,j}}=o(r),\qquad
 \sum_j\log(\delta_{r,j}+1)=o(r)                                \tag{2.5}
\]

imply (1.1), hence ACE by Note 1864.  Multiplicities may be included in the
intersection cycle; they only improve the coefficient of \([B_r]\).  Formula
(2.4) also explains why exact ideal membership alone is insufficient.

We call (2.1)--(2.5) an **efficient Chow packet**.

## 3. A minimal global exactification frame

Let \(V_{r,D}\) be the vector space of degree-at-most-\(D\) Laurent
polynomials in a fixed exponent box and put

\[
 Q_{r,D}=V_{r,D}/(I(B_r)\cap V_{r,D}),\qquad M_{r,D}=\dim Q_{r,D}. \tag{3.1}
\]

Choose algebraic linear functionals

\[
 \ell_1,\ldots,\ell_M:Q_{r,D}\longrightarrow L                \tag{3.2}
\]

over a number field \(L\), with joint map injective.  Equivalently, their
matrix in any algebraic basis has nonzero determinant.  For a proposed
equation \(F\in V_{r,D}\), set

\[
                              \eta_i=\ell_i(\overline F)\in L.    \tag{3.3}
\]

For a selected embedding \(v_0:L\hookrightarrow\mathbf C\), define the full
product-formula loss

\[
 A_i=
 \sum_{v\mid\infty,\ v\ne v_0}n_v\log^+|\eta_i|_v
 +\sum_{v\nmid\infty}n_v\log^+|\eta_i|_v.                       \tag{3.4}
\]

(Thus the finite sum is exactly the denominator loss under the standard
normalization of nonarchimedean absolute values.)

With the usual local-degree normalization, a nonzero \(\eta_i\) satisfies

\[
                         -n_{v_0}\log|\eta_i|_{v_0}\le A_i.     \tag{3.5}
\]

Thus the strict inequalities

\[
                         -n_{v_0}\log|\eta_i|_{v_0}>A_i
                         \quad(1\le i\le M)                     \tag{3.6}
\]

force every \(\eta_i=0\), and injectivity forces

\[
                              F\in I(B_r).                        \tag{3.7}
\]

This is the exact all-conjugate Hermite packet needed before (2.4) can be
used.  It is minimal in the linear-algebraic sense: fewer than \(M\) scalar
functionals cannot be injective on an \(M\)-dimensional quotient.  Bounds for
all archimedean conjugates and all finite denominators are part of the
theorem, not optional error terms.

Combining Sections 2 and 3 gives a positive closure lemma:

> **Global Hermite--Chow criterion.**  If, for each equation in an efficient
> Chow packet, an algebraic dual frame satisfying (3.2)--(3.6) is produced,
> then \(h(B_r)=o(r d_r)\), so \(B\) is a torsion coset and ACE holds.

This formulation separates coefficient exactification from component
isolation, and makes every required asymptotic visible.

## 4. Why the present interpolation determinants do not instantiate it

The Padé/Ferrers determinants prove that jets at an endpoint are independent
as functionals on the chosen auxiliary functions.  Their quotient is the
auxiliary coefficient space, not \(Q_{r,D}\).  No current map identifies
their primitive kernel with equations of \(B_r\), much less with a proper
intersection cutting out \(B_r\).

If the centre is moved to the selected point, the matrix entries contain
\(b^u\) and its values are in \(\overline{\mathbf Q}(\lambda,b)\), not a
number field.  The determinant can be nonzero, but (3.4) is then unavailable.
Using the centres

\[
                (q\lambda,b^q),\qquad q=1,\ldots,N,               \tag{4.1}
\]

only supplies more embeddings into the same transcendental function field.
They are not places or Galois conjugates of one algebraic number.  Therefore
the product formula cannot add their analytic smallness exponents.

There is one algebraic point on the radial standard-exponential curve:
\((0,1)\).  Indeed, if \(x\ne0\) is algebraic then Lindemann--Weierstrass
makes \(e^x\) transcendental.  Origin jets do form algebraic Vandermonde
frames: for distinct algebraic weights \(\mu_u\),

\[
 \det(\mu_u^k)_{0\le k<M,\,u}=\prod_{u<v}(\mu_v-\mu_u)\ne0.       \tag{4.2}
\]

But the defect-one relation is known at \(t=\lambda\), not to high order at
\(t=0\).  If an algebraic Laurent polynomial vanished to the full
Vandermonde order at the origin along \(e^{t\alpha}\), (4.2) would make that
polynomial identically zero in the relevant finite support.  Hence the only
available algebraic exp-compatible centre is a useful independence test, not
a source of nontrivial equations for \(B_r\).

## 5. Resultants, norms, and all conjugates

Eliminating \(\lambda\) from a Hermite residual and the defect relation
produces a resultant in a field such as
\(\overline{\mathbf Q}(b)\), or a rational function on the relation variety.
Taking the field norm removes an algebraic branch, but normally leaves that
same positive-transcendence-degree base.  Its product formula is a divisor
identity: a small value at the selected complex generic point is not a zero
or pole order of the rational function.  Thus it does not imply (3.6).

The exact positive exception is now sharp.  If the norm/resultant is proved
to be a constant algebraic number, or if every coefficient of its remainder
in an algebraic base is separately placed in a number field, then (3.5) can
be applied.  Notes 1620, 1623, 1624, and 1862 show that constant norms are
unit/monomial conditions and that conjugate analytic exponentials do not
follow algebraic conjugation in general.  A list of formal algebraic
conjugates is therefore not the all-conjugate packet (3.4).

Cross-ratios have the same boundary.  They descend branch dependence only
when the corresponding \(M_{0,4}\)-map is constant.  Otherwise they remain
functions on a transcendental base and supply no number-field product
formula.

## 6. The next positive lemma to target

The preceding audit leaves one concrete construction problem, stronger than
local smallness but weaker than directly writing the Chow form:

\[
 \boxed{
 \begin{minipage}{0.83\linewidth}
 For each of \(c\) near-optimal-degree candidate equations, construct an
 algebraic dual frame of the truncated quotient \(Q_{r,D}\).  Express every
 frame coordinate of the remainder as a constant algebraic norm of a
 standard-exponential Hermite residual, with the selected-place gain larger
 than all other conjugate and denominator losses.
 \end{minipage}}                                                 \tag{6.1}
\]

If (6.1) is achieved with (2.3) and (2.5), Sections 2--3 prove ACE without a
further geometric conjecture.  Conversely, a construction that yields only
one scalar norm, only a function-field norm, or only evaluations at the
centres (4.1) has not yet entered the criterion.

This is a genuine narrowing of the gate.  The required number of independent
arithmetic scalar identities is not the number of Hermite rows; it is the
dimension of the truncated coordinate-ring quotient for each candidate
degree.  The interpolation determinant is useful only after an explicit
comparison map to that quotient has been supplied.

## 7. Status

Proved here:

1. the quantitative efficient-Chow-packet implication (2.4)--(2.5);
2. the coefficientwise product-formula exactification theorem
   (3.2)--(3.7);
3. the rank lower bound of \(M_{r,D}\) scalar coordinates;
4. the precise failure of multiple dilation centres to act as algebraic
   conjugates;
5. the algebraic-centre boundary and origin-Vandermonde obstruction.

Not proved here:

1. existence of the constant algebraic norms in (6.1);
2. an efficient complete intersection for \(B_r\) obtained from Hermite
   residuals;
3. Target B, ACE, or Schanuel's conjecture.

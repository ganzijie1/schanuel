# Note 1634. The current architecture has an exact one-degree-exponent deficit

## 1. The surviving arithmetic problem

After the geometric reductions, the first unresolved specialization already
contains the pair

\[
 \lambda=\log\beta,\qquad \theta=\beta^\alpha ,
\]

where \(\beta\neq0,1\) and the irrational \(\alpha\) are algebraic.  A
hypothetical counterexample supplies an irreducible relation

\[
 P(\lambda,\theta)=0.
\]

Notes 1620--1626 reduce the desired contradiction to constructing a nonzero
polynomial \(R\) at \(\theta\), of degree \(D\), logarithmic height \(H\),
and smallness

\[
 S=-\log|R(\theta)|,
\]

which beats a transcendence measure for the algebraic power \(\theta\).

## 2. The two competing exponents

The best presently verified general measure has the scale

\[
 {\cal M}_\theta(D,H)
 \ll
 D^3(H+\log D)
 \frac{\log(H+e)+\log D}{(1+\log D)^2}.               \tag{2.1}
\]

In the ordinary range this is essentially \(D^3H/\log D\).  By contrast, a
bivariate auxiliary space with final elimination degree \(D\) has at most
\(O(D^2)\) independent coefficients.  Even granting the most favorable
height-normalized interpolation estimate gives only

\[
 S_{\rm current}=O(D^2H).                             \tag{2.2}
\]

Thus the exact asymptotic deficit is

\[
 \frac{{\cal M}_\theta(D,H)}{S_{\rm current}}
 \asymp \frac{D}{\log D}.                             \tag{2.3}
\]

This is the present bottleneck.  It is not a proof of Schanuel's conjecture
and not a universal impossibility theorem; it is a no-go theorem for the
priced architecture audited below.

## 3. Why the tested upgrades do not change (2.3)

1. **Taylor collision.**  Pairwise collision can create a raw quadratic
   determinant saving, but the determinant height grows linearly with its
   row count.  After normalization the bound is again \(O(D^2H)\)
   (Note 1628).

2. **Kummer multicentres.**  A degree-\(m\) Kummer lift multiplies algebraic
   tangencies by \(m\), but also multiplies Laurent width and norm degree by
   \(m\) (Note 1630).  The exact rational-orbit norm is worse: it enlarges
   the measure deficit by roughly \(Q'^4\) (Note 1627).

3. **Tangency and singularity theory.**  For a curve of bidegree \((a,b)\),
   the zero divisor of \(d\log y-\alpha dx\), the Bézout intersection
   \(P={\cal D}P=0\), and the tangent resultant all share the budget
   \(2ab\).  Local multiplicities are already included; singularities lower
   the normalization budget by \(2\delta\) (Note 1631).

4. **Computational algebra.**  If
   \(\deg_X(P,A)=(d,a)\) and \(\deg_Y(P,A)=(e,b)\), then

   \[
   \deg_Y\operatorname{Sres}_k(P,A)
   \le (a-k)e+(d-k)b.
   \]

   In the coprime case the first scalar eliminant is \(k=0\), the ordinary
   resultant, with generic exact degree \(ae+db\).  Bezoutians and zeroth
   Fitting ideals produce the same norm.  Sparse reductions are precisely
   mixed-volume reductions and pay with a smaller interpolation support
   (Note 1632).

5. **More algebraic powers.**  Gel'fond's rank theorem can force
   independence among later powers, but it does not select the specified
   anchor pair \((\log\beta,\beta^\alpha)\) (Note 1629).

6. **A better known measure.**  The literature audit in Note 1633 finds no
   verified uniform \(O(D^2H)\) measure for a general algebraic power.
   Quadratic-degree estimates for special values such as \(e^\pi\) use
   torsion/CM structure and do not extend to general \(\beta^\alpha\).

## 4. Exact escape conditions

A successful continuation must establish at least one genuinely new input:

\[
\begin{array}{ll}
\text{(A)}&
 {\cal M}_\theta(D,H)=O(D^{2+o(1)}H)
 \quad\text{for general }\theta=\beta^\alpha;\\[2mm]
\text{(B)}&
 S\gg D^2H\cdot D/\log D
 \quad\text{without the same factor entering degree or height;}\\[2mm]
\text{(C)}&
 \text{a structural elimination collapse by }D/\log D
 \text{ while retaining }O(D^2)\text{ independent conditions;}\\[2mm]
\text{(D)}&
 \text{new arithmetic symmetry reducing the general pair to a modular/CM locus.}
\end{array}
\]

Ordinary multicentre interpolation, repeated exact contact, tangent
discriminants, subresultants, Bezoutians, and unselected power packets do
not satisfy any of (A)--(D).

## 5. Research consequence

The next useful calculation should therefore be rejected at the outset
unless it changes one of the two exponents in (2.1)--(2.2).  Merely adding
centres, derivatives, tangencies, auxiliary variables, or alternative
determinant presentations is not progress if its degree and height cost
grows by the same factor.

The most concrete remaining targets are:

1. a special transcendence measure for \(\beta^\alpha\) conditional on the
   existence of the relation \(P(\log\beta,\beta^\alpha)=0\);
2. an arithmetic symmetry forced by that relation, stronger than its
   geometric tangencies;
3. a genuinely sparse auxiliary family whose condition count remains
   quadratic while its eliminated degree is sublinear relative to the
   ordinary Newton width.


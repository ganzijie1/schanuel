# Note 1643. A fixed relation curve alone cannot beat the critical approximation scale

## 1. The question left by Note 1640

Let (C/overline{\mathbf Q}) be the irreducible curve

\[
                         P(X,Y)=0
\]

and let (p=(\lambda,\theta)\in C(\mathbf C)) be a transcendental
point.  In the quadratic-slope application,

\[
 \lambda=\log b,\qquad \theta=b^\alpha,
\]

and Roy--Waldschmidt's lower measure has critical size (D^2h), up to
the explicit logarithmic factor recorded in Note 1640.  Could the mere
identity (P(\lambda,\theta)=0) force an approximation measure
(o(D^2h))?

As a statement about algebraic curves, the answer is **no**.  Noether
normalization reduces algebraic points near a smooth point of (C) to
algebraic approximants of one local parameter.  Degree and logarithmic
height change only by fixed constants.  The familiar bounded-degree
algebraic-approximation scale for that parameter then becomes exactly
(D^2h).  Thus the relation cuts the number of local error directions
from two to one, but does not itself give an unbounded saving in the
degree-height exponent.

This does not prove that the particular number (\log b) has a
critical sequence with every desired pair ((D,h)).  That stronger
uniform statement has a genuine quantifier obstruction, isolated in
Section 6 below.

## 2. Local lifting to the curve

A transcendental point of an algebraic plane curve is nonsingular:
the singular locus of a reduced irreducible plane curve in
characteristic zero is a finite algebraic set.  After interchanging
coordinates if necessary, assume

\[
                         P_Y(\lambda,\theta)\ne0.             \tag{2.1}
\]

The implicit-function theorem gives a disc (U) about (\lambda) and
an analytic algebraic branch (f) such that

\[
                 f(\lambda)=\theta,\qquad P(x,f(x))=0.       \tag{2.2}
\]

For every algebraic (\xi\in U), choose (\eta=f(\xi)) on this branch.
Then (\eta) is algebraic and

\[
 \max\{|\lambda-\xi|,|\theta-\eta|\}
       \leq A_P|\lambda-\xi|.                               \tag{2.3}
\]

Let (K) contain the coefficients of (P), put
(k=\deg_Y P), (a=\deg_XP), and (\kappa=[K:\mathbf Q]).
Since (\eta) is a root of (P(\xi,Y)),

\[
 [\mathbf Q(\xi,\eta):\mathbf Q]
       \leq \kappa k[\mathbf Q(\xi):\mathbf Q].             \tag{2.4}
\]

Standard height estimates for a root of a polynomial after
specialization give

\[
 h(\eta)\leq A'_P h(\xi)+B_P.                               \tag{2.5}
\]

Conversely the pair height is at least (h(\xi)).  Consequently, if
(d=[\mathbf Q(\xi):\mathbf Q]) and
(H_C=\max\{1,h(\xi),h(\eta)\}), then

\[
 d\leq D_C\leq \kappa kd,qquad
 h(\xi)\leq H_C\leq A''_P(h(\xi)+1).                       \tag{2.6}
\]

All losses in passing from the parameter line to (C) are fixed
constants depending on (P), not powers or logarithms of (D).
Ramification merely replaces (x-\lambda) by a Puiseux parameter and
again changes the constants by the fixed ramification index.

## 3. Why the one-parameter scale is (d^2h)

For an algebraic number (\xi) of exact degree (d), let
(H_{\rm nv}(\xi)) denote the naive height of its primitive minimal
polynomial.  Comparison with Mahler measure gives

\[
 \log H_{\rm nv}(\xi)=d h(\xi)+O(d+\log d).                 \tag{3.1}
\]

Suppose a real transcendental parameter (t) has degree-(d)
approximants at a Wirsing-scale exponent

\[
 |t-\xi|\leq H_{\rm nv}(\xi)^{-c d+O(1)}                   \tag{3.2}
\]

for some fixed (c>0).  Combining (3.1) and (3.2) yields

\[
 -\log|t-\xi|
       \geq c d^2 h(\xi)+O(dh(\xi)+d^2).                   \tag{3.3}
\]

Lifting (\xi) by Section 2 therefore produces algebraic points
(q=(\xi,\eta)\in C(\overline{\mathbf Q})) with

\[
 -\log\|p-q\|\geq c_P D_C^2H_C+O_P(D_CH_C+D_C^2),          \tag{3.4}
\]

after changing the positive constant.  Formula (3.4) is the same
degree-height scale as Roy--Waldschmidt's theorem.  The two factors of
(d) have different origins: one is the algebraic-approximation
exponent, and the other converts naive polynomial height into absolute
logarithmic height.

For almost every real (t), the metric theory gives the still stronger
exponent (d+1-o(1)), and prescribed-degree variants prevent a degree
drop.  Thus there are abundant smooth transcendental points on every
real algebraic branch for which (3.4) holds.  This is enough to rule out
any theorem deriving an (o(D^2h)) lower measure from the equation
(P=0) and smoothness alone.

## 4. An elementary obstruction to any curve-only theorem

The line (C:Y=X) makes the logical point without any height
machinery.  Choose a Liouville number (t) and rational convergents
(r_j) satisfying

\[
                  |t-r_j|<H(r_j)^{-N_j},\qquad N_j\to\infty.
\]

Then (q_j=(r_j,r_j)\) lies exactly on (C), has joint degree one, and
approximates (p=(t,t)) more strongly than

\[
                         \exp(-D_j^2h_j)
\]

after choosing any (D_j\leq\sqrt{N_j}) and
(h_j=\log H(r_j)).  Since degree one is at most (D_j), even a fixed
rational curve can carry transcendental points with arbitrarily strong
diagonal approximation.  Therefore no lower bound better than the
critical scale can follow formally from membership in a fixed
algebraic curve.

This example is not proposed as a model for (\log b); it separates
the geometric information (P=0) from the additional arithmetic
information that a logarithm of an algebraic number possesses.

## 5. Noether normalization, Dirichlet and Wirsing do not create a gain

The three standard ways to exploit the relation all give the same
ledger.

1. **Noether normalization.**  A finite projection (C\to\mathbf A^1)
   has fixed degree.  Pulling an algebraic parameter back to (C)
   gives exactly (2.4)--(2.6).
2. **Dirichlet/geometry of numbers.**  A polynomial coefficient box of
   naive size (H_{\rm nv}) produces the usual degree-proportional
   approximation exponent.  Substitution
   (\log H_{\rm nv}\asymp d h) restores (d^2h).
3. **Wirsing-type approximation.**  Improvements in the numerical
   coefficient of (d) improve only the constant (c_P) in (3.4).
   Even the conjectural exponent (d+1) remains a constant multiple of
   (D^2h), not (o(D^2h)).

Hence a Taylor collision from (P(\xi,\eta)=0) is genuine first-order
structure, but ordinary curve approximation already saturates its
expected saving.  It cannot simply be counted as a free extra zero in
the Roy--Waldschmidt determinant.

## 6. The quantifier warning for the anchored logarithm

One must not overstate the preceding obstruction.  The classical
Wirsing theorem gives infinitely many approximants of degree **at most**
(d).  For a special transcendental number, the useful approximants
may repeatedly have much smaller degree.  Prescribed-degree and uniform
versions are subtler, and uniform approximation can fail.  In
particular, the argument above does not prove that the specific
(\lambda=\log b) admits, for every fixed large height cap (h), a
sequence with (D\to\infty) attaining (3.4).

This matters because Roy--Waldschmidt's algebraic-independence
criterion takes an iterated limit: first (D\to\infty) at fixed (h),
then (h\to\infty).  A diagonal sequence (h=h(D)\to\infty) does not
by itself negate an improvement in that exact iterated limit.

The rigorous conclusion is therefore:

* (P=0), smoothness, normalization and ordinary height theory cannot
  supply a strict asymptotic gain over (D^2h);
* there is no universal curve-theoretic (o(D^2h)) measure;
* whether the special anchored point has a stronger fixed-height
  obstruction requires arithmetic beyond the relation curve.

## 7. What special exponential structure would be sufficient

To cross the critical boundary one needs information not shared by
arbitrary points of (C).  Viable forms would include:

1. a uniform, fixed-height construction exploiting simultaneously
   (e^\lambda=b) and (e^{\alpha\lambda}=\theta), with an unbounded
   gain over ordinary one-parameter approximation;
2. a relation-sensitive subgroup theorem in which the tangent
   collision lowers the critical term (T_0T^2) by a factor tending to
   infinity;
3. many compatible translates under the exponential group law that
   remain on one controlled algebraic correspondence, rather than on
   the distinct power-image curves of Note 1635;
4. a new transcendence measure whose normalized coefficient in
   (D^2h) tends to zero in the Roy--Waldschmidt iterated limit.

Thus the fixed curve is a constraint to feed into a new exponential
determinant or subgroup estimate; it is not, by itself, the missing
estimate.

## References

- D. Roy and M. Waldschmidt, [*Simultaneous Approximation and Algebraic
  Independence*](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/xq22667638726378.pdf),
  *Ramanujan Journal* **1** (1997), 379--430.
- Y. Bugeaud, *Approximation by Algebraic Numbers*, Cambridge Tracts in
  Mathematics **160**, Cambridge University Press, 2004.
- J. Schleischitz, [*Diophantine approximation in prescribed
  degree*](https://arxiv.org/abs/1701.01129), 2017, for the distinction
  between bounded-degree, prescribed-degree and uniform exponents.
- Notes 1635, 1637 and 1640 of this project.

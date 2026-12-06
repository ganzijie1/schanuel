# Note 1659. A quantitative Schneider--Lang reconstruction exposes a selected-place Liouville gap

## 1. The economical packet

Assume

\[
b=e^\lambda\in\overline{\mathbf Q}^{\times}\setminus\{1\},\quad
\alpha\in\overline{\mathbf Q}\setminus\mathbf Q,\quad
\theta=e^{\alpha\lambda},\quad P(\lambda,\theta)=0,
\tag{1.1}
\]

and put \(K=K_0(\lambda,\theta)\), after enlarging the number field \(K_0\).
Then \({\rm trdeg}_{K_0}K=1\).  The economical Schneider--Lang packet is

\[
f=e^z,\qquad g=e^{\alpha z},\qquad
(f(n\lambda),g(n\lambda))=(b^n,\theta^n)\in K^2. \tag{1.2}
\]

Fix \(S\) consecutive points and let the requested multiplicity \(T\) tend
to infinity.  A closing estimate may have lower-order constants depending
on \(S\), but its leading \(s\log s\) constant must be independent of \(S\):
only then can one choose sufficiently many points.

## 2. Square auxiliary space and three distinct height accounts

Put

\[
r=\lceil\sqrt{2ST}\rceil,\qquad
F(z)=\sum_{0\le i,j<r}a_{ij}e^{(i+j\alpha)z}. \tag{2.1}
\]

The \(r^2\ge2ST\) columns permit the \(ST\) conditions
\(F^{(t)}(n\lambda)=0\), \(1\le n\le S,\ 0\le t<T\).  The matrix entry is

\[
(i+j\alpha)^t b^{in}\theta^{jn}. \tag{2.2}
\]

It has two different height accounts:

\[
\deg_\theta\le rS,\qquad
h_{K_0}(\hbox{number-field coefficients})\ll T\log r+rS. \tag{2.3}
\]

The first is a function-field divisor degree.  The second is an arithmetic
height, and its \(T\log r\) term comes from the high derivative
\((i+j\alpha)^t\).  Finally, the Taylor coefficient \(F^{(s)}/s!\) has a
separate factorial cost \(s\log s+O(s)\).  These three accounts cannot be
merged into the statement \({\rm trdeg}\,K=1\).

Linear algebra over \(K_0(\theta)\) gives a nonzero solution.  To give the
method every advantage, suppose an optimal polynomial Siegel lemma supplies

\[
\deg_\theta a_{ij}=O(rS),\qquad
h_{K_0}(a_{ij})=O_S(T\log r+rS). \tag{2.4}
\]

Cofactors give weaker unconditional bounds.  The standard available
estimates fail to close even under the optimistic grant (2.4).

## 3. The first nonzero derivative cannot escape

Let \(s\ge T\) be the minimum vanishing order at the \(S\) points and set

\[
V=F^{(s)}(n_0\lambda)/s!\ne0. \tag{3.1}
\]

The \(r^2\) frequencies \(i+j\alpha\) are distinct.  Their first \(r^2\)
derivatives form a Vandermonde matrix, so a nonzero \(F\) has multiplicity
at most \(r^2-1\) at any point.  Hence

\[
T\le s<r^2=O(ST). \tag{3.2}
\]

After a primitive projective normalization and denominator clearing,

\[
V=\frac{G_s(\theta)}{s!Q(\theta)},\quad
q_s:=\deg G_s=O(rS),\quad
B_s:=h(G_s)=O_S(T\log r+s\log r+rS). \tag{3.3}
\]

These are guaranteed upper bounds, not lower bounds: a specially structured
kernel could in principle cancel leading terms.  The \(s\log r\) term is
the generic eigenvalue cost at the first nonzero derivative.

## 4. Exactly where the classical proof closes

Over a number field \(L\), Siegel's lemma gives

\[
\log A\le T\log T+O_S(T), \tag{4.1}
\]

and the norm of a nonzero algebraic integer gives

\[
\log|V|\ge-[L:\mathbf Q]\log(s!)
-([L:\mathbf Q]-1)\log A-O_S(s). \tag{4.2}
\]

Zero removal with radius \(R=s^{1/2}\) gives

\[
\log|V|\le\log A-\frac S2s\log s+O_S(s). \tag{4.3}
\]

The leading constant in (4.2) depends on \(L\), not \(S\), so sufficiently
large \(S\) gives the contradiction.

For \(K/K_0\), the divisorial product formula does not control the chosen
ordinary absolute value

\[
\sigma:K\hookrightarrow\mathbf C,\qquad
\lambda\mapsto\log b,\quad\theta\mapsto b^\alpha. \tag{4.4}
\]

It therefore gives no counterpart of (4.2).  Projective normalization is
essential: multiplication of all \(a_{ij}\) by an arbitrary element of
\(K^\times\) otherwise destroys any affine lower bound.

## 5. The standard available bounds leave a \(T^{3/2}\) gap

The verified general measure has the shape

\[
-\log|G(\theta)|\ll_\theta q^3(B+\log q). \tag{5.1}
\]

For fixed \(S\), the guaranteed bounds in (3.3) are

\[
r\asymp T^{1/2},\qquad q_s=O_S(T^{1/2}),\qquad
B_s=O_S(T\log T). \tag{5.2}
\]

Substitution into (5.1) therefore yields only the general guarantee

\[
-\log|G_s(\theta)|=O_S(T^{5/2}\log T), \tag{5.3}
\]

while (4.3) gains only \(\asymp ST\log T\).  Thus these standard bounds
leave a factor \(T^{3/2}\) gap.  Equation (5.3) does **not** assert that
every auxiliary value actually pays this full amount: a new structured
kernel cancellation could reduce \(q_s\) or \(B_s\).  What it proves is
that the presently available uniform estimates do not close the argument.

This corrects Note 1658's cubic-equals-cubic heuristic.  With three
functions and total degree \(D\), one has \(T\asymp D^3/S\).  Even if the
relation-field degree is only \(O(DS)\), the derivative matrix has the
available arithmetic-height bound \(T\log D\asymp D^3\log D\).  Direct use
of a cubic-degree measure then allows a cost

\[
(DS)^3(T\log D)\asymp D^6S^2\log D \tag{5.4}
\]

for fixed \(S\), against an analytic gain of order \(D^3\log D\).  The old
ledger omitted the arithmetic height created by the high derivatives.

## 6. Anisotropic auxiliaries do not give a free escape

Consider

\[
z^a e^{iz}e^{j\alpha z},\qquad
0\le a<A,\quad0\le i<I,\quad0\le j<J. \tag{6.1}
\]

There are \(N\asymp AIJ\) columns, so \(T\asymp AIJ/S\), while their
exponential type is \(L\asymp I+J\).  Optimizing the zero-removal radius
produces an unbounded Schwarz logarithm only if

\[
\frac{T}{I+J}\asymp\frac{AIJ}{S(I+J)}\longrightarrow\infty. \tag{6.2}
\]

If \(J\) is bounded, (6.2) forces \(A\to\infty\).  Evaluation of \(z^a\)
then contributes \(\lambda^a\); reduction of the finite extension
\(K_0(\lambda,\theta)/K_0(\theta)\) gives available coefficient
degree/height bounds growing with \(A\), which (5.1) charges cubically.  If
\(A\) is bounded, (6.2) forces \(J\to\infty\), and \(\theta^{jn}\) gives
available degree bounds growing with \(JS\), again cubically charged.

Making \(I\) huge does not repair the standard ledger.  With \(J\) bounded,
the analytic logarithm is only of scale \(\log A\), while the derivative
coefficient bound contains \(T\log I\) and the general measure adds an
\(A^3\)-scale degree factor.  With \(A\) bounded, the analogous comparison
is \(\log J\) against a \(J^3T\log I\)-scale available bound.  This is an
upper-bound dichotomy, not a proof that cancellations are impossible.
Note 1661 gives the full anisotropic ledger.

## 7. More points and dynamical scaling

Increasing \(S\) helps only after obtaining a lower bound whose leading
\(s\log s\) coefficient is uniform in \(S\).  Under (5.1), the available
relation-field degree bound also increases with \(S\).

Replacing \(1,\ldots,S\) by \(1,k,\ldots,k^{S-1}\) is worse in the standard
ledger: the largest \(\theta\)-exponent has scale \(Jk^{S-1}\), but there
are still only \(S\) zeros, and the largest point also enlarges the analytic
radius.  Dynamical scaling supplies no automatic saving.

## 8. Minimal missing lemma

It is enough to prove the following packet-specific statement.

> **Selected-place Liouville lemma.**  After primitive projective
> normalization, every nonzero numerator \(G_s\) in (3.3), uniformly for
> \(T\le s<r^2\), satisfies
> \[
> -\log|G_s(\theta)|
> \le C\bigl(B_s+q_s\log(q_s+2)\bigr)+O_S(s), \tag{8.1}
> \]
> where \(C\) depends on the fixed anchored data but not on \(S,T,s\).

A weaker relation-sensitive bound \(Cs\log s+O_S(s)\), with \(C\)
independent of \(S\), also suffices: choose \(S\) beyond the resulting
constant and compare with (4.3).

No such lemma follows from the abstract function-field product formula,
and (5.1) is much weaker.  This note therefore does **not** prove the
anchored case; it locates the missing arithmetic inequality precisely.

## 9. Sources

* M. Waldschmidt, [*Transcendence Methods*](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/QueensPaper52.pdf), Section 2.2.
* M. Waldschmidt, [*Auxiliary functions in transcendence proofs*](https://arxiv.org/abs/0908.4024), Sections 3.1.3--3.1.4.
* [Detailed Schneider--Lang proof with explicit ledgers](https://openmaths.org/courses/TR-TRANS/TR-TRANS-07.html), equations (7.13)--(7.18).
* M. Waldschmidt, [*Transcendence measures for exponentials and logarithms*](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/C5635244FCFA72CC15E5DFA69FFB568E/S1446788700021431a.pdf/div-class-title-transcendence-measures-for-exponentials-and-logarithms-div.pdf), J. Austral. Math. Soc. A **25** (1978).

The checker tools/check-quantitative-relative-schneider-lang.py verifies
the dimension, derivative entry, Vandermonde bound, and exponent ledgers.

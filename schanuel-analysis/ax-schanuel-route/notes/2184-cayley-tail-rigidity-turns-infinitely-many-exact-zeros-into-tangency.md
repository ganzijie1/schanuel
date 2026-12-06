# Note 2184. Cayley-tail rigidity turns infinitely many exact zeros into tangency

## 1. Correction to the horizontal-kernel shortcut

Note 2183 proves that finite Cayley powers span the correct confluent
Jordan space in the discrete exponent variable.  It does **not** by itself
identify that space with the theta--Ferrers boundary in the relation-jet
variable.  That identification is WPR, and Note 2140 proves that no finite
algebraic shift packet equals the Weyl derivative exactly.

Consequently a finite Cayley truncation generally satisfies the desired
connection identity only up to its analytic tail.  Approximate connection
closure cannot be inserted into the exact horizontal-kernel lemma of Note
2180.  HKR remains a sufficient bridge, not a theorem supplied by Notes
2181--2183.

There is, however, an exact alternative when the arithmetic determinant
vanishes for infinitely many truncation orders.

## 2. Scalar Cayley-tail asymptotic

For (0<|x|<1), put

\[
 L=2\operatorname {artanh}x,qquad
 R_N(x)=2\sum_{k=0}^{N-1}{x^{2k+1}\over2k+1},qquad
 T_N(x)=L-R_N(x).                                    \tag{2.1}
\]

Then

\[
 \boxed{
 T_N(x)={2x^{2N+1}\over(2N+1)(1-x^2)}(1+O(N^{-1})).} \tag{2.2}
\]

The estimate follows by factoring the first term of the tail; the
remaining geometric series has denominator ratios tending uniformly to
one.

Thus (T_N(x)) has a fixed eventual sign when (x) is real and nonzero,
and its exponential weight is

\[
 w(x)=-2\log|x|>0.                                   \tag{2.3}
\]

## 3. Multivariate initial-derivative theorem

Let (P\in\mathbf C[X_1,\ldots,X_n]) and
(L=(L_1,\ldots,L_n)) satisfy (P(L)=0).  Choose real Cayley radii
(0<|x_i|<1), let (T_{i,N}=T_N(x_i)), and put

\[
 L_N=L-T_N.                                          \tag{3.1}
\]

Taylor expansion is finite:

\[
 P(L_N)=
 \sum_{0<|\alpha|\le\deg P}
 {(-1)^{|\alpha|}\over\alpha!}
 (\partial^\alpha P)(L)\prod_iT_{i,N}^{\alpha_i}.    \tag{3.2}
\]

Give a nonzero derivative index (alpha) the exponential weight

\[
 W(\alpha)=\sum_i\alpha_iw(x_i).                     \tag{3.3}
\]

If the minimum of (W(alpha)) over
((\partial^\alpha P)(L)\ne0) is attained at a unique index
(alpha_*), then (2.2)--(3.2) give

\[
 \boxed{
 P(L_N)=C_{\alpha_*}
 N^{-|\alpha_*|}e^{-NW(\alpha_*)}(1+o(1)),
 \qquad C_{\alpha_*}\ne0.}                          \tag{3.4}
\]

In particular,

\[
 \boxed{P(L_N)\ne0\quad\text{for every sufficiently large }N.} \tag{3.5}
\]

Therefore exact vanishing for infinitely many (N) forces cancellation
of the entire minimum-weight initial derivative.  Under a unique-weight
choice it forces

\[
 (\partial^{\alpha_*}P)(L)=0.                        \tag{3.6}
\]

For a smooth relation and weights arranged so that a nonzero first
derivative is uniquely minimal, (3.6) is precisely a tangent-direction
vanishing.  In the least-counterexample setting, Note 2047 then gives
directional invariance and arity descent.

## 4. Separating the weights

Only finitely many derivative indices occur in (3.2).  Hence the set of
weight vectors (w\in\mathbf R_{>0}^n) for which two relevant indices tie
is a finite union of rational hyperplanes

\[
 (\alpha-\beta)\cdot w=0.                            \tag{4.1}
\]

Any weight vector outside this union gives a unique minimum.  For positive
algebraic bases (b_i\ne1), replacing (b_i) by an integer power changes

\[
 x_i(s_i)={b_i^{s_i}-1\over b_i^{s_i}+1}.             \tag{4.2}
\]

The resulting weights can be chosen successively to avoid the finitely
many ties relevant to one fixed polynomial (P).  This powering only
rescales logarithm coordinates by integers and is a finite Kummer cover,
so it is compatible with the weak-special/arity-descent classification.

Complex bases require sectorial phases as well as moduli; then equal
weights can have oscillatory cancellation.  The present theorem is
unconditional for the positive-real algebraic-logarithm branch and gives
the exact target for the complex extension: a phase-separated initial-form
lemma on residue classes of (N).

## 5. Revised geometric exit

There are now two valid, distinct exits for the arithmetic determinant.

1. **Exact HKR:** an entry-level connection identity gives a horizontal
   kernel and immediately produces a period-torsor exceptional germ.
2. **Infinite-zero tail rigidity:** product-formula estimates force exact
   zeros for infinitely many Cayley orders; (3.4) forces a tangent
   derivative to vanish; minimal-prime degree drop gives a translation
   stabilizer, which is the weakly special locus predicted by
   Ax--Schanuel.

The second exit needs no finite exact WPR identity.  It needs the arithmetic
construction to preserve the same fixed relation and to force zeros along
an unbounded sequence of truncation orders.  Notes 2171--2178 provide the
rank-one content mechanism; the remaining quantitative gate is the
all-place inequality on a thin confluent Ferrers packet.

Run

    python tools/check-note2184-cayley-tail-rigidity.py


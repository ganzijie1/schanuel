# Note 1640. Roy--Waldschmidt reduces the quadratic-slope gap to a critical tangent constraint

## 1. The corrected frontier

Let

\[
 \lambda=\log b\ne0,\qquad \theta=e^{\alpha\lambda}=b^\alpha,
\]

where \(b\in\overline{\mathbf Q}^{\times}\) and \(\alpha\) is quadratic
irrational.  Notes 1620--1634 treated a hypothetical relation

\[
                         P(\lambda,\theta)=0                 \tag{1.1}
\]

by eliminating \(\lambda\) and then applying a one-variable
transcendence measure to \(\theta\).  The best verified uniform measure
inserted there has cubic degree cost.  That is not the best available
two-variable input in the quadratic-slope case.

Roy and Waldschmidt prove that

\[
 \Phi(D,h)=C D^2h
 \left({h+\log D\over \log h+\log D}\right)^{1/2}             \tag{1.2}
\]

is a simultaneous algebraic-approximation measure for
\((\lambda,\theta)\).  Thus, for joint degree at most \(D\) and heights
at most \(h\),

\[
 \max\{|\lambda-\gamma _1|,|\theta-\gamma _2|\}
 \geq \exp\{-\Phi(D,h)\}.                                  \tag{1.3}
\]

This removes the extra full factor \(D/\log D\) in the old resultant
ledger.  It does **not** prove algebraic independence: for fixed \(h\),

\[
 \limsup_{D\to\infty}{\Phi(D,h)\over D^2}=Ch,                \tag{1.4}
\]

whereas the Roy--Waldschmidt specialization criterion requires

\[
 \liminf_{h\to\infty}{1\over h}
 \limsup_{D\to\infty}{\Phi(D,h)\over D^2}=0.                 \tag{1.5}
\]

The gap is therefore now a **strict critical-scale gain**, not a missing
power of \(D\).

## 2. Exact source of the critical exponent

Put

\[
 L=\log h+\log D,qquad M=h+\log D,qquad
 U\asymp D^2h\sqrt{M/L}.                                    \tag{2.1}
\]

In the proof of their Theorem 2.7, Roy and Waldschmidt choose, up to
fixed constants and integer parts,

\[
 S\asymp D^{1/2},\quad
 T_0\asymp {U\over DM},\quad
 T\asymp {U\over D^{3/2}h},\quad
 S_0\asymp {U\over DL}.                                    \tag{2.2}
\]

Substitution of (2.1) gives

\[
 T_0\asymp {Dh\over\sqrt{ML}},\qquad
 T\asymp \sqrt{{DM\over L}},\qquad
 S_0\asymp {Dh\sqrt M\over L^{3/2}}.                       \tag{2.3}
\]

The decisive zero-estimate inequality is

\[
                         S_0S^2>6T_0T^2.                     \tag{2.4}
\]

At the level of variable exponents, both sides are exactly

\[
             S_0S^2\asymp T_0T^2
             \asymp {D^2h\sqrt M\over L^{3/2}}.              \tag{2.5}
\]

Only the large fixed constant hidden in \(U\) makes (2.4) strict.  The
other inequality used in the proof,

\[
                            S_0S>6T^2,                        \tag{2.6}
\]

has ratio

\[
 {S_0S\over T^2}\asymp {\sqrt D\,h\over\sqrt{ML}},           \tag{2.7}
\]

and is not the equality which determines (1.2) in the asymptotic
regime.  Hence a successful improvement must alter the count behind
(2.4), or lower one of the height/multiplicity costs which forces
(2.2).  Merely sharpening constants in Liouville's final step cannot
produce (1.5).

## 3. What the hypothetical relation contributes immediately

Assume (1.1), with fixed nonzero
\(P\in\overline{\mathbf Q}[X,Y]\).  Enlarge a fixed number field \(K\)
so that it contains the coefficients of \(P\), \(b\), and \(\alpha\).
Let \(\gamma_1,\gamma_2\) be algebraic of joint degree at most \(D\) and
height at most \(h\), and suppose

\[
 \varepsilon=max\{|\lambda-\gamma_1|,|\theta-\gamma_2|\}
 \leq e^{-V}.                                                \tag{3.1}
\]

On a fixed neighbourhood of \((\lambda,\theta)\), Taylor's formula
gives

\[
 |P(\gamma_1,\gamma_2)|\leq C_P\varepsilon.                  \tag{3.2}
\]

If the left side is nonzero, the height estimate and Liouville's
inequality give, for a constant depending only on \(P\) and \(K\),

\[
 |P(\gamma_1,\gamma_2)|
 \geq \exp\{-C_P'D(h+\log D+1)\}.                            \tag{3.3}
\]

Consequently, as soon as

\[
 V>C_P'D(h+\log D+1)+O_P(1),                                \tag{3.4}
\]

one has the exact identity

\[
                         P(\gamma_1,\gamma_2)=0.              \tag{3.5}
\]

The Roy--Waldschmidt contradiction range \(V\asymp D^2h\sqrt{M/L}\)
is far beyond (3.4).  Thus under the counterexample hypothesis, every
putative approximant relevant to (1.3) lies on the **same fixed
algebraic curve** as the target.

This is stronger and more useful than the old resultant packet: no
elimination degree is paid.  But it is not itself a contradiction,
because a fixed curve has algebraic points of unbounded degree and
height.

## 4. The new information is tangent, not another scalar small value

Suppose that the point is nonsingular and, after interchanging
coordinates if necessary, \(P_Y(\lambda,\theta)\ne0\).  The local branch
has the form \(Y=f(X)\), and (3.5) implies

\[
 \gamma_2-\theta
 =-{P_X(\lambda,\theta)\over P_Y(\lambda,\theta)}
   (\gamma_1-\lambda)+O_P(|\gamma_1-\lambda|^2).              \tag{4.1}
\]

Thus the two errors used independently in the ambient proof actually
have only one first-order direction.  Equivalently,

\[
 P_X(\lambda,\theta)(\gamma_1-\lambda)
 +P_Y(\lambda,\theta)(\gamma_2-\theta)=O_P(\varepsilon^2).    \tag{4.2}
\]

At a singular point, the first nonzero homogeneous tangent cone gives
an analogous order-\(m\) constraint; normalization of the curve reduces
the local motion to one parameter.  Singularities therefore do not
restore two independent error directions.

The Roy--Waldschmidt algebraic-subgroup theorem only records the two
coordinatewise bounds \(O(e^{-V})\).  It does not exploit (3.5) or the
quadratic collision (4.2).  This identifies a precise possible upgrade:

> prove a relation-sensitive interpolation/subgroup estimate in which
> perturbations constrained to a fixed non-special curve replace one
> ambient first-order column by a second-order remainder.

If this changed the right side of (2.4) by any unbounded factor
\(g(D,h)\to\infty\), the required approximation exponent would become

\[
 {D^2h\sqrt{M/L}\over g(D,h)^c}                              \tag{4.3}
\]

for some fixed \(c>0\).  A gain tending to infinity with \(D\) at fixed
large \(h\) would make the inner limit in (1.5) vanish and prove the
quadratic-slope algebraic independence statement.

## 5. Why ordinary restriction to the curve is insufficient

One must not count (3.5) as an extra independent zero at every
interpolation point.  Restricting bidegree \((a,b)\) polynomials to a
fixed curve of bidegree \((d,e)\) leaves only

\[
 h^0(C,{\cal O}_C(a,b))=ea+db+O_P(1),                        \tag{5.1}
\]

as computed in Note 1637.  The ambient \(O(ab)\) coefficient supply is
lost.  Moreover the exponential derivation
\(\partial_X+\alpha Y\partial_Y\) does not descend to the quotient by
\((P)\), unless \(P\) is an excluded invariant curve.  Therefore simply
building the auxiliary polynomial in \(K[C]\) makes the interpolation
budget worse.

The only viable use of (3.5) visible at present is subtler: retain the
ambient auxiliary space and use the curve equation to force structured
linear dependence among **error columns** of the determinant.  This is
exactly where a Taylor-collision argument would have to enter the
algebraic-subgroup proof.

## 6. What has and has not been achieved

For quadratic \(\alpha\), the frontier is now:

1. differential Ax--Schanuel and the geometric reductions exclude the
   positive-dimensional and invariant exits;
2. the remaining point relation is Gel'fond's open relative algebraic
   independence problem for \((\log b,b^\alpha)\);
3. Roy--Waldschmidt supplies the optimal known degree scale \(D^2\), so
   the old cubic-measure deficit is not intrinsic here;
4. a hypothetical relation locks all sufficiently accurate algebraic
   approximants onto its fixed curve and makes their two errors tangent;
5. the missing theorem is a strict, unbounded saving in the critical
   equality (2.5), obtained from that tangent constraint without
   quotienting away the ambient interpolation dimension.

This is genuine narrowing, but not a proof.  In particular, (4.2) has
not yet been converted into a determinant-rank saving, and no existing
zero estimate checked so far provides that conversion.

## References

- D. Roy and M. Waldschmidt, [*Simultaneous Approximation and Algebraic
  Independence*](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/xq22667638726378.pdf),
  *Ramanujan Journal* **1** (1997), 379--430; especially Corollary 1.2,
  Theorem 2.7, and its proof in Section 9.
- Notes 1620--1634 and 1637 of this project for the resultant,
  transcendence-measure, and relation-curve ledgers superseded or used
  above.

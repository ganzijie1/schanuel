# Note 1828. The bare endpoint jet lattice is not saturated, but the geometric target usually is

## 1. Question and verdict

Put

\[
 U=e^{2t}-1,\qquad V=-\log(1-t)
\]

and let \(J_{d,T}\) be the \(T\times(d+1)^2\) integer matrix whose
\((n,(a,j))\)-entry is

\[
 D^n(U^aV^j)(0),\qquad 0\leq n<T,\quad 0\leq a,j\leq d.       \tag{1.1}
\]

There are two different saturation questions, and they have opposite
answers.

1. The bare column lattice is never saturated once \(T\geq3\): every
   column satisfies one fixed parity congruence and the first three Smith
   factors are \(1,1,2\).
2. For the model multiplier \(p=2-e^{2t}=1-U\), the relevant affine
   target is not \(e_0\) in the bare lattice.  After multiplication by
   \(p\), it is

   \[
   q=j_T(1/p)=j_T\!\left({1\over1-U}\right).
   \]

   This target obeys the parity congruence.  In fact its affine order is
   exactly one through a surprisingly large finite underinterpolation
   range.  The first nonunit thresholds for \(d=2,\ldots,7\) are

   \[
   9,16,21,28,37,46.                                  \tag{1.2}
   \]

The all-\(d\) theorem currently proved here is the explicit integral range

\[
 T\leq d+1.                                           \tag{1.3}
\]

Thus an integral affine lift is rigorously available on a linear (hence
subquadratic) scale.  The much longer unit interval in (1.2) is exact
finite evidence, not yet a theorem for every \(T=o(d^2)\).  In particular,
the tempting formula \((d+1)^2-4(d-3)\), which fits \(d=4,5,6\), already
fails at \(d=7\): the actual first threshold is \(46\), not \(48\).

## 2. Stirling factorization

Let \(c(n,j)\) denote the unsigned Stirling number of the first kind.
The exponential generating functions give

\[
 D^mV^j(0)=j!c(m,j),
 \qquad
 D^rU^a(0)=a!\,S(r,a)2^r,                            \tag{2.1}
\]

where \(S(r,a)\) is a Stirling number of the second kind.  Equivalently,
expanding \(U^a\) by finite differences and then using Leibniz gives the
entry formula

\[
 J_{n,(a,j)}=
 \sum_{k=0}^a(-1)^{a-k}{a\choose k}
 \sum_{m=j}^n {n\choose m}(2k)^{n-m}j!c(m,j).        \tag{2.2}
\]

Formula (2.2) is an exact binomial--Stirling factorization.  It proves
integrality without denominator clearing and is what the checker uses.

There is also a useful coordinate interpretation.  Since

\[
 t=1-e^{-V}
\]

and both substitutions have integral ordinary derivatives at zero,
composition by \(t\leftrightarrow V\) acts on every finite ordinary-jet
lattice by a lower unitriangular integer matrix.  Hence it is unimodular.
One may equivalently study

\[
 V^j\Phi(V)^a,qquad
 \Phi(V)=\exp\bigl(2(1-e^{-V})\bigr)-1.              \tag{2.3}
\]

This removes a coordinate artifact, but it does not make the image
saturated.

## 3. A universal Smith obstruction

For every \(F\in\mathbf Z[U,V]\), the first three jets satisfy

\[
 D^2F(0)\equiv D F(0)\pmod2.                         \tag{3.1}
\]

Indeed, at the origin

\[
 U'=2,quad U''=4,qquad V'=1,quad V''=1.
\]

The chain rule gives

\[
 D^2F-DF
 =2F_U+4F_{UU}+4F_{UV}+F_{VV},                       \tag{3.2}
\]

and \(F_{VV}(0,0)\) is even for an integral polynomial.  Thus (3.1)
holds.  On the other hand the columns \(1,V,U\) have first-three-jet
matrix

\[
 \begin{pmatrix}
 1&0&0\\
 0&1&2\\
 0&1&4
 \end{pmatrix},
\]

whose Smith form is \(\operatorname{diag}(1,1,2)\).  Therefore this is
the exact first obstruction.  In particular,

\[
 \gcd\{T\times T\text{ minors of }J_{d,T}\}\ne1
 \quad(d\ge1,\ T\ge3),                              \tag{3.3}
\]

whenever full row rank holds.  No proof of the affine problem can proceed
by asserting a universal integer right inverse for the bare jet map.

For comparison, when \(T\le d+1\), the columns
\(1,V,\ldots,V^{T-1}\) form a lower triangular matrix.  By (2.1), a
unimodular Stirling row operation changes it into

\[
 \operatorname{diag}(0!,1!,\ldots,(T-1)!).           \tag{3.4}
\]

This gives an explicit finite-index sublattice but not saturation.

## 4. The correct affine target

For the test model

\[
 p=2-e^{2t}=1-U,
\]

multiplication by \(p\) on ordinary integral jets is unimodular: it is
lower triangular with diagonal one, and its inverse

\[
 q={1\over1-U}=\sum_{a\ge0}U^a                     \tag{4.1}
\]

also has integral ordinary derivatives.  Hence solving

\[
 pH\equiv1\pmod {t^T}
\]

is equivalent to asking whether \(j_T(q)\) belongs to the column lattice
of \(J_{d,T}\).  Its jets obey the recurrence

\[
 q_0=1,qquad
 q_n=\sum_{k=1}^n{n\choose k}2^kq_{n-k}.             \tag{4.2}
\]

In particular \((q_0,q_1,q_2)=(1,2,12)\), so the target satisfies
\(q_2\equiv q_1\pmod2\).  The bare obstruction (3.1) does not obstruct
this affine class.

Let \(\Delta_T(M)\) be the gcd of the full-row minors.  If \(J_{d,T}\)
has full row rank, the exact affine order is

\[
 c(d,T)=
 {\Delta_T(J_{d,T})\over
  \Delta_T([J_{d,T}\mid q])}.                        \tag{4.3}
\]

This is the order of \(q\) in
\(\mathbf Z^T/J_{d,T}\mathbf Z^{(d+1)^2}\).  It includes higher
\(p\)-adic lifting information; equality of ranks modulo \(p\) is not
enough to decide whether \(p\mid c(d,T)\).

## 5. A proved integral lift

The geometric-series truncation

\[
 H_d(U,V)=1+U+\cdots+U^d                            \tag{5.1}
\]

has integral coefficients, lies in the \((d+1)\times(d+1)\) rectangle,
and satisfies

\[
 q-H_d={U^{d+1}\over1-U}.                            \tag{5.2}
\]

Since \(\operatorname{ord}_0U=1\), (5.2) proves

\[
 j_T(q)\in J_{d,T}\mathbf Z^{(d+1)^2},qquad
 c(d,T)=1,qquad T\le d+1.                           \tag{5.3}
\]

This is an explicit integral lift, not an application of Siegel's lemma.
It proves a linear unit interval with coefficient height zero.  It does
not yet exploit the \(V\)-columns and therefore falls well short of the
quadratic collision count.

## 6. Exact finite thresholds

Exact Smith computations give

\[
\begin{array}{c|c|c|c}
d&(d+1)^2&\min\{T:c(d,T)>1\}&c(d,T)\text{ there}\\ \hline
1&4&\text{none}&1\\
2&9&9&423911\\
3&16&16&195160300966438410006737928984812683\\
4&25&21&3\\
5&36&28&3\\
6&49&37&3\\
7&64&46&3
\end{array}                                          \tag{6.1}
\]

Thus the affine target is integrally liftable far beyond the theorem
(5.3) in every computed rectangle.  For \(d=6\), for example, every
prefix through \(T=36\) has affine order one even though the bare lattice
has been nonsaturated since \(T=3\).

The first nonunit value \(3\) for \(d=4,5,6,7\) is a higher-adic Smith
phenomenon, not a first-level rank jump modulo \(3\).  This is precisely
why a proof must track the target in Smith coordinates (or construct an
actual integral lift), rather than only compute the Smith factors of the
ambient lattice.

## 7. Consequence for the Ax--Schanuel route

This audit improves the arithmetic diagnosis in two ways.

* Universal saturation is false and is the wrong target.
* The special inverse target can nevertheless be primitive for a long
  interval, so the relation-adapted construction has not been ruled out
  by the large full-square affine indices of Note 1826.

What remains is an all-degree construction using the \(V\)-columns that
extends (5.1) from \(T=O(d)\) to a useful quadratic or uniformly
subquadratic range, with controlled coefficient height.  The finite data
in (6.1) justify pursuing that target-specific theorem, but do not prove
it.

## 8. Finite audit

Run

    python tools/check-note1828-smith-stirling-affine.py

and, for the more expensive \(d=7\) threshold,

    python tools/check-note1828-smith-stirling-affine.py --extended

The checker verifies (2.2), the parity obstruction, the displayed bare
Smith prefixes, the explicit geometric lift, and every first nonunit
threshold in (6.1).

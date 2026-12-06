# Note 1705. Sylvester valuation propagation exposes the Ferrers-ladder gap

## 1. Result of the audit

Let \(R=K[\Theta]\), let \(g\in R\) be irreducible, and let \(A\) be a
\(q\times q\) chart matrix with

\[
 D_0=\det A,\qquad \nu_g(D_0)=0.                              \tag{1.1}
\]

Write a larger matrix in block form

\[
 M=\begin{pmatrix}A&U\\V&W\end{pmatrix}.                    \tag{1.2}
\]

For an extra row \(r\) and extra column \(e\), let

\[
 G_{r,e}=\det\begin{pmatrix}A&U_e\\V_r&W_{r,e}\end{pmatrix}.
                                                                    \tag{1.3}
\]

The exact multiborder identity is

\[
 \boxed{
 D_0^{,k-1}
 \det M_{B\cup I,B\cup J}
 =\det(G_{r,e})_{r\in I,e\in J},
 \qquad |I|=|J|=k.}                                         \tag{1.4}
\]

This is the generalized Sylvester identity, equivalently the iterated
Desnanot--Jacobi identity.  It completely determines the \(g\)-adic
propagation because \(D_0\) is a \(g\)-unit.

If every entry in each of the rows \(r\in I_0\) of the border matrix
\(G=(G_{r,e})\) is divisible by \(g^{a_r}\), then every multiborder using
those rows satisfies

\[
 \boxed{
 \nu_g\!\left(\det M_{B\cup I,B\cup J}\right)
 \ge\sum_{r\in I\cap I_0}a_r.}                              \tag{1.5}
\]

In particular, a common factor of the first Ferrers border, with only one
new row fixed, propagates only one guaranteed copy of \(g\).  It does **not**
propagate \(g^k\) through a \(k\)-step ladder.  A nonzero top determinant may
be divisible by \(g\), so nonvanishing alone gives no contradiction.

This is the missing hypothesis in the proposed ladder argument.  To force a
contradiction one must additionally prove at least one of:

1. enough independent border rows have controlled positive \(g\)-valuation,
   and the resulting lower bound exceeds the degree of the top determinant;
2. the top determinant is a \(g\)-unit;
3. the Ferrers row recurrence preserves the ideal \((g)\) and supplies a new
   independent \(g\)-divisible row at every level.

None follows from the first-border gcd alone.  In fact, Euler differentiation
preserves almost no prime ideals.  In characteristic zero, for a nonconstant
irreducible \(g\),

\[
 \Theta\frac d{d\Theta}(g)\in(g)
 \quad\Longleftrightarrow\quad g\sim\Theta.                  \tag{1.6}
\]

Indeed, irreducibility gives \(\gcd(g,g')=1\), so
\(g\mid\Theta g'\) forces \(g\mid\Theta\).  Conversely \((\Theta)\) is
Euler-stable.  Thus the experimentally observed factor \(g=\Theta\) can be
transported through pure Euler operations, but \(g=\Theta-1\) cannot: one has
\(\Theta\,d g/d\Theta=\Theta\notin(g)\).  Any propagation of the latter must
come from additional determinant structure.

## 2. Proof of the exact propagation law

Localize \(R\) at the prime \((g)\).  By (1.1), \(A\) is invertible there.
Its Schur complement is

\[
 S=W-VA^{-1}U.                                                \tag{2.1}
\]

The one-border determinant formula gives

\[
 G_{r,e}=D_0S_{r,e}.                                         \tag{2.2}
\]

For equal-cardinality extra row and column sets \(I,J\), block elimination
gives

\[
 \det M_{B\cup I,B\cup J}=D_0\det S_{I,J}.                  \tag{2.3}
\]

Taking the determinant of (2.2) on \(I\times J\) and comparing with (2.3)
proves (1.4).  Expanding the right side of (1.4) by permutations proves
(1.5): every term takes exactly one entry from each selected row, and hence
contains \(g^{\sum a_r}\).

More generally, if

\[
 c_{r,e}=\nu_g(G_{r,e}),                                     \tag{2.4}
\]

then

\[
 \nu_g\!\left(\det M_{B\cup I,B\cup J}\right)
 \ge \min_{\pi:I\simeq J}\sum_{r\in I}c_{r,\pi(r)}.        \tag{2.5}
\]

The inequality can be strict because lowest-valuation permutation terms can
cancel.  Thus the correct lower bound is a tropical assignment problem on
the *whole* border matrix, not a repeated multiplication of the gcd of its
first row.

## 3. Minimal counterexample to the claimed contradiction

Take \(R=K[\Theta]\), \(g=\Theta\), \(D_0=1\), and

\[
 M=\begin{pmatrix}
 1&0&0\\
 0&g&g\\
 0&0&1
 \end{pmatrix}.                                               \tag{3.1}
\]

Use the upper-left \(1\times1\) chart.  For the first extra row, both first
borders equal \(g\), so their gcd is \(g\nmid D_0\).  Nevertheless

\[
 \det M=g\ne0.                                                \tag{3.2}
\]

The second border row is \((0,1)\), so (1.5) supplies exactly one copy of
\(g\), and (3.2) is sharp.  This example is already upper triangular and
fraction-free; neither Desnanot--Jacobi nor Bareiss can create another copy.

The example does not prove that the actual Hermite/Ferrers matrix fails.
It proves that its special jet recurrence must be used explicitly.  A proof
based only on the first bordered gcd, chart invertibility modulo \(g\), and
top-level nonvanishing is incomplete.

## 4. The exact colon obstruction

For the fixed first Ferrers row of Notes 1689 and 1691, let

\[
 I=(G_e:e\notin B)=(\gamma)\subset R.                        \tag{4.1}
\]

Since \(R\) is a PID,

\[
 \boxed{
 (I:D_0)=
 \left(\frac{\gamma}{\gcd(\gamma,D_0)}\right).}             \tag{4.2}
\]

Thus the uncancelled factor in Note 1691 is exactly the generator of a colon
ideal, not an artefact of a chosen gcd algorithm.  The legally normalized
residual family generates the unit ideal precisely when
\(\gamma\mid D_0\).  Formula (1.4) does not prove this divisibility: if a
prime \(g\mid\gamma\) but \(g\nmid D_0\), it merely puts the first Schur row
in \(gR_{(g)}\).

Modulo \(g\), this has a transparent linear-algebra meaning.  The first new
row agrees, on every available extra column, with its unique linear
combination of the base rows.  Adding later rows can restore full rank, as
(3.1) demonstrates.

## 5. What fraction-free Bareiss does and does not save

Bareiss exact division proves identities such as (1.4) without introducing
spurious denominators.  It does not by itself give the additive height bound

\[
 O\bigl(B+q^2\log(q+2)\bigr).                                \tag{5.1}
\]

Indeed, arbitrary polynomial data already occur as bordered residuals.  For
any \(F_1,\ldots,F_m\in R\), take

\[
 A=(1),\quad V=(0),\quad U=0,\quad W=(F_1,\ldots,F_m).       \tag{5.2}
\]

Then \(D_0=1\) and \(G_e=F_e\).  Consequently no theorem using only the
abstract bordered-minor form and fraction-free exactness can improve generic
Bezout bounds.  The Hermite displacement/Ferrers structure must provide the
saving.

The usual coefficient-height inequalities are

\[
 h(PQ)\le h(P)+h(Q)+\log(\deg P+1),
 \qquad
 h(P+Q)\le\max(h(P),h(Q))+\log2.                             \tag{5.3}
\]

A generic \(q\)-stage Bareiss or subresultant computation forms determinants
with \(q\) independent height-\(B\) inputs, hence its direct bound is
\(qB+O(q^2\log q)\).  Fraction-free means that this growth is genuine
multilinear numerator growth rather than denominator swell.

## 6. A rigorous single-charge criterion

The following is a sufficient structural target for the desired short
certificate.

**Single-charge transition proposition.**  Let
\(P=(P_1,\ldots,P_m)^t\in R^m\) be the legally normalized residual vector.
Suppose there are elementary polynomial matrices

\[
 T_1,\ldots,T_L\in\operatorname{GL}_m(R),\qquad L=O(q),       \tag{6.1}
\]

such that

\[
 T_L\cdots T_1P=(d,0,\ldots,0)^t,qquad 0\ne d\in K,         \tag{6.2}
\]

and both the matrices and their inverses satisfy

\[
 \sum_{s=1}^L
 \bigl(h(T_s)+h(T_s^{-1})
       +\deg(T_s)\log(q+2)\bigr)
 \le Cq^2\log(q+2).                                         \tag{6.3}
\]

If clearing the one initial projective content and the final scalar \(d\)
costs at most \(B+O(q^2\log q)\), then the first row of
\(T_L\cdots T_1\) gives a Bezout certificate

\[
 \sum_e A_eP_e=d                                             \tag{6.4}
\]

with

\[
 \max_e h(A_e)+\max_e\deg A_e+h(d)
 =O(B+q^2\log(q+2)).                                         \tag{6.5}
\]

This follows immediately by iterating (5.3); the input height \(B\) appears
only in the initial content/final scalar and is not reinserted at every
transition.  The proposition is useful because it separates two questions:

1. fraction-free elimination supplies exact transitions;
2. the still-unproved Hermite theorem must show that, after visible content
   removal, those transitions and their inverses satisfy the aggregate bound
   (6.3) independently of \(B\).

Ordinary Bareiss only proves exact divisibility, not (6.3).  Establishing
(6.3) requires a normalized displacement-rank recurrence, a bounded-height
Neville network over \(K[\Theta]\), or an equivalent short colon certificate.

## 7. Status

The valuation propagation problem is now exact: it is governed by (1.4) and
the tropical bound (2.5).  These formulas expose a genuine gap in the hoped
first-border argument.  They neither prove that an uncancelled \(g\) occurs
in the actual economical Hermite packet nor prove that it cannot occur.

The next finite-but-symbolic target is therefore not another gcd table.  It
is to derive the full border valuation matrix \((\nu_gG_{r,e})\) from the
actual Ferrers jet recurrence and prove either enough positive row weights
for a degree contradiction or the unit colon identity (4.2), together with
the transition-height estimate (6.3).  Until then the short-Bezout selection
step remains conditional.

`tools/check-sylvester-ferrers-valuation.py` verifies (1.4) exactly on generic
symbolic blocks, realizes the sharp counterexample, checks the colon formula
on exact polynomial families, and confirms the arbitrary-residual embedding
(5.2).  These checks support the algebraic identities; the note's conclusions
are the proved propositions above, not an extrapolation from experiments.

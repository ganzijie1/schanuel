# The complete bigraded Hasse frame is unimodular, but lives in transverse principal parts

## 1. The square total-degree packet

Let

\[
 S_D=\{(i,j)\in\mathbf Z_{\geq0}^2:i+j\leq D\},\qquad
 R_D=\{(\beta,s)\in\mathbf Z_{\geq0}^2:\beta+s\leq D\}.
\]

Both sets have cardinality

\[
                              N={D+2\choose2}.           \tag{1.1}
\]

For any power series \(G(t)\in tK[[t]]\), and even with an arbitrary
additive centre \(x\), form the Hasse coefficient matrix

\[
 M_D(G,x)=
 \left([u^\beta t^s](x+u+G(t))^i(1+t)^j\right)_
 {\substack{(\beta,s)\in R_D\\(i,j)\in S_D}}.          \tag{1.2}
\]

Order row blocks by increasing \(\beta\), and column blocks by increasing
\(i\); inside them order \(s\) and \(j\) increasingly.  These conventions
fix the sign.

## 2. Block triangularity and Pascal diagonal

Coefficient extraction in `u` gives

\[
 [u^\beta](x+u+G)^i=
 \begin{cases}
 {i\choose\beta}(x+G)^{i-\beta},&\beta\leq i,\\
 0,&\beta>i.
 \end{cases}                                             \tag{2.1}
\]

Thus the matrix is block upper triangular with row-block label \(\beta\)
and column-block label \(i\).  On the diagonal \(i=\beta\), all dependence
on \(x\) and \(G\) disappears.  The block has size \(D-i+1\) and is

\[
 P_{D-i}=\left([t^s](1+t)^j\right)_{0\leq s,j\leq D-i}
              =\left({j\choose s}\right)_{0\leq s,j\leq D-i}. \tag{2.2}
\]

With increasing row and column orders this is upper triangular with unit
diagonal.  Therefore

\[
 \boxed{\det M_D(G,x)=1.}                               \tag{2.3}
\]

The sign is exactly positive in the stated order.  No hypothesis on the
higher coefficients of \(G\) is needed.  In particular, true logarithms,
truncated logarithms, and arbitrary denominator-bearing perturbations all
give the same determinant.

This is a genuinely Hasse-normalized statement.  Replacing coefficient
rows by ordinary derivatives multiplies rows by \(\beta!s!\) and destroys
the unimodular diagonal.

## 3. Exact `lambda,b` character

There are two scaling conventions, and they should not be conflated.

If the whole additive coordinate is scaled, set

\[
 F_{i,j}=\lambda^i(x+u+G)^i b^j(1+t)^j.                \tag{3.1}
\]

This is a column scaling, so

\[
 \boxed{\det M_D^{\rm simultaneous}
        =\lambda^{E_D}b^{E_D}},
 \qquad
 E_D=\sum_{(i,j)\in S_D}i
    =\sum_{(i,j)\in S_D}j
    ={D+2\choose3}.                                    \tag{3.2}
\]

For real nonzero \(\lambda,b\), its sign is

\[
                 \operatorname {sgn}(\lambda b)^{E_D}. \tag{3.3}
\]

By contrast, the leaf-only convention used in Note 1423 is

\[
                         (x+u+\lambda G(t))^i
                         b^j(1+t)^j.                   \tag{3.4}
\]

Here \(\lambda\) occurs only in strictly off-diagonal blocks, hence

\[
 \boxed{\det M_D^{\rm leaf-only}=b^{E_D}.}              \tag{3.5}
\]

If the transverse variable is written \(\lambda u\) as well, (3.2) is
recovered.  This normalization distinction explains whether the fixed
adjugate divisor appears in the determinant character.

## 4. The exact total `t`-order

The sum of the selected leaf orders is cubic:

\[
 \sum_{(\beta,s)\in R_D}s
 =\sum_{\beta=0}^{D}\sum_{s=0}^{D-\beta}s
 =\sum_{m=0}^{D}{m+1\choose2}
 =\boxed{{D+2\choose3}}.                               \tag{4.1}
\]

By symmetry the total transverse Hasse order \(\sum\beta\) is the same.
Thus this complete two-graded frame has only \(\Theta(D^3)\) total leaf
order, rather than the quartic factorial ledger of a one-graded packet with
\(N=\Theta(D^2)\) consecutive ordinary derivatives.

## 5. Exact terminal-assignment minimum

Use the true/truncated row identity of Notes 1423 and 1431.  A row
\((\beta,s)\) can finish at a terminal transverse index \(a\geq\beta\).
Let \(n_a\) be the number of rows assigned to `a`.  With tail order
\(T>D\), the relaxed tail/collision ledger is

\[
 W(\boldsymbol a)=
 T\sum_{(\beta,s)}(a_{\beta,s}-\beta)
 +\sum_{a\geq0}{n_a\choose2}.                          \tag{5.1}
\]

The exact minimum is

\[
 \boxed{
 \min_{a_{\beta,s}\geq\beta}W(\boldsymbol a)
 ={D+2\choose3},}                                      \tag{5.2}
\]

and it is uniquely attained by

\[
                              a_{\beta,s}=\beta.        \tag{5.3}
\]

Indeed, the base group at \(a=\beta\) has

\[
                              m_\beta=D-\beta+1         \tag{5.4}
\]

rows.  Suppose \(r_\beta\) of these rows are moved to higher terminal
indices and put \(R=\sum r_\beta\).  Ignoring all collision contributions
created at their destinations can only lower the cost.  Removing the rows
from their original groups reduces collision by at most

\[
 \sum_\beta\left[{m_\beta\choose2}
                 -{m_\beta-r_\beta\choose2}\right]
 \leq D R.                                             \tag{5.5}
\]

Every moved row pays at least one tail step, hence at least \(TR\).  Since
\(T>D\), every nontrivial move strictly increases (5.1).  At the base
assignment,

\[
 \sum_{\beta=0}^{D}{m_\beta\choose2}
 =\sum_{m=1}^{D+1}{m\choose2}
 ={D+2\choose3}.                                      \tag{5.6}
\]

For the actual low rows the conclusion is even more immediate: a term with
\(a>\beta\) contains a tail of order at least \(T>s\), so its coefficient
vanishes.  Thus (5.3) is forced before relaxation.

Equations (4.1) and (5.2) coincide.  The complete bigraded packet spends
exactly its cubic total Taylor order and has no hidden tail alternative.

## 6. The clean triangle has zero net Cauchy gain

The equality just obtained is also a warning.  At the clean assignment
\(a=\beta\), put \(m_\beta=D-\beta+1\).  Then the collision exponent is

\[
 C=\sum_{\beta=0}^{D}{m_\beta\choose2}
  =\sum_{\beta=0}^{D}\sum_{s=0}^{m_\beta-1}s.          \tag{6.1}
\]

But the right side is exactly the total selected row order

\[
                         S=\sum_{(\beta,s)\in R_D}s.    \tag{6.2}
\]

Hence

\[
 \boxed{C=S,\qquad W-S=0.}                              \tag{6.3}
\]

On a fixed pair of Cauchy radii, the factor gained from forcing distinct
Taylor orders is spent completely when the coefficients in those same rows
are extracted.  The identity determinant removes denominators and moving
minor costs; it creates no analytic smallness.  In particular, one must not
compare the cubic number in (5.2) directly with an arithmetic loss without
subtracting the cubic Cauchy extraction ledger (6.2).

The next target must therefore be an **overcomplete** construction.  Enlarge
the source-column packet and use a Hermite--Pade kernel to force every
terminal vector function \(f_\beta(t)\) to have an additional common
vanishing order \(H\) beyond the triangular orders already consumed by
coefficient extraction:

\[
                         f_\beta(t)=t^H\widetilde f_\beta(t)
                         \quad(0\leq\beta\leq D).       \tag{6.4}
\]

If this is achieved uniformly in the same integral Hasse lattice, the
terminal-row wedge receives an extra order proportional to the number of
rows (ideally \(NH\)), while the fixed row-extraction cost remains \(S\).
That surplus, not the clean Pascal collision, is the possible analytic
small quantity.  Its coefficient height and its survival after contraction
to a scalar principal-parts class are the two new ledgers to prove.

## 7. Composition with the complete adjugate spatial frame

Note 1420 constructs adjugate coordinates whose leaf symbols are

\[
                         G_r(Q,\Gamma_Q(z))
                         =\Delta(Q)z_r+O(|z|^2),        \tag{7.1}
\]

and proves that their complete Hasse monomial frame has determinant a fixed
power of the one chart divisor \(\Delta(Q)\).  The present matrix supplies
the complementary two-graded transition between transverse Hasse order
\(\beta\) and leaf order \(s\).

After choosing the simultaneous normalization, \(\lambda=\Delta(Q)\) in
(3.2), composition contributes only

\[
                         \Delta(Q)^{E_D}b^{E_D},        \tag{7.2}
\]

in addition to the fixed power already recorded by Note 1420.  With the
leaf-only normalization, the new transition is independent of \(\Delta\)
and the divisor remains entirely in the spatial frame.  Either bookkeeping
is exact; one must use the same convention throughout and avoid counting
the adjugate factor twice.

Consequently the combined geometric frame has:

1. no moving Pluecker minor;
2. no factorial diagonal;
3. only a fixed adjugate divisor character;
4. cubic total leaf order and the exact cubic terminal minimum (5.2).

At the level of formal principal parts, this closes the frame problem much
more cleanly than choosing a sparse endpoint minor.

## 8. The Note 1410 obstruction remains decisive

The rows with \(\beta>0\) are transverse Hasse derivatives.  If the joint
auxiliary section vanishes on the diagonal arithmetic variety, these rows
measure its class in

\[
             I_{\Delta}^{\beta}/I_{\Delta}^{\beta+1}   \tag{8.1}
\]

and its higher principal-parts analogues.  They do not descend to scalar
functions in the coordinate ring of the diagonal.  This is exactly the
tangent/transverse distinction of Note 1410.

Therefore (2.3) does **not** by itself produce a Philippon auxiliary value.
It proves that the transverse principal-parts bundle has an explicit,
unimodular local Hasse frame (up to the fixed adjugate character).  A usual
relative Philippon criterion sees tangent sections modulo the diagonal
ideal; it sends an identically vanishing joint section to zero and cannot
use its first nonzero transverse coefficient as a scalar value.

The route becomes valid only after supplying one of the missing bridges:

1. an arithmetic slope/Philippon criterion formulated for the filtered
   conormal or principal-parts bundle, with this Hasse frame as its integral
   lattice;
2. a controlled off-diagonal displacement converting the transverse jet
   to a nonzero small scalar without losing the cubic budget; or
3. a `K`-defined contraction of the transverse jet to a scalar section
   nonzero modulo the arithmetic base ideal, together with a quantitative
   archimedean norm bound.

Thus the complete bigraded matrix is not blocked algebraically.  It is
blocked at the final arithmetic criterion: existing scalar relative
criteria do not consume the transverse Hasse data that make the determinant
unimodular.

## 9. Verdict

The requested determinant and ledger are exact:

\[
 \det M_D=1,\qquad
 \sum s=\min W={D+2\choose3},                           \tag{9.1}
\]

with the characters (3.2) or (3.5) according to normalization.  This is a
stronger finite-frame result than the low-height Pluecker search: no minor
selection or denominator estimate is needed.

But it relocates, rather than removes, the main conceptual gap.  The clean
triangle has zero net Cauchy gain by (6.3), and its transverse data live in
principal parts, precisely the object not seen by the scalar Philippon
framework audited in Note 1410.  The actionable next object is an
overcomplete Hermite--Pade kernel producing the surplus vanishing (6.4).

`tools/check-complete-bigraded-hasse-matrix.py` verifies the symbolic block
structure and determinant, both scaling conventions, the cubic identities,
and the exact terminal-assignment minimum by exhaustive small-degree search.

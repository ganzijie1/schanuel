# Note 1562. Effective multi-minor Bezout has no extra height exponent, but the global Newton packet is still too tall

Note 1558 showed that the primitive high-Ferrers matrix generally has no
single localized-unit maximal minor.  This note gives an effective bound for
the required multi-minor Bezout identity.  The good news is that passing from
one minor to many does **not** square the logarithmic height.  The bad news is
that the presently proved height of the actual global matrix is far above the
quadratic small-value budget.  The principal-part/Andreief structure gives a
much better bound before global Newton gluing, but a height-stable comparison
theorem for that gluing is still missing.

## 1. A sharp elementary Bezout-height lemma

Let nonzero integers \(a_1,\ldots,a_n\) satisfy

\[
 d=\gcd(a_1,\ldots,a_n),\qquad H=\max_i|a_i|.
\]

There is a subset \(I\) and integers \(b_i\), \(i\in I\), such that

\[
 \sum_{i\in I}b_i a_i=d,
 \qquad |I|\le 1+\lfloor\log _2(H/d)\rfloor,
 \qquad \boxed{\max_{i\in I}|b_i|\le H/d}.             \tag{1.1}
\]

Indeed, retain an integer only when it strictly decreases the running gcd.
Every strict decrease replaces a positive integer by a proper divisor and
hence divides it by at least two.  This proves the support bound.  Divide the
retained integers by \(d\), choose the first one \(A>0\), and work in
\(\mathbf Z/A\mathbf Z\).  The other retained residues generate the whole
cyclic group.  In its directed Cayley graph, a shortest path from zero to one
has length at most \(A-1\).  It gives nonnegative coefficients \(c_i\) with
\(\sum c_i\le A-1\) and

\[
 \sum_{i>1}c_i(a_i/d)\equiv1\pmod A.
\]

The coefficient of the first integer is then
\((1-\sum_{i>1}c_i(a_i/d))/A\).  Its absolute value is at most \(H/d\),
as are all the other coefficients.  This proves (1.1).  Thus

\[
 \boxed{\log\max|b_i|\le\log H-\log d.}               \tag{1.2}
\]

The very large greedy coefficients in Note 1558 are therefore an artefact
of that particular extended-gcd order, not an intrinsic lower bound.

## 2. Consequence for a rectangular right inverse

Let \(M\in\mathbf Z^{R\times N}\) have full row rank, entry bound
\(E=\max(1,|M_{ij}|)\), and maximal minors \(\Delta_J\).  Put

\[
 d=\gcd_J|\Delta_J|,
 \qquad H=\max_J|\Delta_J|.
\]

Hadamard gives

\[
 \boxed{\log H\le R\log E+{R\over2}\log R.}           \tag{2.1}
\]

For every nonsingular column set \(J\), embed
\(\operatorname {adj}(M_J)\) into an \(N\times R\) matrix \(X_J\).  Then
\(MX_J=\Delta_J I_R\).  Combining (1.1) with these identities gives

\[
 X={1\over d}\sum_{J\in I}b_JX_J,
 \qquad MX=I_R.                                      \tag{2.2}
\]

Writing \(q=|I|\), every numerator of (2.2) is bounded by

\[
 q{H\over d}(\sqrt{R-1}E)^{R-1}.                    \tag{2.3}
\]

Consequently both the numerator height and the denominator charge are
\(O(R\log E+R\log R)\); explicitly,

\[
\begin{aligned}
 \log H_{\rm num}(X)
 &\le \log q+\log(H/d)+(R-1)\log E
       +{R-1\over2}\log(R-1),\\
 \log d&\le\log H.
\end{aligned}                                      \tag{2.4}
\]

Thus a localized Fitting unit plus an entry-height bound really does give
an effective right inverse, and the multi-minor step introduces no new
power of the height parameter.

## 3. What Andreief proves locally

For one periodic-Hermite fibre use the notation of Notes 1530 and 1535:

\[
 Q(K)=\prod_{k=0}^s(K-k)^m,
 \qquad n=(s+1)m,
 \qquad D=s+m-1.
\]

For row \(r\), put \(a_*=m-r-1\) and
\(L_s=\operatorname {lcm}(1,\ldots,s)\).  Multiplying the principal-part
row by

\[
                    (s!)^mL_s^{a_*}r!                \tag{3.1}
\]

makes every coefficient \(A_{r,(k,\ell)}\) in Note 1535 integral.  From
the explicit expansion of \(\rho_{k,a}\),

\[
 |(s!)^mL_s^{a_*}r!A_{r,(k,\ell)}|
 \le {s\choose k}^{m}L_s^{a_*}{ms+a-1\choose a}.     \tag{3.2}
\]

The elementary estimates \(L_s\le4^s\),
\({s\choose k}\le2^s\), and
\({ms+a-1\choose a}\le2^{ms+a}\) imply

\[
             \log\|A_r^{\rm int}\|_\infty=O(D^2).   \tag{3.3}
\]

For a retained principal-part depth \(L\le h+1\),

\[
 \left|{L-1\choose\ell-1}k^{L-\ell}\right|
 \le (2D)^h.                                         \tag{3.4}
\]

There are at most \((s+1)(m-1)=O(D^2)\) confluent states.  The
Andreief/Cauchy--Binet formula therefore gives, after the row scalings
(3.1),

\[
 \log|\det N_{I,J}|
 \le |I|\bigl(O(D^2)+O(h\log D)+O(\log D)\bigr).     \tag{3.5}
\]

At the high-rim choice \(h=O(D^{2/3})\) and \(|I|=R=O(D)\), this is

\[
                     \boxed{O(D^3)}.                 \tag{3.6}
\]

The upper-Toeplitz and Pascal changes use only the first \(h+1\)
coefficients.  Their binomial coefficient norms add
\(O(h^2\log D)=o(D^2)\) per row, so (3.6) remains valid for a single
fibre's principal-part--Toeplitz--Pascal block.  Primitive row division can
only decrease the integral entry bound.

This is a genuine all-parameter local estimate.  It does not yet apply to
the Newton-corrected global block: later fibres contribute to low Newton
powers, and no integral factorization has been proved which carries the
row scalings (3.1) through those contributions without multiplying their
heights.

## 4. The unconditional global bound

There is nevertheless a coarse bound for the actual matrix of Note 1558.
Let \(B_D\) be the full square Ferrers evaluation matrix of Note 1509.  Its
size is

\[
 M_D=\sum_{s=0}^D(s+1)(D-s+1)={D+3\choose3}.          \tag{4.1}
\]

Every entry of \(B_D\) is
\(s^v(q!/(q-i)!)k^{q-i}\), with
\(q<\tau_D\), \(i,v\le D\), and \(s,k\le D\).  Hence, for \(D\ge2\),

\[
 E_D:=\max(1,|(B_D)_{\alpha\beta}|)
 \le D^{\tau_D+2D}.                                  \tag{4.2}
\]

The row \(U_rB_D^{-1}\) is a sum of at most \(M_D\) cofactor rows.
Clearing its common determinant and then dividing by its integer content
therefore gives

\[
 \log\max|M^{\rm prim}_{D,T}(r,j)|
 \le \log M_D+(M_D-1)
       \left((\tau_D+2D)\log D+{1\over2}\log M_D\right).            \tag{4.3}
\]

Projection to the high window cannot increase this bound.  Since
\(M_D=O(D^3)\), \(\tau_D=O(D^2)\), and \(R=O(D)\), (2.1), (1.2), and
(4.3) give the unconditional estimates

\[
\begin{aligned}
 \log H_{\rm minor}&=O(D^6\log D),\\
 \log H_{\rm Bezout}&=O(D^6\log D),\\
 h(X)&=O(D^6\log D).
\end{aligned}                                        \tag{4.4}
\]

These are deliberately coarse, but they are rigorous for the global
primitive normalization.  The local structure suggests the much better
target

\[
 \boxed{\log H_{\rm minor},\ \log H_{\rm Bezout},\ h(X)=O(D^3)}       \tag{4.5}
\]

provided one proves a height-stable integral Newton/Andreief comparison.
Even (4.5), however, is not the old quadratic-height theorem.

## 5. Comparison with the analytic budgets

The one-centre restricted-jet/Massold packet of Note 1478 has contact
\(T_D\asymp D^2\), analytic smallness

\[
                         V_D=\Theta(D^2\log D),       \tag{5.1}
\]

and needs total normalized height \(O(D^2)\) for a logarithmically strict
surplus.  The proved global estimate (4.4) is unusable there.  Even the
conjectural height-stable local estimate (4.5) exceeds (5.1) by a factor
\(D/\log D\).  Thus multi-minor Bezout is not the missing quadratic-height
miracle.

For Philippon, with auxiliary degree \(\delta_D\asymp D\) and defect
dimension \(k\), the required inequality is

\[
 S_D>C(\sigma_D+\delta_D)\delta_D^k.                 \tag{5.2}
\]

Charging even \(\sigma_D=O(D^3)\) from (4.5) makes the right side
\(O(D^{k+3})\), while the currently available one-centre value exponent is
only \(O(D^2\log D)\).  Hence it fails already for \(k=0\), and a fortiori
for every Schanuel defect \(k\ge1\).

The general two-radius ledger has gain

\[
                   N T\log(T/L).                     \tag{5.3}
\]

If \(T\asymp D^2\), an \(O(D^3)\) correction would be negligible whenever
\(N\log(T/L)\gg D\).  This is only a conditional scale observation.  No
proved packet identification relates the Ferrers parameter \(D\), the
dilation-centre count \(N\), and the same global primitive right inverse;
nor has it been proved that the Bezout correction is paid once rather than
once per centre.  Therefore the present normalization cannot yet be
declared compatible with the two-radius construction.

## 6. Exact remaining height theorem

The arithmetic rank theorem should now be paired with the following
separate statement.

> **HEIGHT-STABLE GLOBAL NEWTON--ANDREIEF.**  After the canonical primitive
> row normalization, the Newton-corrected high-Ferrers matrix admits an
> integral factorization through the confluent states of Note 1535 whose
> operator and inverse-operator logarithmic norms are \(O(D^2)\).

This theorem would combine (3.6) with (1.1)--(2.4), proving an effective
\(O(D^3)\) localized right inverse.  A further arithmetic cancellation of
one full factor \(D\), or a proved multicentre payment mechanism satisfying
the condition after (5.3), is still required before the existing
Massold/Philippon small-value budget closes.

`tools/check-effective-ferrers-bezout-height.py` verifies the exact
Bezout-support lemma on exhaustive small tuples, checks (2.1)--(2.4) on the
matrices of Note 1558 through \(D=14\), and prints the global and local scale
comparisons.

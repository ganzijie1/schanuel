# Note 2108. A common nonzero normal value does not reduce the return threshold

## 1. The tempting but incomplete count

Suppose independent admissible normal functions
\(\nu_1,\ldots,\nu_q\) have a common nonzero value on an irreducible
codimension-\(r\) subvariety \(D\):

\[
 \nu_1|_D=\cdots=\nu_q|_D.                            \tag{1.1}
\]

The \(q-1\) differences \(\nu_i-\nu_1\) vanish on \(D\), so their
restricted extensions split.  A diagonal direction may remain nonzero.
It is tempting to count \(q\) matching equations, only \(q-1\) lost weak
directions, and conclude that one unit has been saved.

That count is inconsistent: writing \(q\) equations requires a common
target value, and the analytic or weak-special cost of that target has not
yet been charged.

## 2. Intrinsic equality: one fewer equation

Without introducing a common-value coordinate, condition (1.1) is imposed
by at most \(q-1\) independent equations

\[
 \nu_i-\nu_1=0\qquad(2\leq i\leq q).                 \tag{2.1}
\]

Restriction to \(D\) splits at least those \(q-1\) difference directions,
so

\[
 a\leq q-1,qquad w\geq q-1.                         \tag{2.2}
\]

The net coupling is therefore

\[
 \boxed{\kappa=a-r-w\leq-r.}                        \tag{2.3}
\]

The surviving diagonal center does not help: the algebraic equation count
decreases by exactly the same unit.

## 3. A free common coordinate: one more analytic cost

Introduce an auxiliary scalar or section coordinate \(\sigma\), and impose

\[
 \nu_i=\sigma\qquad(1\leq i\leq q).                 \tag{3.1}
\]

There can now be \(q\) independent ambient algebraic equations.  But the
ambient analytic space has gained the free \(\sigma\)-coordinate.  On the
common-value locus, \(D\) costs \(r\) dimensions and \(\sigma\) must be set
to the common value, costing one more.  Hence

\[
 a\leq q,qquad r_{\rm total}\geq r+1,qquad
 w\geq q-1.                                           \tag{3.2}
\]

Again

\[
 \boxed{\kappa\leq q-(r+1)-(q-1)=-r.}               \tag{3.3}
\]

Thus an extra common coordinate cannot be counted algebraically without
also being counted analytically.

## 4. A fixed or old common section: one more weak-orbit loss

Suppose instead that \(\sigma\) is fixed, algebraic, or belongs to the old
excess direction, so no free analytic coordinate is added.  Matching every
\(\nu_i\) to this old section removes all \(q\) new normal directions in
the quotient weak orbit, not only the \(q-1\) anti-diagonal directions:

\[
 a\leq q,qquad w\geq q.                              \tag{4.1}
\]

Therefore

\[
 \boxed{\kappa\leq q-r-q=-r.}                       \tag{4.2}
\]

This includes algebraic Kummer-unit restoration: Note 2095 gives the
stronger exact cancellation on the exponential graph.

## 5. Corrected threshold

The three exhaustive bookkeeping choices are

\[
\begin{array}{c|c|c|c|c}
\text{common value treatment}&a&r_{\rm total}&w&\kappa\\ \hline
\text{intrinsic pairwise equality}&q-1&r&q-1&-r\\
\text{free auxiliary }\sigma&q&r+1&q-1&-r\\
\text{fixed/old }\sigma&q&r&q&-r.
\end{array}                                            \tag{5.1}
\]

So a common nonzero value is no better than a common zero for producing
positive net defect.  On a divisor it starts at \(\kappa\leq-1\).  Even
under the optimistic assumption that external equations add algebraic
codimension without further analytic or weak-special cost, at least two
independent external returns are still required to reach \(\kappa=1\).

This restores Note 2100's threshold and removes the proposed APR shortcut.
The surviving target remains AGPR from Note 2107: two genuinely auxiliary
returns, or another mechanism which changes the algebraic/analytic/weak
orbit ledger rather than merely preserving a diagonal center.

## 6. Verification

Run

```text
python tools/check-note2108-common-value-ledger.py
```


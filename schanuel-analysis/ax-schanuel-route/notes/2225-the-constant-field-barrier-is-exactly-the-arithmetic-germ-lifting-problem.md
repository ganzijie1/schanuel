# Note 2225. The constant-field barrier is exactly the arithmetic germ-lifting problem

## 1. Why differential Ax--Schanuel does not see a fixed logarithm

Let \((F,\partial)\) be a differential field with constant field \(C\).
The exponential Ax--Schanuel inequality applies to tuples satisfying

\[
 \partial y_i=y_i\partial x_i
\]

and measures the differential/Jacobian rank of \(x\).  A fixed complex
tuple

\[
 x_i=a_i=\log\alpha_i,qquad y_i=\alpha_i
\]

lies in the constant field: \(\partial a_i=partialalpha_i=0\).  Its
Jacobian rank is zero, and the relevant independence modulo constants is
empty because every \(a_i\in C\).  The functional inequality therefore
does not imply an arithmetic transcendence-degree inequality for this
point.

Treating the same constants as formal nonconstants changes the problem:
one must construct a differential specialization back to the given
complex point while preserving the alleged polynomial relation.  That is
precisely AGL, not a consequence of Ax--Schanuel.

## 2. Geometric dimension audit

Let \(P\in\overline{\mathbf Q}[X_1,\ldots,X_n]\) be a hypothetical
relation at \(a\), and consider

\[
 V=\{P(x)=0\}\times\mathbf G_m^n
 \subset\mathbf G_a^n\times\mathbf G_m^n.            \tag{2.1}
\]

Near a smooth point of \(P=0\), the intersection with the exponential
graph contains the germ

\[
 x\longmapsto(x,e^x),qquad P(x)=0,                  \tag{2.2}
\]

of dimension \(n-1\).  But

\[
 \dim V=(n-1)+n=2n-1,                               \tag{2.3}
\]

which is exactly the generic Ax--Schanuel lower bound
\(n+(n-1)=2n-1\).  There is no defect and no exceptional intersection.

Adding the equations \(y_i=\alpha_i\) reduces (2.2) to the isolated point
\((a,\alpha)\).  Ax--Schanuel's positive-dimensional conclusion no longer
applies.  Thus the two obvious varieties give respectively an equality
case and a zero-dimensional case, neither a contradiction.

## 3. What AGL must add

To obtain an Ax--Schanuel contradiction from the arithmetic point, one
needs a germ \(U\) through \((a,\alpha)\) such that

1. \(U\subset\Gamma_{\exp}\);
2. \(P(x)=0\) on \(U\);
3. the multiplicative coordinates of \(U\) satisfy at least one further
   algebraic constraint beyond the unconstrained \(\mathbf G_m^n\);
4. \(U\) is not contained in the weakly special locus predicted by a
   rational linear relation among the \(x_i\).

The third item creates the dimension defect.  It is exactly what is not
provided by a single algebraic value \(e^a=\alpha\).

Equivalently, AGL must turn arithmetic specialization at one point into
an algebraic constraint persisting along a germ.  For logarithms of
algebraic numbers this statement already implies their Schanuel
transcendence-degree bound, so it cannot be treated as a routine
specialization lemma.

## 4. Relation to period conjectures

The same gap appears in period language.  Algebraic logarithms are
periods of extensions of \(\mathbf G_m\), or of 1-motives.  Linear
independence is controlled by the analytic subgroup theorem, but the
required algebraic independence is a Grothendieck-period-type statement.
Invoking such a period conjecture would make the route conditional; it
would not prove Schanuel unconditionally.

Thus the remaining choices are honest and narrow:

* prove a genuinely new arithmetic germ-lifting theorem;
* find an algebraicity-preserving coupled determinant (APCI) that supplies
  the extra persistent constraint; or
* state a conditional result from an appropriate period/specialization
  conjecture.

## 5. Verification

Run

```text
python tools/check-note2225-ax-schanuel-dimension-audit.py
```

The checker verifies the dimension equalities and codimension changes for
the varieties in Section 2.


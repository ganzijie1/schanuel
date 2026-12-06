# The theta amplifier still needs a universal circuit interface

## 1. Two valid reductions that are not yet the same object

Let \(a=(a_1,\ldots,a_n)\) be a minimal Schanuel counterexample and

\[
 p=(a,e^a),\qquad
 W=\operatorname{Zcl}_{\overline{\mathbb Q}}(p).
\]

Note 408 proves

\[
 \dim W=n-1
\]

and that every rank-\((n-1)\) exponential-group quotient is generically
finite on \(W\).  This is the **defect-one circuit model**.  It retains the
minimal defect and gives finite algebraic branch packets, but it does not give
a numerical simple-zero presentation at the selected complex point.

Independently, Notes 1, 2, and 8 use exponential algebraic closure and
Khovanskii compression to replace a negative-defect point by a simple zero of
a square exponential-polynomial system over \(\mathbb Q\).  This is the
**numerical simple-zero model**.  It supplies integral differential jets, but
may add variables and guarantees only

\[
 \delta(c)\le-1,
\]

not defect exactly one or a circuit finite cover attached to the original
\(W\).

These constructions cannot currently be substituted for each other.

## 2. The strongest unconditional local normal form on the circuit side

### THEOREM 2.1 (fixed-degree etale circuit chart)

There is a \(\overline{\mathbb Q}\)-linear projection

\[
 \pi:W\longrightarrow\mathbb A^{n-1}
\]

and a nonempty \(\overline{\mathbb Q}\)-open subset \(W^\circ\subset W\)
containing \(p\) such that

1. \(W\) is smooth at \(p\);
2. \(\pi|_{W^\circ}\) is etale at \(p\);
3. after shrinking the target, \(\pi|_{W^\circ}\) is finite of a degree
   depending only on \(W\); and
4. every coordinate \(x_i,y_i\) on \(G_n\), restricted to \(W\), is algebraic
   over
   \(\overline{\mathbb Q}(t_1,\ldots,t_{n-1})\), where
   \(t_j\) are the projection coordinates.

### Proof

The point \(p\) is the \(\overline{\mathbb Q}\)-generic point of the
irreducible variety \(W\): evaluation at \(p\) embeds
\(\overline{\mathbb Q}(W)\) into \(\mathbb C\).  The singular locus is a
proper \(\overline{\mathbb Q}\)-closed subset, so it cannot contain \(p\).

Choose a generic \(\overline{\mathbb Q}\)-linear projection of the ambient
affine chart to dimension \(n-1\).  Noether normalization makes it generically
finite.  The determinant of its differential on the smooth tangent bundle of
\(W\) is a nonzero rational function for a generic choice.  Its nonvanishing
locus is a nonempty \(\overline{\mathbb Q}\)-open set; genericity of \(p\)
puts \(p\) in this locus.  Zariski's main theorem, followed by shrinking the
base, makes the quasi-finite morphism finite.  The last assertion is the
corresponding finite extension of function fields. \(\square\)

Let \(t_b=\pi(p)\).  On the selected analytic sheet near \(t_b\), write the
algebraic coordinate branches as

\[
 x_i=x_i(t),\qquad y_i=y_i(t).
\]

Then the exponential intersection is cut out analytically by

\[
 f_i(t)=y_i(t)-\exp(x_i(t)),\qquad 1\le i\le n.          \tag{2.1}
\]

The common zero \(t_b\) is isolated by Note 1.  The cover degree and the
number of other algebraic sheets are independent of every future
interpolation order.

## 3. What this normal form does not provide

For arbitrary equations, isolation would not imply that some
\((n-1)\)-subset has nonsingular Jacobian.  The logarithmic residual forms
here are closed.  Note 430 proves that genericity of \(p\), Frobenius
integrability, and isolation force their rank to be \(n-1\).  Thus the
selected circuit intersection is simple and has a canonical cofactor line
over \(\overline{\mathbb Q}(W)\).

Nevertheless,

\[
 t_b\in\mathbb C^{n-1}
\]

is transcendental in general.  Therefore neither the etale algebraic chart
nor the fixed branch degree produces algebraic interpolation centers
approaching the selected exponential sheet.

The remaining gate is arithmetic specialization: approximate that sheet at
algebraic base points with a product-formula height smaller than its analytic
collision saving.

Ax--Schanuel rules out a positive-dimensional common zero germ but proves
no such quantitative specialization theorem.

## 4. Why the current theta determinant is not yet universal

Notes 417--425 use the special relation

\[
 \mathscr H=dAC-a
\]

coming from the hypothetical rationality of
\(\log2\log3\).  The Laurent diamond, the commuting fields, and the exact
rational target cancellation use the special identities

\[
 AC=a/d,\qquad \lambda=-1/2.
\]

An arbitrary circuit \(W\) has algebraic branch equations over
\(\overline{\mathbb Q}(t)\), not this quadratic Kummer divisor.  Appending
the theta block as an independent auxiliary factor does not by itself prove
that its Smith gain lies on the same saturated determinant line as the
selected branch residual.

Consequently, proving \(\log2\log3\notin\mathbb Q\) by the current block would
be genuine progress but would not prove Schanuel without an additional
universal carrier theorem.

## 5. Exact universal interface needed by the Ax route

### TARGET 5.1 (universal circuit amplifier)

For every defect-one rotund circuit \((W,p)\) as above, construct filtered
rational section spaces \(\mathcal A_m\) on one fixed finite circuit chart
such that:

1. **complete selected-sheet jets:** the restrictions of
   \(\mathcal A_m\) generate the full divided-power jet quotient required by
   the isolated intersection (2.1);
2. **Ax nonvanishing:** if the associated determinants vanish for
   unbounded \(m\), their compatible initial forms produce a
   positive-dimensional formal exponential intersection, hence a rational
   Ax--Schanuel exception;
3. **same-line finite gain:** after source Pluecker saturation, a theta,
   Kummer, spectral, or other carrier contributes a positive secondary
   adelic slope on the determinant line of these exact sections;
4. **fixed-sheet specialization:** the norm over the fixed algebraic circuit
   cover is nonzero at algebraic base points while retaining the selected
   sheet's full collision order; and
5. **strict metric inequality:** the finite-place gain exceeds the joint
   archimedean and specialization costs.

### REDUCTION 5.2

Target 5.1 for every minimal defect-one circuit implies Schanuel's
conjecture.

### Proof

Assume a minimal counterexample.  Notes 1 and 408 give its defect-one circuit
\((W,p)\) and an isolated exponential intersection with no homogeneous
rational exception.  Apply Target 5.1.  The strict product-formula inequality
forces the specialized nonzero determinant to vanish.  Repeating for
unbounded \(m\), clause 2 yields a positive-dimensional formal exponential
intersection.  Artin approximation/algebraization in clause 2 then gives a
positive-dimensional analytic component through \(p\).  Ax--Schanuel and
proper-rank rotundity force a homogeneous rational relation among the
coordinates of \(a\), contradicting their minimal independent choice.
\(\square\)

The reference to algebraization in the proof is part of clause 2, not an
already established theorem for the current determinant sequence.

## 6. Placement of the moving theta work

Notes 423--425 establish useful pieces of clause 3 for the special Kummer
model:

1. p-depletion is not a free local change on the old determinant line;
2. a moving weight window removes the finite-depth oldform correction once a
   common integral lattice is available;
3. the global factor \(2^k-1\) gives an all-branch modular-form-valued Mazur
   measure and restores the formal Kummer coefficient four; and
4. exact shifted blocks through size ten show no retained-valuation deficit.

They do not yet establish clauses 1, 3, or 4 for an arbitrary circuit.  The
next mathematically aligned task is therefore not merely a sharper theta
constant: it is a base-change theorem placing the restored primitive theta
block on the determinant line of the general etale circuit chart, or a proof
that no such universal base change can have positive slope.

Note 428 proves that an independent external tensor-product carrier is always
product-formula neutral.  Thus the required base change must be a genuinely
nonseparable coupling to the selected-sheet residual filtration.

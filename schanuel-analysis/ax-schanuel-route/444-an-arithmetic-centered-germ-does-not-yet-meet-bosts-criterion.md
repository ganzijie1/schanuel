# An arithmetic centered germ does not yet meet Bost's criterion

## Status

`THEOREM` for the centered formal germ.  `BARRIER` for direct use of the
Bost--Gasbarri--Herblot algebraization machinery.  `TARGET` for the
relative two-center slope statement that would be needed.

## 1. Descent of the quadratic germ to an algebraic center

Let \(z\in U(\overline{\mathbb Q})\) be a good algebraic specialization
of the circuit locus and let \(c_0=c(z)\).  In the completed local ring at
\(z\), define

\[
 \phi_z=\sum_i c_{0,i}
 \left(\log\frac{y_i}{y_i(z)}-(x_i-x_i(z))\right).
\]

The formal logarithm has rational coefficients, so \(\phi_z\) is defined
over a number field.  Moreover

\[
 d\phi_z=\sum_i c_{0,i}\omega_i|_W,
 \qquad \omega_i=dy_i/y_i-dx_i.
\]

Because \(c_0\) spans the cotangent kernel at \(z\), one has
\(d\phi_z(z)=0\), hence \(\phi_z\in\mathfrak m_z^2\).  Differentiating
the identity \(c(w)\cdot dh(w)=0\) at \(z\) gives

\[
 dc(v)\cdot dh(w)+c_0\cdot d^2h(v,w)=0.
\]

Thus

\[
 \operatorname{Hess}_z(\phi_z)=-,dc\cdot dh=-B,
\]

and Note 440 supplies a direction in which this quadratic form is
nonzero.  This removes the purely local objection that the quadratic
carrier exists only at a transcendental center.

## 2. Bost's theorem and the failed hypotheses

Bost's algebraic-leaf criterion starts with a smooth algebraic variety
over a number field, a rational algebraic base point, and an involutive
algebraic subbundle.  Stability under the \(p\)-th-power operation at
almost all finite places improves the local radius loss from the
critical scale \(\log p/(p-1)\) to a summable scale comparable with
\(\log p/p^2\).  A Liouville complex leaf then yields algebraicity.

The centered \(\phi_z\) fixes the algebraic-point condition, but not the
finite-place condition.  The logarithmic/exponential flow is maximally
non-\(p\)-closed in the relevant quotient: its \(p\)-curvature restores
the missing defect direction.  The ordinary exponential radius has loss
of order \(\log p/(p-1)\), whose prime sum diverges.  This is the same
factorial cost already exposed by Note 443.

There is also a center mismatch.  At \(z\), one has a number-field formal
evaluation lattice but not the exact selected exponential collision.  At
the selected point \(p=(c,e^c)\), one has \(Q(p)=dQ(p)=0\) and analytic
contraction but no number-field base point or arithmetic evaluation map.

Gasbarri's LG-germs and Herblot's algebraization criteria relax parts of
the growth language, but still require formal germs at closed algebraic
points with uniform arithmetic coefficient control.  Their conclusions
are algebraization or dimension bounds, not a Liouville lower bound for
evaluation at a transcendental second center.

## 3. Slope language does not remove the determinant problem

The relevant Bost filtration would be

\[
 E_D^i=\{s\in H^0(X,L^D):\operatorname{ord}_{\widehat V}(s)\ge i\},
\]

with evaluation maps

\[
 \phi_D^i:E_D^i/E_D^{i+1}
 \longrightarrow
 \operatorname{Sym}^i(T_P^\vee\widehat V)\otimes L_P^D.
\]

When these maps live on number-field lattices, the slope inequality is a
coordinate-free interpolation determinant: it aggregates finite Smith
indices and archimedean operator norms.  In the present problem the
arithmetic filtration and the selected-sheet collision occur at
different centers, so this reformulation does not supply the absent
product-formula lower bound.

## 4. Exact missing theorem

`TARGET.` A two-center relative slope inequality should permit an
algebraic center to define the adelic source lattice while a second,
transcendental point on the same analytic leaf supplies high-order
contraction, and should give a Liouville lower bound for the latter
evaluation.  It must also retain the nonseparable second-fundamental-form
symbols of Note 442.

No theorem of Bost, Bost--Chambert-Loir, Gasbarri, or Herblot currently
provides this.  Proving it would amount to the missing product-formula
substitute over a finitely generated evaluation field, rather than a
routine application of formal-leaf algebraization.


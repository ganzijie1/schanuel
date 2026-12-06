# Each fixed Pluecker coordinate is a single torus character

## 1. Weight purity survives the exterior power

Let

\[
 A=K[x_1,\ldots,x_n,y_1^{\pm1},\ldots,y_n^{\pm1}]
\]

and let `V` be a finite monomial space closed under lowering the additive
exponents.  The torus grading is

\[
                         V=\bigoplus_{b\in\mathbb Z^n}V_b,
 \qquad V_b=K[x]y^b\cap V.                              \tag{1.1}
\]

Translation by `(z,u) in G_a^n times G_m^n` preserves each `V_b` and acts
there as

\[
                         \rho(z,u)|_{V_b}=u^b\tau_z.     \tag{1.2}
\]

Fix a target monomial wedge

\[
 M=m_1\wedge\cdots\wedge m_N,
 \qquad m_j=x^{a_j}y^{b_j},\qquad \beta_M=\sum_jb_j,     \tag{1.3}
\]

and let `lambda_M` extract its Pluecker coordinate.  For every
`w in wedge^N V`, projection to total torus weight gives

\[
 \boxed{
 \langle\lambda_M,(\wedge^N\rho(z,u))w\rangle
          =u^{\beta_M}Q_M(z),\qquad Q_M\in K[z].}        \tag{1.4}
\]

Indeed `lambda_M` kills every total-weight component except `beta_M`, and
the torus acts by the single character `u^(beta_M)` on that component.
The additive action is unipotent polynomial translation, producing
`Q_M(z)`.

Thus a fixed Pluecker coordinate is never a sum of several exponential
frequencies.  Such a sum appears only after aggregating coordinates of
different total torus weights.

## 2. Balancing removes all spectral resultants

Twist (1.4) by the inverse target character:

\[
 u^{-\beta_M}
 \langle\lambda_M,(\wedge^N\rho(z,u))w\rangle=Q_M(z).   \tag{2.1}
\]

Along the exponential leaf `u_i=e^(z_i)`, the unbalanced coordinate is
`e^(<beta_M,z>)Q_M(z)`, a **single** polynomial-exponential block.  The
balanced coordinate is just the polynomial `Q_M`.

Consequently the cross-frequency resultant of Notes 1398 and 1401 is not
charged when the Ferrers construction selects one fixed adjacent exterior
coordinate.  If `z=tv` and `Q_M(tv)` has degree `r`, its top coefficient is
recovered from the `r`-th derivative with only the factor `r!`; no
confluent Vandermonde is involved.

This is the precise representation-theoretic reason that the relative
bordered route can be cheaper than closing the whole source under
translation.

## 3. Leading and adjacent coordinates

For the leading pivot wedge of Note 1397, triangularity makes `Q_M` the
nonzero constant primitive leading minor.  For an adjacent Ferrers wedge,
`Q_M` is generally a nonconstant polynomial.  Its first or top nonzero
coefficient is the natural bordered remainder.

The improvement is real but limited:

1. weight purity removes the cross-node resultant completely;
2. it does not prove that the chosen adjacent `Q_M` is nonzero;
3. it does not control the factorial/height of its first nonzero
   coefficient;
4. one coordinate still does not make the spatial zero ideal primary, as
   Note 1399 shows.

The next exact target is therefore a **complete pure-weight Ferrers
border**: enough adjacent coordinates to cover every minimal border
monomial, each treated in its own character line, with a primitive
triangular transition.  Note 1399 would then convert the full initial
border into local isolation, while Note 1400 would stabilize its local
intersection number under a quantitative boundary estimate.

## 4. Relation to singularity theory

Singularity theory and the torus grading now have disjoint jobs:

* the grading makes each exterior remainder arithmetically sparse;
* the full Ferrers initial ideal makes the common zero isolated;
* polar/local-algebra methods bound and propagate the resulting
  multiplicity;
* a separate analytic boundary lower bound supplies a usable isolation
  radius.

This avoids asking Milnor or polar invariants to create an arithmetic
splitting they do not contain.

## 5. Verification

`tools/check-pure-weight-pluecker-coordinate.py` expands a mixed-weight
two-plane under translation and checks every nonzero target Pluecker
coordinate: division by its target character removes all dependence on the
torus parameter.  It also verifies that the leading coordinate balances to
one while adjacent coordinates become ordinary polynomials in `z`.

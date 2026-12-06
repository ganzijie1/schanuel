# Note 2003. Degree escape excludes the ACCC family off the pure-log branch

## 1. Scope and verdict

Let (k) be algebraically closed of characteristic zero and put

\[
 G=\mathbf G_a^n\times\mathbf G_m^n,
 \qquad [m](x,y)=(mx,y^m).                             \tag{1.1}
\]

For an irreducible (d)-fold (V\subset G), let

\[
 t=\dim\overline{\pi_T(V)},\qquad
 s=\dim\operatorname {Stab}_T(V),\qquad \kappa=t-s.  \tag{1.2}
\]

In the fixed product compactification

\[
 X=(\mathbf P^1)^n_X\times(\mathbf P^1)^n_Y,          \tag{1.3}
\]

the exact conclusion is

\[
 \boxed{\deg_X([m]V)=\Theta(m^{t-s}).}                \tag{1.4}
\]

Consequently, if \(t>s\), the images \([m]V\) cannot occur for infinitely
many unbounded (m) as top-dimensional components of fibres of one fixed
finite-type projective family.  This directly excludes Note 1996's ACCC
existence target on the positive-growth branch.

When \(t=s\), degree growth alone does not exclude ACCC, but the toric
projection is a proper algebraic coset.  At a generic exponential point
this already gives ACE.  In the minimal defect-one Schanuel setting,
lower-arity Schanuel further reduces this zero-growth case to the pure-log
variety \(B\times\{\beta\}\).  Thus **on the no-ACE branch ACCC is
impossible in every case**; the pure-log residue occurs only after the
desired character exit has already appeared.

## 2. Exact multidegree formula

Let

\[
 H_A=\sum_iH_{X_i},\qquad H_T=\sum_iH_{Y_i},
\]

and define

\[
 \delta_j(V)=[\overline V]\cdot H_A^{d-j}H_T^j,
 \qquad 0\le j\le d.                                  \tag{2.1}
\]

The map (1.1) extends to a finite morphism of (X) and satisfies

\[
 [m]^*H_A=H_A,\qquad [m]^*H_T=mH_T.                   \tag{2.2}
\]

Write (S=\operatorname {Stab}_T(V)), (S^0\) for its identity
component, and \(\Phi=S/S^0\).  If (e_m\) is the generic degree of
([m]:V\to[m]V), then

\[
 \boxed{
 e_m=|S\cap\mu_m^n|=m^s|\Phi[m]|,
 \qquad e_m\delta_j([m]V)=m^j\delta_j(V).}            \tag{2.3}
\]

Indeed, two generic points have the same image precisely when their toric
coordinates differ by an element of \(\mu_m^n\) stabilizing (V).  All
other torsion translates meet (V) properly and are avoided generically.
The second identity is the projection formula applied to (2.2).

The numerical dimension theorem gives

\[
 \max\{j:\delta_j(V)>0\}=t.                           \tag{2.4}
\]

Moreover \(\delta_j(V)=0\) for (j<s): an (S^0)-orbit of dimension
(s) lies in every generic additive fibre, so the additive image has
dimension at most (d-s).  Hence the Segre degree is the exact expression

\[
 \boxed{
 \deg_X([m]V)=
 {1\over m^s|\Phi[m]|}
 \sum_{j=s}^{t}{d\choose j}m^j\delta_j(V).}           \tag{2.5}
\]

Since (1\le|\Phi[m]|\le|\Phi|), the positive leading coefficient
\(\delta_t(V)) gives constants (c_V,C_V>0) such that

\[
 c_Vm^{t-s}\le\deg_X([m]V)\le C_Vm^{t-s}
 \qquad(m\ge1).                                       \tag{2.6}
\]

This includes finite stabilizers: they contribute only the bounded periodic
factor \(|\Phi[m]|\), not a change of growth exponent.

## 3. A fixed finite-type family has bounded fibre degree

Let (C) be a finite-type (k)-curve and

\[
 \mathcal Z\subset C\times G                              \tag{3.1}
\]

be closed, with every fibre of dimension at most (d).  Take its closure
\(\overline{\mathcal Z}\subset C\times X\).  The projective morphism

\[
 \overline{\mathcal Z}\longrightarrow C
\]

has a finite flattening stratification.  On each stratum the fibre Hilbert
polynomial is constant; there are finitely many strata.  Therefore a single
constant (D_{\mathcal Z}) bounds the sum of the degrees of all
(d)-dimensional components of every fibre.

If \([m]V\subseteq\mathcal Z_c\), then \([m]V\) has the maximum permitted
dimension (d), hence its projective closure is a top-dimensional component
of the corresponding projective fibre.  Thus

\[
 \deg_X([m]V)\le D_{\mathcal Z}.                       \tag{3.2}
\]

Combining (2.6) and (3.2) proves:

> **Finite-type ACCC obstruction.**  If one fixed family (3.1), with fibre
> dimension at most (d), contains \([m]V\) in its fibres for an unbounded
> set of positive integers (m), then (t=s).

No assumption that the parameter points (c_m) are distinct is needed.  If
one fibre repeats, it has only finitely many top-dimensional components and
the same degree bound applies.

## 4. Zero growth and the defect-one specialization

The equality (t=s) is rigid.  The irreducible toric projection has the
same dimension as its connected stabilizer, so it is one coset (wS^0).
The generic additive fibre already contains an (s)-dimensional (S^0)
orbit.  Dimension comparison gives

\[
 V=B\times wS^0.                                      \tag{4.1}
\]

Now assume (d=n-1), (V) is the minimal defect-one branch, and
lower-arity Schanuel is available as in the minimal-counterexample
induction.  Put (c=n-s).  The (c) characters annihilating (S^0) give
(c) rationally independent logarithmic forms, but (4.1) gives

\[
 \operatorname {trdeg}B=n-1-s=c-1.                   \tag{4.2}
\]

If (s>0), then (c<n), contradicting lower-arity Schanuel.  Hence

\[
 s=t=0,\qquad V=B\times\{\beta\},
 \quad\beta\in(\overline{\mathbf Q}^{*})^n.          \tag{4.3}
\]

Already before this stronger reduction, \(t=s\le d=n-1<n\) makes
\(S^0\) a proper subtorus.  Choose
\(0\ne u\in(S^0)^\perp\cap\mathbf Z^n\).  Since the coset \(wS^0\) is
defined over \(\overline{\mathbf Q}\), its character value is algebraic,
and at \(P=(a,e^a)\) one has

\[
                         e^{u\cdot a}=w^u
                         \in\overline{\mathbf Q}^{*}. \tag{4.4}
\]

This is ACE.  Consequently the bounded-degree case is not a remaining
no-ACE compression problem.  In the pure-log refinement (4.3), every
coordinate character is already algebraic.

## 5. Exact examples

For the curve

\[
 V_q:\quad x=y^q\subset\mathbf G_a\times\mathbf G_m,
\]

the vertical stabilizer is \(\mu_q\), so (s=0,t=1) and
(e_m=\gcd(m,q)).  The image is parametrized by

\[
 X=my^q,\qquad Y=y^m,
\]

and has mixed degrees

\[
 \delta_0([m]V_q)={q\over\gcd(m,q)},\qquad
 \delta_1([m]V_q)={m\over\gcd(m,q)}.                 \tag{5.1}
\]

Thus finite stabilizer collisions divide the exact degree but leave linear
growth.  By contrast,

\[
 V=\mathbf G_a\times\mathbf G_m
\]

has (s=t=1), generic degree (e_m=m), and ([m]V=V); its projective
degree is constant.  These examples separate finite collision factors from
the connected-stabilizer exponent.

## 6. Correction to the geometric frontier

The implication called ACCC in Note 1996 remains valid: if such a family
exists, its total image has dimension at most \(n\), and the integer-orbit
closure argument yields G4.  What fails is treating existence of that family
as an unexcluded target for arbitrary defect-one \(V\).  Equations
(2.6)--(3.2) exclude it on the positive-growth branch, while Section 4
gives ACE on the zero-growth branch.  Hence ACCC cannot serve as a route
from no ACE to G4.

Run

    python tools/check-note2003-degree-escape-ACCC.py

for exact finite-stabilizer and connected-stabilizer examples.

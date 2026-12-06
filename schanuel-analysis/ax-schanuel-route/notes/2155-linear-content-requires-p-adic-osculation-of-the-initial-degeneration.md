# Note 2155. Linear content requires p-adic osculation of the initial degeneration

## 1. Leading units after tropical scaling

Fix a prime \(p\).  Suppose
\[
R_{i,N}=p^{-M_Ne_i}u_{i,N},qquad
u_{i,N}\in\mathbf Z_p^\times,                         \tag{1.1}
\]
up to factors of valuation \(O(\log M_N)\), which can be separated from
the linear scale.  Let
\[
h=h_A(e)=\max_{\alpha\in A}e\cdot\alpha,qquad
P_e=\operatorname{in}_e(P)
=\sum_{e\cdot\alpha=h}f_\alpha X^\alpha.             \tag{1.2}
\]
Then
\[
\boxed{
p^{M_Nh}P(R_N)
=P_e(u_N)+p^{M_N\delta}G_N}                           \tag{1.3}
\]
after bounded/logarithmic normalization, where
\[
\delta=h-max_{e\cdot\alpha<h}e\cdot\alpha>0         \tag{1.4}
\]
and \(G_N\) is \(p\)-adically bounded.

## 2. Residue obstruction

Reducing (1.3) modulo \(p\) gives
\[
\boxed{
p^{M_Nh}P(R_N)\equiv P_e(\bar u_N)\pmod p.}           \tag{2.1}
\]
Therefore:

1. if \(P_e(\bar u_N)\ne0\), no extra \(p\)-content is present;
2. tropical balance \(|F_e|\ge2\) is only a necessary combinatorial
   condition;
3. even the first extra valuation layer requires the residue point
   \(\bar u_N\) to lie on the initial degeneration \(V(P_e)\).

More generally, for any \(0<\kappa<\delta\), (1.3) gives
\[
v_p\bigl(p^{M_Nh}P(R_N)\bigr)\ge\kappa M_N
\quad\Longleftrightarrow\quad
v_p(P_e(u_N))\ge\kappa M_N                            \tag{2.2}
\]
for all sufficiently large \(N\).  Thus a linear content gain is exactly
exponential \(p\)-adic osculation of the unit sequence with the initial
degeneration.

## 3. Exceptional-intersection interpretation

The pair
\[
(e,\bar u_N)                                           \tag{3.1}
\]
is a point of the initial degeneration over the residue field only in the
balanced case.  Linear gain strengthens this to a high-order arc in the
formal neighborhood of \(V(P_e)\).

For Cayley truncations, the units \(u_N\) are built from powers of fixed
algebraic residues and odd-lcm quotients.  Hence repeated linear gain at a
prime would produce a structured power-orbit arc with high contact with an
initial form of \(P\).  This is the exact finite-place exceptional
intersection that should be paired with Ax--Schanuel at the archimedean
place.

## 4. The adelic descent target

The desired next theorem can now be stated without ambiguity.

**Initial-degeneration descent (IDD).**  If a primitive minimal relation
\(P\) admits, along one infinite scale sequence, the linear osculation
(2.2) at every denominator place needed to cancel the Cayley height, while
the same packet has the archimedean Ferrers contact forced by \(P(L)=0\),
then an initial form \(P_e\) has a nontrivial toric factor.  That factor
either:

1. yields a multiplicative relation among the algebraic bases; or
2. produces a polynomial logarithmic relation of smaller arity/support,
   contradicting the chosen minimal counterexample.

If IDD holds, the unbalanced/residue-nonzero cases are already excluded by
Notes 2154--2155, and the balanced case descends.  This is a genuine
Ax--Schanuel/exceptional-intersection closure pattern.

IDD is not proved here.  Equation (1.3) and criterion (2.2) identify its
exact local hypothesis.

Run `python tools/check-note2155-initial-degeneration-osculation.py`.


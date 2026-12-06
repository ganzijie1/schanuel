# Note 2088. A genus-two path torsor supplies the correct second center, but not yet the marked exponential incidence

## 1. The weight constraint

Note 2087 requires a real biextension with weights

\[
 0,\ -1,\ -2.
\]

This rules out a tempting shortcut. The dilogarithm variation on
\(\mathbf P^1\setminus\{0,1,\infty\}\) has an algebraic mixed-Tate
realization and nonabelian upper-triangular monodromy, but its three Tate
weights are

\[
 0,\ -2,\ -4.
\]

It is therefore a higher mixed-Tate extension, not directly a
biextension of the type used in Hain's 2026 theorem. Dividing all weights
by two is not an operation in the category of mixed Hodge structures.

The correct direct source is a curve whose \(H_1\) has weight \(-1\).

## 2. The genus-two two-step path torsor

Let \(C\) be a smooth projective curve of genus \(2\), and let

\[
 H=H_1(C,\mathbf Q)
 =\langle a_1,b_1,a_2,b_2\rangle.
\]

The weight \(-2\) part of the Lie algebra of the two-step unipotent
completion of \(\pi_1(C)\) is

\[
 \operatorname{Gr}_{-2}^W\mathfrak p(C)
 \cong
 \frac{\Lambda^2H}
 {\left\langle
   \omega=a_1\wedge b_1+a_2\wedge b_2
  \right\rangle}.                                    \tag{2.1}
\]

The relation is the surface-group symplectic relation. Since
\(\dim\Lambda^2H=6\), the quotient in (2.1) has dimension \(5\).

Choose

\[
 Z_{\rm old}=[b_1\wedge b_2],\qquad
 Z_{\rm new}=[a_1\wedge a_2].                         \tag{2.2}
\]

The three vectors

\[
 \omega,\quad b_1\wedge b_2,\quad a_1\wedge a_2
\]

are linearly independent in \(\Lambda^2H\). Hence \(Z_{\rm old}\) and
\(Z_{\rm new}\) are independent in (2.1).

For the length-two path torsor

\[
 \mathbf Q\pi_1(C;p,q)/W_{-3},
\]

the commutator of the \(a_1\)- and \(a_2\)-monodromy directions has class

\[
 [a_1,a_2]=Z_{\rm new}\neq0.                          \tag{2.3}
\]

Quotienting the weight \(-2\) center by
\(\mathbf QZ_{\rm old}\) leaves \(Z_{\rm new}\) nonzero. Therefore the
quotient monodromy remains nonabelian.

This is the required two-level effect: the new central direction is forced
by a commutator and survives after the old central line is removed.

## 3. Hain's theorem applies to this model

The canonical variation with fiber

\[
 \mathbf R\pi_1(C;p,q)/W_{-3}
\]

is a real biextension with weights \(0,-1,-2\). Its weight \(-1\) part is
\(H_1(C,\mathbf R)\), and its weight \(-2\) part contains (2.1).

After quotienting by the constant Hodge substructure
\(\mathbf RZ_{\rm old}\), the monodromy is still nonabelian by (2.3).
Hain's theorem therefore implies that the quotient biextension is nonsplit
outside a nowhere-dense real-analytic subset of the moving-point curve.

Equivalently, the quotient period in the
\(\overline Z_{\rm new}\)-direction is nonzero for general \(q\in C\).

Unlike the dilogarithm toy model, no weight regrading is needed.

## 4. Conditional passage to the second excess conormal

Suppose a boundary construction attached to the minimal exponential locus
realizes:

1. \(Z_{\rm old}\) as a constant Hodge/Tate subvariation mapping to the old
   excess line \(L=\langle\eta\rangle\);
2. the quotient period of \(Z_{\rm new}\) as
   \([\theta_E]\in E/L\);
3. the target excess generator as in Note 2085.

At every marked parameter where the quotient path torsor is nonsplit,

\[
 [\theta_E]\neq0.
\]

Since \(c=(\lambda')^tq\neq0\),

\[
 \eta\wedge\eta'
 =c\,\eta\wedge\theta_E\neq0.                         \tag{4.1}
\]

The second excess conormal and the Frobenius contradiction follow.

## 5. What is algebraic and what is still missing

The pointed-curve path torsor is an admissible algebraic variation of mixed
Hodge structure. Thus the needed nonabelian object is genuinely geometric,
not merely a formal analytic connection.

It does not automatically define a correspondence of exponential graphs.
The remaining statement is:

> **Marked path-torsor boundary realization (MPTBR).** Construct an
> algebraic boundary incidence through the selected exponential point whose
> residual quotient identifies \(Z_{\rm old}\) with \(L\) and the
> \(Z_{\rm new}\)-period with \([\theta_E]\), while preserving the target
> excess conormal.

MPTBR has three obligations.

1. The old excess line must lift to the indicated constant Hodge
   subvariation.
2. The selected marked parameter must avoid the quotient splitting locus;
   generic nonsplitting alone does not settle a fixed point.
3. The period-to-conormal realization must occur only at the boundary
   marked incidence. An open non-Kummer exponential-graph correspondence
   is excluded by Note 2083.

The genus-two path torsor solves the weight and quotient-monodromy parts of
QRB. MPTBR remains the geometric bridge.

## 6. Relation with theta lifting

For a genus-two curve, \(H\) is the first homology of its Jacobian, and the
symplectic relation \(\omega\) is the polarization class. Therefore a
theta-boundary construction is useful precisely when its limiting
unipotent Lie algebra contains

\[
 [N_{a_1},N_{a_2}]
 =Z_{\rm new}
 \notin
 \mathbf QZ_{\rm old}+\mathbf Q\omega.                \tag{6.1}
\]

Repeating one nilpotent operator or adding multiplicity cannot satisfy
(6.1). A genuine multilevel theta lift must create two independent
vanishing-cycle directions whose commutator survives the polarization
relation and the old-line quotient.

The next geometric target is consequently

\[
 \boxed{\text{genus-two theta boundary}}
 \longrightarrow
 \boxed{\text{quotient path-torsor block (6.1)}}
 \longrightarrow
 \boxed{[\theta_E]\in E/L}.
\]

## Sources

* R. Hain, *Periods of Real Biextensions*,
  <https://arxiv.org/abs/2408.13997>, version dated 22 March 2026.
* C. Dupont and J. Fresán, *A construction of the polylogarithm motive*,
  <https://arxiv.org/abs/2305.00789>. The latter supplies the algebraic
  mixed-Tate dilogarithm model, but also makes its incompatible
  \(0,-2,-4\) weight grading explicit.


# Note 2098. Mixed Ax--Schanuel gives an exact net-coupling defect criterion

## 1. The theorem in the form needed here

Let an admissible graded-polarized integral variation of mixed Hodge
structures over a smooth complex quasi-projective variety (S) have period
domain (mathcal M).  Let

\[
 mathcal Z\subset
 S^{\rm an}\times_{\Gamma\backslash\mathcal M}\mathcal M
\]

be complex analytic and irreducible.  Gao--Klingler's mixed
Ax--Schanuel theorem states

\[
 \boxed{
 \dim\mathcal Z^{\rm Zar}-\dim\mathcal Z
 \geq
 \dim p_{\mathcal M}(\mathcal Z)^{\rm ws}.}          \tag{1.1}
\]

Here the Zariski closure is taken in
(S\times\mathcal M^\vee), and the right side is the dimension of the
smallest weak Mumford--Tate domain containing the period projection.
If (S') is the Zariski closure of the base projection and (N) is the
connected algebraic monodromy group over (S'), this weak domain is the

\[
 N(\mathbf R)^+\mathcal R_u(N)(\mathbf C)
\]

orbit of a lifted period point.

Define the Ax--Schanuel slack

\[
 \boxed{
 \delta(\mathcal Z)
 =\dim\mathcal Z^{\rm Zar}-\dim\mathcal Z
  -\dim p_{\mathcal M}(\mathcal Z)^{\rm ws}.}         \tag{1.2}
\]

The theorem is exactly the assertion (delta(\mathcal Z)\ge0).

## 2. Independent products are additive

Let (mathcal Z_K) be the Kummer/exponential factor and
(mathcal Z_B) an auxiliary biextension or normal-function factor.  Put

\[
 \mathcal Z_0=\mathcal Z_K\times\mathcal Z_B.        \tag{2.1}
\]

Assume the variations live on a product base and each factor varies only
in its own base coordinate.  The connected monodromy is then the product
(N_K\times N_B), and its orbit is the product of the two weak domains.
Also

\[
 \mathcal Z_0^{\rm Zar}
 =\mathcal Z_K^{\rm Zar}\times\mathcal Z_B^{\rm Zar}.
\]

All three dimensions add, so

\[
 \boxed{
 \delta(\mathcal Z_K\times\mathcal Z_B)
 =\delta(\mathcal Z_K)+\delta(\mathcal Z_B).}        \tag{2.2}
\]

Thus an independent auxiliary period can never turn a nonnegative slack
into an Ax--Schanuel violation.  It merely contributes its own nonnegative
slack.

## 3. The exact coupled ledger

Let (mathcal Z\) be an analytic irreducible coupled locus inside the
product.  Define

\[
\begin{aligned}
 a&=\operatorname{codim}
   (\mathcal Z^{\rm Zar},
    \mathcal Z_K^{\rm Zar}\times\mathcal Z_B^{\rm Zar}),\\
 r&=\operatorname{codim}_{\rm an}
   (\mathcal Z,\mathcal Z_K\times\mathcal Z_B),\\
 w&=\operatorname{codim}
   (p_{\mathcal M}(\mathcal Z)^{\rm ws},
    p_{\mathcal M_K}(\mathcal Z_K)^{\rm ws}
    \times p_{\mathcal M_B}(\mathcal Z_B)^{\rm ws}).
                                                               \tag{3.1}
\end{aligned}
\]

Subtracting the three dimensions gives the identity

\[
 \boxed{
 \delta(\mathcal Z)
 =\delta_K+\delta_B-a+r+w.}                           \tag{3.2}
\]

The intrinsic net coupling is therefore

\[
 \boxed{\kappa=a-r-w.}                               \tag{3.3}
\]

Mixed Ax--Schanuel contradicts the proposed coupled locus precisely when

\[
 \boxed{\kappa>\delta_K+\delta_B.}                   \tag{3.4}
\]

In the equality case (delta_K=delta_B=0), one uncharged algebraic
equation gives the desired one-unit contradiction if and only if

\[
 a=1,\qquad r=0,\qquad w=0.                          \tag{3.5}
\]

This is the exact meaning of the previously informal phrase
"defect-neutral coupling."

## 4. Why a marked auxiliary zero contributes exactly zero

Suppose the auxiliary relation is available only at one marked point
(b_0).  Then the usable analytic locus is

\[
 \mathcal Z=\mathcal Z_K\times\{b_0\}.               \tag{4.1}
\]

Write

\[
 z_B=\dim\mathcal Z_B,qquad
 d_B=\dim p_{\mathcal M_B}(\mathcal Z_B)^{\rm ws},qquad
 \delta_B=\dim\mathcal Z_B^{\rm Zar}-z_B-d_B.
\]

Relative to the full product,

\[
 a=z_B+d_B+\delta_B,qquad r=z_B,qquad w=d_B.       \tag{4.2}
\]

Hence

\[
 \kappa=a-r-w=\delta_B,
\]

and (3.2) reduces identically to

\[
 \boxed{\delta(\mathcal Z_K\times\{b_0\})=\delta_K.} \tag{4.3}
\]

The whole auxiliary contribution cancels.  A zero-value normal function at
one isolated point, by itself, gives no mixed Ax--Schanuel gain even when
its derivative is nonzero.

## 5. Other zero-gain constructions

### 5.1 Algebraic graph coupling

If the auxiliary base is made an algebraic function of the Kummer base,
the graph equations remove the same number of algebraic and analytic
dimensions.  Thus (a=r), while generically (w=0), and

\[
 \kappa=0.                                             \tag{5.1}
\]

### 5.2 Algebraic-unit Kummer restoration

The replacement

\[
 T=T_0+\log f,\qquad Z'=Zf
\]

is an algebraic change of Kummer coordinates on the enlarged graph.  It
neither creates an additional algebraic codimension nor preserves the
proposed residual; again (kappa=0).  This is the dimension-theoretic form
of Note 2095's exact differential cancellation.

### 5.3 A non-split extension alone

Nonsplitting of the VMHS does not imply positive net coupling.  If it
reduces the weak Mumford--Tate orbit by one dimension, then (w=1), which
uses up one algebraic equation in (3.3).  The algebraic incidence must save
more dimensions than are lost analytically or weak-specially.

## 6. The sharpened MBAS gate

The combined Kummer--biextension construction can close the route only if
it supplies an irreducible analytic locus (mathcal Z) satisfying:

1. **same-base admissibility:** it is the period graph of one admissible
   VMHS, not a relation imposed only after taking an independent product;
2. **full analytic propagation:** the coupling incidence contains the
   analytic germ without cutting its dimension, so (r=0);
3. **full residual monodromy:** the second Tate center survives in the
   connected monodromy orbit, so (w=0);
4. **one extra algebraic equation:** the marked exponential incidence cuts
   the ambient Zariski closure by (a=1);
5. **zero initial slack:** both factor graphs are equality cases, or more
   generally (a-r-w>\delta_K+\delta_B).

Under these conditions (3.2) gives (delta(\mathcal Z)=-1), contradicting
mixed Ax--Schanuel.

Condition 3 is where the quotient biextension of Notes 2087--2092 matters:
its second central commutator must survive modulo the old excess line.
Condition 4 is where Note 2085 matters: the conormal of the extra incidence
has the forced term

\[
 ((\lambda')^tq)\,\theta_E,qquad (\lambda')^tq\ne0. \tag{6.1}
\]

If ([\theta_E]\ne0) in (E/L), this conormal is independent of the old
one.  The local Frobenius rank drop is therefore the infinitesimal shadow
of (a=1,r=w=0).  What remains is not another positivity theorem: it is an
algebraicity/propagation theorem showing that this second conormal belongs
to a genuine codimension-one incidence along the same analytic period
germ.

## 7. Precise remaining statement

The next sufficient theorem can now be stated without ambiguity.

> **Residual algebraic propagation (RAP).**  On a same-base non-split
> Kummer--biextension VMHS through the selected minimal point, the quotient
> central period defines an algebraic codimension-one incidence containing
> the full analytic germ; its connected monodromy orbit retains the second
> Tate direction, and its conormal maps to a nonzero class
> ([\theta_E]\in E/L).

RAP gives (a=1,r=w=0).  If the underlying factors have zero
Ax--Schanuel slack, (3.4) gives the contradiction; Note 2085 then identifies
the same contradiction with the second-excess/Frobenius mechanism.

## References

- Z. Gao and B. Klingler, *The Ax--Schanuel conjecture for variations of
  mixed Hodge structures*, Math. Ann. 388 (2024), Theorem 1.1,
  <https://doi.org/10.1007/s00208-023-02614-w>.

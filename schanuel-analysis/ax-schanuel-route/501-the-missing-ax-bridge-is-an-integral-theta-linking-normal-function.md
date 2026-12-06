# The missing Ax bridge is an integral theta-linking normal function

## Status

`REDUCTION`: even granting collected-series primitivity and
`O(Q^2)` horizontal intersection, the theta block contributes no finite
slope to the selected exponential residual in every split realization.
`CANDIDATE`: a precise integral Toda/Bockstein differential formed from a
primitive theta complex and an irregular exponential-motive normal function.
`FALSIFIABILITY`: its local Smith formula distinguishes a unit pivot, an
old-image split class, and the required nonunit higher differential.

## 1. What the two hypothetical theta theorems would settle

Put `n=Q^2-1`. Assume:

1. the saturated collected Tate series `D_Q^sat(q)` is primitive at every
   good prime, as targeted in Note 499; and
2. the fixed cofactor fibre has total horizontal arithmetic intersection
   `O(Q^2)=O(n)`, as targeted in Note 497.

These statements settle the theta-only arithmetic errors at a scale
negligible compared with `n^2 log n`. Together with Notes 484--485 they give
a nonzero primitive rank reservoir at the selected generic cofactor point.

They still do not put one theta elementary divisor on the residual line.
After pullback and primitive saturation, every split defect-one border
reduces to

\[
 K(\mu)=[R\mathbin{\mathop{\longrightarrow}^{\mu}}R],
 \qquad \mu=c\mathbin{\cdot}H_{\rm PD},                          \tag{1.1}
\]

by Notes 491 and 498. The theta determinant has disappeared. Thus the
remaining defect in the final height ledger is not another `O(Q^2)` error:
the coefficient of theta finite gain on the exact selected-sheet section is
still zero.

### MISSING PROPOSITION 1.1 (same-line cross-class)

For every minimal defect-one rotund circuit, construct a generically acyclic
integral filtered complex whose first nonzero higher differential is a
rank-one map

\[
 d_{2,Q}:{\cal L}_0\longrightarrow{\cal L}_2                  \tag{1.2}
\]

with all three properties:

1. its framed complex realization is `u_Q mu` with `u_Q` a controlled unit;
2. its finite Fitting divisor retains the primitive Katz--Mahler residual
   divisor, rather than a source Pluecker index; and
3. its selected-sheet norm has the collision order and metric bound used by
   the Ax interpolation argument.

Only a statement of this form transfers the theta slope to the same section
whose exceptional smallness comes from `H(p)=0`.

## 2. The minimal diagram

Let `R` be one local arithmetic ring and let

\[
 \Theta_Q=[\,E_Q\mathbin{\mathop{\longrightarrow}^{T_Q}}F_Q\,]  \tag{2.1}
\]

be the primitive theta/Katz complex, generically acyclic. The minimal data
for a cross-class are

\[
\begin{array}{ccccc}
 & & F_Q & &\\[-2mm]
 & \alpha_Q\nearrow & \uparrow T_Q & &\\
 {\cal L}_0 & & E_Q & \mathop{\longrightarrow}^{\beta_Q}
 & {\cal L}_2 ,
\end{array}                                                     \tag{2.2}
\]

where `alpha_Q` is the framed exponential normal-function column and
`beta_Q` is the circuit-cofactor cosection. Over the fraction field,
`T_Q` is invertible, so the only possible secondary scalar is

\[
 \tau_Q=\beta_QT_Q^{-1}\alpha_Q:
 {\cal L}_0\longrightarrow{\cal L}_2.                           \tag{2.3}
\]

Changing `alpha_Q` by `T_Qa` or `beta_Q` by `bT_Q` changes `tau_Q` by an
integral map. Hence

\[
 [\tau_Q]\in
 {\rm Hom}({\cal L}_0,{\cal L}_2)\otimes(K/R)                    \tag{2.4}
\]

is invariant. It is the standard torsion linking pairing between
`coker(T_Q)` and `coker(T_Q^vee)`.

A three-step filtered realization of (2.2) has graded pieces

\[
 {\cal L}_0,\qquad\Theta_Q[1],\qquad{\cal L}_2[2].               \tag{2.5}
\]

Its spectral-sequence `d_2` is the integral Bockstein/Toda lift of (2.4).
This is the smallest complex in which the theta extension can affect a
rank-one residual after the generically acyclic theta summand is cancelled.

## 3. Local Smith test

At a DVR choose Smith coordinates

\[
 T_Q=\operatorname {diag}(\pi^{a_1},\ldots,\pi^{a_r}),\qquad
 \tau_Q=\sum_i\beta_i\alpha_i\pi^{-a_i}.                         \tag{3.1}
\]

Equivalently, the integral numerator is the double-border cofactor

\[
 N_Q=\beta_Q\operatorname {adj}(T_Q)\alpha_Q.                    \tag{3.2}
\]

Formula (3.1) makes the candidate decidable.

1. If its first divided pairing is a unit, the added class restores a unit
   pivot and erases the residual, as the complete `p=41` Tate column does.
2. If `alpha_Q` lies in `im T_Q`, the linking class is zero and the column
   is an old-image split class, as for the packet trace columns.
3. The desired case is that the leading linking obstruction vanishes but a
   later divided Bockstein is a nonzero nonunit. That first nonzero divided
   numerator is the rank-one `d_2` in (1.2).

Thus neither a nonzero ordinary pairing nor character orthogonality is the
target. One restores a pivot; the other often makes the extension split.
The target is a specified nonzero class on a later integral page.

For a proposed global construction, (3.1) can be checked prime by prime
against the exact left/right kernels and Hasse pages already computed in
Rounds 20--22. A single systematic unit pairing falsifies the proposed
retention mechanism; systematic old-image membership falsifies its
nonsplitting.

## 4. The second-fundamental-form candidate is intrinsic but insufficient

Let `X` be an integral arithmetic base and let

\[
 T:E\longrightarrow F
\]

be the theta evaluation map between vector bundles of the same rank. On the
rank-one defect stratum `Z`, put

\[
 K=\ker(T|_Z),\qquad C=\operatorname {coker}(T|_Z).
\]

Both are line bundles. Differentiating `T` and then passing from its kernel
to its cokernel gives the intrinsic normal derivative

\[
 \partial T:K\longrightarrow C\otimes\Omega_X^1|_Z.             \tag{4.1}
\]

In local generators `v` of `K` and `ell` of `C^vee`, this is the proposed
class `ell(dT)v`. It really is basis independent. Indeed, under `T'=ATB`,
the two extra terms in

\[
 dT'=(dA)TB+A(dT)B+AT(dB)
\]

vanish after restriction to the kernel and projection to the cokernel.
Thus (4.1), rather than a scalar obtained after choosing `v` and `ell`, is
the correct global integral object.

Nevertheless it is not the missing cross-class. At a rank-one defect point

\[
 \operatorname {adj}(T)=u\,v\ell,
 \qquad
 d(\det T)=u\,\ell(dT)v,                                       \tag{4.2}
\]

where `u` is the product of the nonzero invariant factors, up to a unit.
Consequently (4.1) is exactly the conormal morphism of the determinantal
divisor `D=V(det T)`. For the cofactor map
`f=lambda_(ab) circ kappa_W`, chain rule gives

\[
 \ell\,d(T\circ f)v=u\,d(f^*\det T).                            \tag{4.3}
\]

The differential of `lambda_(ab)` is a component of the second fundamental
form `II` of the cofactor line. Hence the suggested
`beta_p=ell_p dT(II)v_p` is meaningful only after composing `II` with that
component (and, if desired, with `dh`). Formula (4.3) then shows that the
result is a first or second tangency coefficient of the pulled-back
determinantal divisor. Contracting it with `dh` can produce a quadratic
form, but it does not produce an extension between the theta complex and the
exponential residual line.

The derived formulation reaches the same conclusion. In the cotangent
triangle for `Z hookrightarrow X`, (4.1) is the map

\[
 I_D/I_D^2\longrightarrow\Omega_X^1|_D.
\]

After pullback to the circuit/cofactor family, the complex
`O_Y tensor^L_(O_X) O_D` records its Tor multiplicity. This is a genuine
derived intersection, but its length is precisely the horizontal
intersection/tangency term bounded in Notes 495, 497, and 498. A mapping
cone does not by itself turn that self-intersection class into the required
theta--exponential Toda class.

There are two further decisive obstructions.

1. At the selected complex generic point `T` is invertible, so `K=C=0`.
   The class (4.1) lives only on the theta degeneracy locus and cannot have
   complex realization `c dot H=mu` there. Its global extension is merely
   `d(det T)` (or `adj(T)dT`), not a normal function carrying `mu`.
2. If locally `T=pi^a T^prim` is the common vertical theta factor, then the
   relative parameter derivative satisfies `dT=pi^a dT^prim`. Thus (4.1)
   contains the same `pi^a`; primitive saturation removes it. What may
   remain is the normal derivative of the primitive horizontal divisor,
   hence only the already-budgeted horizontal intersection. At higher
   corank even the scalar presentation disappears and one has only the
   determinantal normal complex.

**No-go proposition 4.1.** The class `ell_p(dT)v_p`, including its pullback
through the cofactor second fundamental form and its mapping-cone
realization, is canonical and can prove transversality or control horizontal
intersection multiplicity. After primitive saturation it supplies no
vertical theta slope and no same-line coupling to the exponential residual.
It is therefore a precise reformulation of the Note 495/497 intersection
term, not the nonsplit higher differential sought in Proposition 1.1.

This no-go leaves the linking/Toda construction below as the minimal
candidate that could cross the two classes.

## 5. A concrete normal-function candidate

Let `nu_exp` be a framed normal function in an integral category of
exponential motives whose local complex period is the vector

\[
 H=\log_{\rm PD}(1+F).
\]

Let `lambda_c` be the cofactor cosection, and let `P_Q` denote the primitive
theta/Katz realization. The candidate higher differential is

\[
 \boxed{
 d_{2,Q}=
 \left\langle\lambda_c,\,
 P_Q^{-1}\nu_{\exp}\right\rangle_{\rm Toda}.}                    \tag{5.1}
\]

Here `P_Q^{-1}` means the fraction-field contraction of the generically
acyclic complex (2.1), not an inverse integral matrix. Locally (5.1) is
exactly (2.3), with its integral value defined by the first nonzero divided
Bockstein page.

The candidate has two testable realization requirements:

\[
 d_{2,Q}^{\mathbf C}=u_Q\,c\mathbin{\cdot}H
 =u_Q\mu,                                                       \tag{5.2}
\]

and, at finite places,

\[
 \operatorname {length}_p\operatorname {Cone}(d_{2,Q})
 \ge \delta_{Q,p}+
 \operatorname {length}_p\operatorname {Cone}(\mu_p)-O(1),       \tag{5.3}
\]

on the same saturated line. Equation (5.3), summed with controlled error,
is the exact finite transfer missing from the ledger.

This is a candidate, not an existing construction. Exponential motives
supply the complex framed coefficient but presently not the common integral
normal function or the comparison required to define (5.1) at all places.
Note 502 sharpens this warning: for the explicit frame `(y_i,-1)`, (5.1) is
not a Toda bracket in the existing motivic or connection categories. It is
only a localized torsion-linking pairing after one separately supplies
module maps and fraction-field nullhomotopies.

## 6. Why ordinary mixed Shimura data do not give it

If `nu_exp` is replaced by the ordinary logarithm/Kummer normal function and
`P_Q` is forgotten, (5.1) becomes the length-three connection of Note 488.
The algebraic gauge with top-middle block `-c` splits it, and the secondary
class is zero. Poincare biextensions and torsion sections on the universal
elliptic curve remain in this ordinary mixed-Shimura category; their
alternating extension class also mismatches the symmetric circuit Hessian.

Therefore a mixed-Shimura interpretation is useful only if it produces an
integral lattice obstruction to that gauge after primitive theta projection.
Merely placing the same Kummer and theta variations in one mixed period
domain does not do so.

The crisp falsification criterion is:

\[
 \text{if the gauge of Note 488 preserves }P_Q
 \text{ integrally at every place, then }d_{2,Q}=0.              \tag{6.1}
\]

Thus the only surviving candidate is genuinely integral and irregular:
the rational/de Rham extension may split, while its exponential-motive
normal function fails to split in the primitive Katz lattice.

## 7. What jet and arc Ax--Schanuel can do

Jet/arc Ax--Schanuel does not construct (5.1). It can be used only after a
compatible family of such differentials exists. The required implication is:

### CORRECTED TARGET 7.1 (coherent residual-arc certificate)

Note 503 shows that nested high-order vanishing is insufficient: the Rees
powers `(t^m)` have unbounded colength but define only zero-dimensional
thickenings, and unrelated nonconstant jets can have only the constant arc
as compatible limit.  The required output is one fixed coherent completed
ideal `J` whose truncation lengths

\[
 \operatorname {length}R/(J+\mathfrak m^{N+1})
\]

are unbounded, together with the residual containment

\[
 I_{\exp}\subset\sqrt J.                                       \tag{7.1}
\]

Equivalently, construct directly a nonconstant Hasse--Schmidt map
`R -> C[[s]]` annihilating every exponential residual.  These conditions
give a formal residual arc; mere nesting, Rees powers, or separate solutions
at every order do not.

Artin approximation can turn such a formal solution of convergent analytic
equations into a nonconstant convergent solution with the same chosen finite
jet, but it does not algebraize the exponential graph.  Moreover Note 430
already proves `I_exp=m` at the selected circuit.  Hence any nonconstant
residual arc contradicts the full-rank Jacobian directly; no second
Ax--Schanuel step is required.

## 8. Final reduction

After the hypothetical primitivity and `O(Q^2)` intersection theorems, the
remaining theorem is precisely the conjunction of:

1. existence and nonvanishing of the integral theta-linking normal function
   (5.1), with the same-line finite estimate (5.3); and
2. secondary-jet detection in Target 7.1.

The first is the arithmetic cross-class; the second is the exceptional-
intersection exit. Existing theta sections address neither after split
saturation, ordinary mixed Shimura normal functions fail the first by an
explicit gauge, and finite-order secondary vanishing does not by itself give
the second.  Note 503 identifies the additional fixed-ideal/compatibility and
reduced-support conditions needed to produce a genuine residual arc.  Once
such an arc exists, Note 430 excludes it directly by `I_exp=m`; no further
Ax--Schanuel invocation is needed.  This separates the missing construction
from the local theorem that would use it.

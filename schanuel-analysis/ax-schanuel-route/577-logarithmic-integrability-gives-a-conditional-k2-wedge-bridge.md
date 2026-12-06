# Logarithmic integrability gives a conditional K2 wedge bridge

## Status

`CONDITIONAL EXACT COEFFICIENT BRIDGE / NEW POSITIVE BRANCH`.
The direct symbols `{Y_i,Y_j}` have logarithmic-derivative coefficients and
do not reproduce the ruling vector `V` (Note 576).  There is nevertheless an
exact mixed-symbol construction if `V` itself is logarithmically integrable
on the cofactor curve.

Assume that one algebraic one-form `nu` and algebraic units `Z_i` satisfy

\[
                              d\log Z_i=V_i\nu.              \tag{0.1}
\]

Then the mixed `K_2` symbols `{Y_i,Z_j}-{Y_j,Z_i}` have a branch-framed
length-two regulator representative which, modulo an explicit exact form,
is `-V wedge log Y` times `nu`.  Adding the algebraic correction
`(V wedge A)nu` gives exactly `-R nu`, where
`R=V wedge(log Y-A)` is the primitive wedge residual.

This is the first depth-two arithmetic source in the ternary non-big branch
whose coefficient shape matches the actual circuit residual rather than a
comparison scalar or residual power.  It is conditional: logarithmic
integrability, a common motivic realization of the algebraic correction,
and arithmetic evaluation at the selected endpoint remain to be proved.

## 1. The logarithmic-integrability hypothesis

Let `Bbar`, `U`, `A`, `V`, and `Y` be as in Notes 567 and 575.  Choose a
nonzero algebraic one-form `nu` on `Bbar`.  The hypothesis is that there are
rational functions

\[
                        Z_i\in\overline {\mathbb Q}(B)^*     \tag{1.1}
\]

such that (0.1) holds on their common regular locus.

Enlarge the boundary by the zeros and poles of the `Z_i` and write

\[
 D'=D\cup\bigcup_i\operatorname {supp}(\operatorname {div}Z_i),
 \qquad U'=\overline B\setminus D'.                         \tag{1.2}
\]

Then every `Y_i` and `Z_i` is a unit on `U'`.  All mixed symbols below are
formed on this common open curve.

This condition is coordinate-free: replacing a local derivation `delta`
with the normalization `nu(delta)=1` gives

\[
                              \delta\log Z_i=V_i.             \tag{1.3}
\]

It is also highly restrictive.  For a rational one-form `beta` on a smooth
projective curve, `beta=dlog Z` for a rational function `Z` exactly when its
logarithmic divisor data are principal and the remaining residue-free
differential vanishes.  Concretely, `beta` must have only simple poles with
integer residues; the divisor

\[
                         \sum_P\operatorname {res}_P(\beta)P \tag{1.4}
\]

must be principal; and after subtracting `dlog Z` with that divisor, the
resulting holomorphic differential must be zero.  Thus (0.1) is an explicit
divisor-and-period test for each `V_i nu`, not a formal choice of primitives.

## 2. The mixed-symbol identity

Choose local logarithm branches

\[
                         \ell_i=\log Y_i,
                         \qquad z_i=\log Z_i.                 \tag{2.1}
\]

For `i != j`, form the rational Milnor class

\[
 \Xi_{ij}=\frac12\bigl(\{Y_i,Z_j\}-\{Y_j,Z_i\}\bigr)
              \in K_2(U')\otimes\mathbb Q.                  \tag{2.2}
\]

Its branch-framed logarithmic regulator one-form is represented by one half
of

\[
 S_{ij}=ell_i\,dz_j-z_j\,d\ell_i
       -\ell_j\,dz_i+z_i\,d\ell_j.                          \tag{2.3}
\]

Put

\[
 D_{ij}=\ell_i\,dz_j-\ell_j\,dz_i,
 \qquad E_{ij}=z_i\,d\ell_j-z_j\,d\ell_i.                  \tag{2.4}
\]

Then `S_ij=D_ij+E_ij`, while the explicit branch function

\[
                         F_{ij}=z_j\ell_i-z_i\ell_j          \tag{2.5}
\]

satisfies

\[
                              dF_{ij}=D_{ij}-E_{ij}.          \tag{2.6}
\]

Consequently

\[
                  \boxed{\frac12(S_{ij}+dF_{ij})=D_{ij}.}   \tag{2.7}
\]

Using (0.1), this becomes

\[
 D_{ij}=(\ell_iV_j-\ell_jV_i)\nu
       =-(V_i\ell_j-V_j\ell_i)\nu.                         \tag{2.8}
\]

Equation (2.7) is an exact identity, not an asymptotic comparison.

## 3. Recovery of the primitive wedge residual

Define the algebraic correction one-form

\[
                         C_{ij}=(V_iA_j-V_jA_i)\nu.          \tag{3.1}
\]

Since

\[
 R_{ij}=V_i(\ell_j-A_j)-V_j(\ell_i-A_i),                   \tag{3.2}
\]

equations (2.8) and (3.1) give

\[
                         \boxed{D_{ij}+C_{ij}=-R_{ij}\nu.}  \tag{3.3}
\]

Thus the mixed-symbol regulator, after the explicit exact correction
`dF_ij/2` and the algebraic de Rham correction `C_ij`, has precisely the
same local coefficient as the primitive circuit wedge.

At the selected `Qbar`-generic point `b_0`, every nonzero algebraic
one-form is a unit times a local parameter differential.  Note 564 gives

\[
                         R(b_0)=0,
                         \qquad R'(b_0)\ne0.                 \tag{3.4}
\]

Hence (3.3) retains the exact simple residual incidence.  It neither raises
the multiplicity nor replaces the residual by a power.

## 4. What has genuinely improved

The source of (3.3) is a depth-two motivic symbol, not a symmetric power of
the simple residual.  Its finite realizations can carry tame symbols and
syntomic regulators, while its complex realization contains the correct
linear wedge coefficient.  Therefore it avoids three previous formal
failures:

1. it is not killed merely because the de Rham two-form on the curve is
   zero; the mixed symbol can survive in the realization kernel;
2. it does not return `R^2` or a repeated Fitting copy; and
3. the ruling vector `V` enters through an algebraic logarithmic derivative,
   not through an external linear functional declared after the fact.

The construction also explains exactly why direct `{Y_i,Y_j}` symbols were
insufficient: they correspond to the special choice `Z=Y`, for which the
coefficient vector is `delta log Y`, not the independently prescribed `V`.

## 5. The three remaining gates

### Gate LI: logarithmic integrability

Find one `nu` for which all three differentials `V_i nu` pass the criterion
of Section 1.  Equivalently, the projective ruling direction `[V]` must be
the logarithmic tangent direction of an algebraic map

\[
                              Z:B\dashrightarrow\mathbb G_m^3.  \tag{5.1}
\]

By Note 566, `[V]=[c cross c']`, so this is a concrete compatibility between
the dual cofactor curve and a logarithmic Gauss map.  It can be attacked by
divisors, residues, and the generalized Jacobian of `Bbar`.

### Gate AC: arithmetic correction

The one-form `C_ij` in (3.1) is algebraic, but adding an arbitrary de Rham
form at the complex place does not automatically preserve a common motivic
or syntomic class.  One must realize `C_ij` as a compatible Tate/extension
correction, or prove that its class is exact in every realization used by
the determinant.

### Gate EV: endpoint evaluation

The identity (2.7) uses the branch function `F_ij`; a regulator class is
canonical only modulo its period and exact-form ambiguities.  To turn (3.3)
into a scalar Fitting section vanishing at `b_0`, one needs a distinguished
path/trivialization whose finite and complex realizations share one integral
lattice.  Using only a complex path to the transcendental endpoint restores
the two-center obstruction of Notes 568 and 570.

## 6. Immediate decision procedure

For a concrete non-big cofactor branch, the candidate can now be tested in
the following order.

1. Compute the divisors and residues of `V_i nu` for a basis of meromorphic
   one-forms `nu` with prescribed pole set.
2. Impose integrality of all residues and principality of their divisors.
3. Test whether the remaining holomorphic differentials vanish.
4. If a common `nu` survives, construct the units `Z_i` and the symbols
   `Xi_ij` explicitly.
5. Only then audit the correction and endpoint gates AC and EV.

Failure at steps 1--3 proves that the standard mixed-`K_2` coefficient
bridge cannot exist on that branch.  Success produces an actual arithmetic
source for the same wedge residual and justifies further syntomic/theta
work.

## 7. Verdict

`PROVED CONDITIONALLY`: logarithmic integrability (0.1) gives the exact
mixed-symbol identity (3.3), matching the primitive wedge residual with no
comparison scalar and no Rees power.

`REDUCED TO ALGEBRAIC GEOMETRY`: Gate LI is an explicit simultaneous
`dlog` problem on the cofactor curve, equivalently a logarithmic Gauss-map
compatibility for its projective dual ruling direction.

`OPEN`: common arithmetic realization of the algebraic correction and a
distinguished adelic endpoint trivialization.

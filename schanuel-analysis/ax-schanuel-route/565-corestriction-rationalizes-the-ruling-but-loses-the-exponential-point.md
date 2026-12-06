# Corestriction rationalizes the ruling but loses the exponential point

## Status

`EXACT WEIL-RESTRICTION CALCULATION / SELECTED-COMPONENT BARRIER`.  Target AR
from Note 559 asks for a rational additive direction in the non-big cofactor
branch.  If a ruling direction is defined over a number field, restriction
of scalars and trace really do produce rational additive directions.  The
result, however, lives on the product of all coefficient-conjugate
components.  The selected exponential point lies on only one component and
does not supply the conjugate exponential points required to return from
that product to a smaller Schanuel tuple.

Thus the issue is not the absence of a rational direction after
corestriction.  It is the absence of **selected-component conjugate
matching**.

## 1. A number-field ruling

Let `k/Q` be a finite Galois extension of degree `d`, and let

\[
 W/k\subset\mathbb G_a^n\times\mathbb G_m^n
\]

be irreducible.  Suppose `W` is invariant under the additive one-parameter
subgroup

\[
 H_\gamma:\quad (x,y)\longmapsto(x+s\gamma,y),
 \qquad \gamma\in k^n\setminus\{0\}.                    \tag{1.1}
\]

The explicit model of Note 550 has precisely this form on every cofactor
fibre, with `gamma` algebraic but with `Q`-linearly independent coordinates.
The generic arity-three normal form of Note 561 has the same structure over
the coefficient field of the cofactor base; the number-field calculation
below is its constant-field pressure test.

Fix an embedding `iota:k -> C` and a selected point

\[
                         p=(a,e^a)\in W^\iota(\mathbb C).             \tag{1.2}
\]

Only (1.2), on the identity coefficient branch, is assumed.

## 2. Restriction of scalars genuinely gives rational directions

Put

\[
                         \mathcal W=\operatorname {Res}_{k/\mathbb Q}W.
\]

After base change to `Qbar`,

\[
                 \mathcal W_{\overline{\mathbb Q}}
                 \simeq\prod_{\sigma:k\hookrightarrow\overline{\mathbb Q}}
                         W^\sigma.                                  \tag{2.1}
\]

Likewise `Res H_gamma` is a `d`-dimensional rational additive group.  For
every `u in k`, the rational one-parameter subgroup corresponding to the
`Q`-linear map `t -> ut` has, in the splitting (2.1), direction

\[
                         (\sigma(u\gamma))_\sigma.                    \tag{2.2}
\]

Hence `mathcal W` has many honest rational additive directions.

The additive trace morphism

\[
 \operatorname {Tr}_x:\operatorname {Res}_{k/\mathbb Q}\mathbb G_a^n
       \longrightarrow\mathbb G_a^n
\]

sends (2.2) to

\[
                         v_u=\operatorname {Tr}_{k/\mathbb Q}(u\gamma)
                         \in\mathbb Q^n.                              \tag{2.3}
\]

Some `v_u` is nonzero.  Indeed, choose `j` with `gamma_j != 0`; the trace
pairing on `k` is nondegenerate, so there is `u` with
`Tr(u gamma_j) != 0`.  Therefore the trace image of `mathcal W` is invariant
under a nonzero rational additive one-parameter subgroup.

This proves that corestriction solves the coefficient-field problem at the
level of the full conjugate product.

## 3. The missing point of the Weil restriction

A complex point of (2.1) is a tuple

\[
                         P=(p_\sigma)_\sigma,
                         \qquad p_\sigma=(x_\sigma,y_\sigma)\in W^\sigma.
                                                                    \tag{3.1}
\]

To turn trace and norm into an exponential tuple, one would need

\[
                         y_\sigma=e^{x_\sigma}
                         \quad\hbox{for every }\sigma.                \tag{3.2}
\]

Then

\[
 \prod_\sigma y_\sigma
 =\exp\!\left(\sum_\sigma x_\sigma\right),                         \tag{3.3}
\]

and the trace--norm image would again lie on an exponential graph.

The original counterexample supplies only `p_iota=p` and only the
`sigma=iota` equation in (3.2).  Conjugating the algebraic coefficients of
`W` does not conjugate the fixed transcendental complex coordinates of `p`
and does not commute with the analytic exponential map.  There is no
canonical choice of the remaining `p_sigma` satisfying (3.2).

The diagonal tuple `(p)_sigma` does not repair this: generically `p` does
not lie on `W^sigma` for `W^sigma != W`.  Conversely, choosing arbitrary
points of the conjugate components makes (3.1) a point of the Weil
restriction but supplies no exponential equations on those components.

Thus the rational direction (2.3) stabilizes a rational variety that has no
known selected exponential point.

## 4. Norm descent in the original ambient space

One may instead descend the union of conjugate components in the original
ambient group.  If `I(W)` is defined over `k`, its rational norm locus is

\[
                         Z=\bigcup_\sigma W^\sigma.                    \tag{4.1}
\]

At the selected point `p`, genericity gives

\[
                         p\notin W^\sigma
                         \quad\text{for every distinct conjugate component}.
                                                                    \tag{4.2}
\]

Consequently every nonidentity conjugate equation is a unit in the local
ring at `p`.  The reduced local germ of `Z` at `p` is exactly the original
germ of `W`, as in the local norm lemma of Note 312.  Norm descent adds no
new tangent direction or residual equation there.

Moreover, the trace vector `v_u` from (2.3) need not stabilize any individual
`W^sigma`.  The component `W^sigma` is stabilized by `sigma(gamma)`, while a
common rational stabilizer would have to lie in the intersection of the
conjugate stabilizer spaces.  For the irrational line in Note 550 that
intersection with `Q^n` is zero.  Taking the union (4.1) therefore does not
turn the trace direction of the product into a translation of the selected
component.

## 5. The residual norm has only one small factor

Write on each coefficient branch

\[
                         h_\sigma=\log y_\sigma-x_\sigma.             \tag{5.1}
\]

The selected relation says only `h_iota(p)=0`.  A trace or norm expression
formed from all branches contains the unconstrained values `h_sigma` for
`sigma != iota`.  Coefficient conjugation does not make them vanish at the
fixed complex point.

Locally, a norm of a residual equation has the form

\[
                         N(h)=u\,h_\iota^e,                          \tag{5.2}
\]

where `u` is a unit and `e` is the stabilizer multiplicity of the selected
component.  Passing to the radical removes `e`; retaining it charges the
same norm degree.  Hence (5.2) supplies neither an independent residual
direction nor a positive-density multiplicity.

Normalizing every conjugate branch to vanish at `p` would require subtracting
the constants `h_sigma(p)`.  Those are branch-dependent transcendental
periods, not coefficient-field data.  Such a normalization destroys the
rational descent just obtained.

## 6. Consequence for Target AR

The following implications are now separated.

```text
number-field ruling
    -> rational additive group after restriction of scalars       PROVED;

rational additive group on the conjugate product
    -> rational ruling on the selected component                   FALSE IN GENERAL;

one selected exponential point
    -> compatible exponential points on all conjugate components  NOT PROVIDED.
```

Therefore Target AR must be strengthened to a selected-component statement.

### Target AR-CM (additive conjugate matching)

For the ruling through the selected generic exponential point, construct
enough coefficient-conjugate points satisfying (3.2), or construct a
rational correspondence returning the corestricted rational direction to
the identity component while preserving the same residual germ and with
bounded comparison divisor.

The second formulation is the additive analogue of the coefficient
correspondence required by Notes 548 and 551.  If its return is only a scalar
comparison coefficient, Note 556 cancels its apparent gain.

## 7. Verdict

`PROVED`: restriction of scalars and trace rationalize a number-field
additive ruling on the full conjugate product, and a nonzero rational trace
direction always exists.

`PROVED`: neither the Weil-restricted product nor the norm union supplies the
missing conjugate exponential points; locally at the selected point the norm
union has exactly the original reduced germ.

`OPEN`: selected-component additive conjugate matching.  Arithmetic descent
must preserve the one exponential incidence, not merely rationalize the
orbit of its coefficient field.

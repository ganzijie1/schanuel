# Function-field RLI is provable; specialization is the gap

## The relative target

The remaining cylinder statement is

`u1,u2,c` Q-linearly independent, `e^c=q in Qbar*`,
`trdeg_Q Q(u1,u2,e^u1,e^u2)=2`, and
`c in Qbar(u1,u2,e^u1,e^u2)^alg`.

The last algebraicity is a statement about one complex fibre.  It should not
be silently replaced by an identity in a parameter.

## A function-field theorem

Let `K/Qbar` be a finitely generated function field with a nontrivial
derivation whose constant field is exactly `Qbar`.  If `x in K^alg` is a
derivation-constant, then `x in Qbar^alg=Qbar`.

Indeed, take the monic minimal polynomial `P(T)` of `x` over `K`.  Since
`delta(x)=0`, `P` and `delta(P)` have a common root.  Separability gives
`delta(P)=lambda P`; after monic normalization `lambda=0`, so all
coefficients of `P` are constants.  Thus `x` is algebraic over the constant
field.

Consequently, if `u_i(t)` are nonconstant functions over `Qbar`, the
function-field version of RLI-2 holds immediately: a constant
`c=log(q)` with `q in Qbar*` cannot be algebraic over
`Qbar(u_1,u_2,e^{u_1},e^{u_2})` as long as that field has constant field
`Qbar`.  Functional Ax--Schanuel can then be used for the usual dimension
and exceptional-subgroup assertions on the nonconstant family.

This is a genuine theorem, but it is not the numerical RLI-2 statement.

## The specialization obstruction

At the selected complex point all quantities are constants.  With the
trivial derivation the constant field is the whole ambient field, so the
constant-field lemma becomes vacuous.  A formal relation

`P(c,u_1,u_2,e^{u_1},e^{u_2})=0`

does not imply the existence of functions `u_i(t)` for which the same
relation holds identically.  Choosing an analytic interpolation through the
point does not help: the relation can vanish at one parameter value only.

The equation `e^c=q` is especially rigid.  Any holomorphic family with this
identity has `dc=0`, hence constant `c`; it cannot turn the selected branch
`c=log(q)` into a nonconstant Ax--Schanuel parameter.  The other logarithmic
coordinates may vary, but the isolated equality involving the fixed branch
does not persist on the family.

## Positive-dimensional anomaly test (under the functional AS hypotheses)

Suppose, contrary to the generic situation, that a positive-dimensional
algebraic curve of algebraic parameters carries logarithmic lifts satisfying
`x y=alpha` identically, with `alpha in Qbar`.  Differentiation gives

`y dlog(s) + x dlog(t) = 0`.

Under the usual nonconstant-function and constant-field hypotheses of the
functional Ax--Schanuel theorem, its exceptional-subgroup conclusion forces
the multiplicative image to lie in a one-dimensional algebraic subgroup
coset (after a finite cover), so `y-r x` is constant for some rational `r`.
Combining this with `x y=alpha` forces `x,y` to be constant, contradicting
positive-dimensionality.  Thus, whenever the functional theorem is
applicable, a product/logarithm relation of the RLI-2 type cannot be promoted
to a genuine positive-dimensional anomalous family; it remains an isolated
selected-fibre relation.

## Exact consequence

Any Ax--Schanuel proof of RLI-2 must add a theorem producing a nontrivial
`Qbar`-defined parameter family in which the selected relation persists, or
an arithmetic specialization theorem that transfers function-field
constant-field control to the prescribed complex fibre.  This is the precise
APR/specialization gate.  Exceptional-intersection classification alone
does not cross it, because a zero-dimensional intersection satisfies the
Ax--Schanuel dimension inequality with slack.

## Status

`THEOREM`: the function-field constant-field lemma.

`REDUCTION`: the positive-dimensional anomaly test, conditional on the stated
functional Ax--Schanuel hypotheses.

`BARRIER`: functional Ax--Schanuel does not specialize these statements to a
single transcendental logarithmic fibre.

`TARGET`: an arithmetic anchor or selected-fibre specialization theorem
strong enough to transfer the function-field result to RLI-2.

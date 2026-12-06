# 711. The isolated-fibre obstruction as a Kähler integrability defect

> **CORRECTION (Note 719).**  This form is a valid diagnostic before
> specialization, but not a closure argument at a numerical fibre.  If `q` is
> algebraic over `Qbar`, then `dq=0` and `eta=-q dc`; compatibility forces
> `dc=0` rather than creating a nonconstant family through the value.

Let

```text
K = Qbar(b, exp(b)),
L = K(c, q),       q = exp(c),
```

and assume that `c` and `q` are algebraic over `K`.  The pointwise terminal
configuration does not by itself give a differential field in which the
identity `q=exp(c)` can be differentiated.  The exact obstruction is the
Kähler one-form

```text
eta = d q - q d c  in Omega_(L/Qbar).
```

Because `L/K` is finite separable, `Omega_(L/K)=0`; hence `dc` and `dq` are
both pulled back from the lower field, but their prescribed exponential
combination need not vanish.

## Integrable case

If `eta=0`, every derivation of `L` over `Qbar` satisfies

```text
D(q) = q D(c).
```

Thus the algebraic extension carries the required first-order exponential
compatibility.  On a smooth localization one can prolong this relation and
apply the differential Ax--Schanuel theorem to the nonconstant part.  The
usual function-field argument then forces `c` to be a rational linear
combination of the lower logarithmic coordinates plus a constant.  Such a
`c` is not Q-linearly new modulo `K+ker(exp)`, except for the already excluded
constant Lindemann case.

## Non-integrable case

The condition `eta != 0` means that compatibility is not automatic for all
derivations.  For a chosen lower derivation `D_K`, its unique algebraic
extension `D_L` is compatible exactly when

```text
D_L(q) - q D_L(c) = eta(D_L) = 0.
```

If every admissible lower derivation has nonzero evaluation, no differential
family can preserve the selected relation.  An arbitrary analytic
interpolation through the complex point cannot repair this: it changes the
algebraic extension and does not preserve the pointwise relation.  This is the
isolated fixed-fibre case of Note 686.

Therefore the terminal arithmetic target can be sharpened to:

> For every minimal terminal extension, either construct an admissible
> derivation with `eta(D)=0`, or derive a direct arithmetic contradiction from
> the nonzero evaluations of `eta`.

The former claim that `eta=0` alone closes the terminal step is withdrawn.
Ax's theorem depends on its actual constant field, and numerical
specialization can collapse all logarithmic differentials.

## Relation to AFT(q0)

The arithmetic fixed-torsor functional in `AFT(q0)` can be viewed as a finite
certificate forcing the vanishing of `eta(D)` and its required covariant
derivatives at the selected branch.  This explains why a period torsor without
a branch-labelled arithmetic section is insufficient: it controls the
connection but not the integrability defect.

This reformulation does not prove `eta=0`; it identifies the exact one-form
that the missing arithmetic construction must annihilate.

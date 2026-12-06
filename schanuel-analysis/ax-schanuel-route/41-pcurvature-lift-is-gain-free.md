# The projected p-curvature lift is primitive but gain-free

## 1. An integral characteristic-zero lift already exists

Retain the invariant vector fields

```
A_i=partial_(x_i),
E_i=y_i partial_(y_i),
D_i=A_i+E_i.
```

The exponential foliation `F` is spanned by the `D_i`. Define over `Z`

```
iota : F -> T_G/F,
D_i |-> E_i mod F.
```

The classes of the `E_i` are an integral basis of `T_G/F`, so `iota` is an
isomorphism of vector bundles with determinant a unit.

In characteristic `p`, `D_i^p=E_i`. Hence:

### THEOREM 1.1 (p-curvature is the reduction of a unit map)

The p-curvature isomorphism of note 39 is exactly the reduction of `iota`.
It has a primitive integral lift in characteristic zero, and that lift has
no positive p-adic determinant valuation.

## 2. Projection to the excess line

On the transverse open part of `W`, let

```
E=T_G/(T_W+F).
```

Compose `iota` with the quotient `T_G/F -> E` and set

```
K=ker(F -> E).
```

Then, integrally at every good place,

```
0 -> K -> F -> E -> 0
```

is the characteristic-zero lift of the projected p-curvature sequence.
For a minimal counterexample, `rank K=m-1` and `rank E=1`.

### COROLLARY 2.1

Projected p-curvature identifies the correct excess direction but supplies
no finite-place gain. Counting its nonzero rank as a p-adic divisibility
would be an error.

## 3. Where the p-factor actually occurs

The algebraic dilation `[p]` has differential `p` in invariant coordinates.
It therefore acts on `E` by multiplication by `p`, giving valuation one in
the defect-one case. Its complex norm in the invariant metric is also `p`.
This is exactly the critical equality proved in note 25.

Thus the two facts have different roles:

```
p-curvature: identifies E, valuation 0;
dilation:     multiplies E by p, valuation 1 and archimedean norm p.
```

They must not be combined as two independent finite gains.

## 4. Consequence for Dwork theory

Dwork's splitting function is not needed to lift the p-curvature map: the
unit lift `iota` is already better integrally. A Dwork factor may still be
used as an auxiliary overconvergent analytic operator, but its ramified
uniformizer cannot be credited as the lift's finite gain. Note 40 proves
that this factor is itself finite/archimedean critical.

### BARRIER PCURVATURE-DWORK-DOUBLE-COUNTING

One may count either the dilation factor or an explicitly constructed
auxiliary divisor after all comparison maps, but not the unit p-curvature
identification plus a Dwork uniformizer as two p-adic gains.

## 5. Corrected main target

The arithmetic baseline is now completely rigid:

```
det([p] on E):  finite gain log p,
                 archimedean cost log p.
```

### TARGET EXCESS-TWO-RADIUS-AUXILIARY

Construct on the same excess line an auxiliary evaluation complex whose
finite/archimedean ledger contains the critical dilation baseline exactly
once and whose additional analytic term is strictly negative. It must:

1. use the defect equations of `W`, not the already-unit p-curvature map, to
   produce extra vanishing or smallness;
2. propagate from the rational anchor `(0,1)` to a coordinatewise dilation
   packet on the exponential leaf;
3. use a two-radius, Green-function, or multicenter estimate rather than a
   one-radius Taylor estimate;
4. remain nonzero within the explicit exponential-polynomial jet bound;
5. include every endpoint metric, pole divisor, and lattice covolume.

Modular forms or Dwork operators are useful only if they improve clause 3
without adding an equal comparison cost.

## 6. Revised boundary

The p-curvature computation remains a useful intrinsic identification of
the Schanuel defect, but it is not the missing arithmetic specialization
theorem. The unresolved source of strictness is purely the extra
multicenter analytic auxiliary term beyond the critical dilation map.

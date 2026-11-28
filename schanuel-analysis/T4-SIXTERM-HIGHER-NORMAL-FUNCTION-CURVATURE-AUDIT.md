# Six-term higher-normal-function curvature audit

## 1. Question

The six-term Mahler family has an SPD Hessian in two coefficient-circuit
directions.  It is too strong to demand, without qualification, two unrelated
motivic classes in every fiber: one global normal function can have a
rank-two infinitesimal invariant on a two-dimensional base.  This note checks
whether that observation supplies the missing positive weight-three owner.

It does not.  It gives a better formulation of the remaining bridge, but the
weight calculation shows that an ordinary biextension metric cannot be used
directly.

## 2. The coordinate symbol has the wrong biextension weight

For a smooth fiber `V` of a three-variable Laurent hypersurface, the
coordinate symbol belongs, when it extends, to

```
{X,Y,Z} in H_M^3(V,Q(3)).
```

Its Deligne regulator lies in `H_D^3(V,Q(3))`.  The standard Deligne exact
sequence places its extension part in

```
Ext^1_MHS(Q(0), H^2(V,Q)(3)).
```

Since `H^2(V)` has pure weight `2`, twisting by `(3)` gives weight

```
2 - 2*3 = -4.
```

This is a higher normal function with a weight `-4` kernel.  The classical
Poincare/biextension line bundle and its canonical positive curvature apply
to a polarized weight `-1` variation.  Its curvature theorem therefore
cannot simply be cited for this symbol.

## 3. What a rank-two infinitesimal invariant can accomplish

Let `B` be the two-dimensional circuit-moduli base and let `nu` be an
admissible extension of the coordinate symbol.  Its infinitesimal invariant
can have a differential

```
delta(nu): T_B -> H^2(V)(3)/F^0
```

of rank two.  Thus one global integral motivic class may, in principle,
produce two independent tangent responses.  The SPD Mahler Hessian is
compatible with this possibility and should not be rejected merely because
only one coordinate symbol is displayed per fiber.

But rank two of `delta(nu)` proves neither an integral rank-two owner nor a
positive height.  It is a real/complex differential statement.  The two
integer circuit directions must still be shown to map to a saturated lattice,
and the Mahler Hessian must be identified with a canonical arithmetic metric.

## 4. The missing self-dual completion

The weight-three parity audit requires a minimum Hodge--Tate self-dual object
with weights

```
0, -2, -4, -6
```

and ranks `(1,2,2,1)`.  The coordinate-symbol extension supplies only the
arrow from weight `0` toward a weight `-4` piece.  It does not construct:

```
the rank-two weight -2 dual piece,
the Q(3) weight -6 endpoint,
the alternating coefficient polarization,
or the symmetric positive arithmetic form on the label tangent lattice.
```

Equivalently, the weight `-4` tangent responses need two weight `-2` dual
directions under a `Q(3)`-valued pairing.  Ordinary normal-function curvature
does not manufacture those directions.

## 5. Correct replacement lemma

The Mahler route need not prove two independent coordinate symbols.  It may
instead prove the following stronger family statement:

1. the coordinate symbol extends to an admissible integral higher normal
   function over the circuit base, including all boundary tame symbols;
2. its infinitesimal invariant has rank two on the saturated circuit lattice;
3. it admits a functorial four-step self-dual completion of ranks
   `(1,2,2,1)`;
4. the associated higher height has archimedean Hessian equal to, or bounded
   below by, the certified Mahler Hessian;
5. the finite-place completion and integral return leave strict normalized
   surplus; and
6. the same integral family feeds the theta/Roy consumer.

This is a legitimate alternative to two unrelated fiber classes.  It is not
currently supplied by the standard Deninger-symbol or biextension theorems.

## 6. Status

```
ONE_GLOBAL_CLASS_CAN_HAVE_RANK2_INFINITESIMAL_INVARIANT: TRUE
COORDINATE_SYMBOL_EXTENSION_KERNEL_WEIGHT: -4
ORDINARY_WEIGHT_MINUS1_BIEXTENSION_APPLIES_DIRECTLY: FALSE
WEIGHT_MINUS2_DUAL_LAYER_CONSTRUCTED: FALSE
FOUR_STEP_SELFDUAL_COMPLETION_CONSTRUCTED: FALSE
MAHLER_HESSIAN_IDENTIFIED_WITH_HIGHER_HEIGHT: FALSE
SCHANUEL_PROVED: FALSE
```


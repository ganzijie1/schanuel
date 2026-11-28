# T4 six-term elliptic K2 self-dual type audit

## 0. Result

The elliptic factor does more than provide a convenient presentation of the
coordinate symbol.  It supplies exactly the non-Tate odd-weight middle that
was absent from every attempted Hodge--Tate biextension.

For a smooth generic elliptic fiber `E`, the corrected class

```text
eta=3{U,V}+7{t,U/V} in H_M^2(E,Q(2))
```

has Deligne regulator in

```text
Ext^1_MHS(Q(0), H^1(E,Q)(2)).                         (0.1)
```

Put `V=H^1(E,Q)(2)`.  Then `V` has rank two, weight `-3`, Hodge
types `(-1,-2)` and `(-2,-1)`, and a perfect alternating pairing

```text
V tensor V -> Q(3).                                  (0.2)
```

Consequently `V ~= V^vee(3)`.  The Hodge realization therefore has the
correct self-dual three-weight type

```text
Q(0), V, Q(3),             graded ranks (1,2,1),
weights 0,-3,-6.
```

This closes the former *type* obstruction.  It does not construct an
integral adelic biextension height or prove its positivity.

## 1. Deligne exact sequence

For a smooth projective curve, the regulator exact sequence for
`H_D^2(E,Q(2))` has extension term

```text
Ext^1_MHS(Q(0),H^1(E,Q)(2))
```

and Hodge-class term

```text
Hom_MHS(Q(0),H^2(E,Q)(2)).
```

Since `H^2(E,Q)=Q(-1)`, the latter target is `Q(1)`, of weight `-2`,
so the Hom group from `Q(0)` is zero.  Thus the regulator of `eta` is
entirely the extension (0.1); no projection or rank loss is hidden here.

## 2. Exact self-duality

The Hodge types of `H^1(E)` are `(1,0)` and `(0,1)`.  Twisting by two
subtracts `(2,2)`, giving `(-1,-2)` and `(-2,-1)`.  The weight is therefore
`-3`.

Cup product on the elliptic curve is the unimodular alternating pairing

```text
H^1(E,Z) tensor H^1(E,Z) -> H^2(E,Z)=Z(-1).
```

After twisting both inputs by two, its target is

```text
Z(-1)(4)=Z(3).
```

In a symplectic integral basis its matrix is

```text
J=[[0,1],[-1,0]],  det(J)=1.
```

Hence the middle owner is integrally self-dual at every smooth fiber.  This
is not the impossible odd-weight *Hodge--Tate* middle from the earlier
parity audit: `V` is a genuine level-one non-Tate Hodge structure.

## 3. What this changes

The minimal self-dual owner no longer needs a formal four-step Tate object
with ranks `(1,2,2,1)`, nor the full rank-34 surface lattice merely to repair
duality.  At the Hodge-realization level the elliptic owner already supplies

```text
top:       Q(0),
middle:    H^1(E)(2),
bottom:    Q(3).
```

The coordinate class is recovered by the already proved identity

```text
eta cup {t}=147{x,y,z}.
```

Thus one and the same motivic construction carries the rank-two
coefficient variation, a perfect middle pairing, and the weight-three
coordinate symbol.

## 4. Remaining arithmetic gate

Self-dual type is necessary but is not a positivity theorem.  A complete
terminal still has to provide:

1. an admissible integral extension of `eta` at `I_21`, `IV*`, and all
   seven `I_1` fibers, including its cusp singularity data;
2. a dual extension and a canonically normalized real/all-place height;
3. a proof that the resulting two-parameter height Gram is strictly
   positive, not merely alternating or nonzero;
4. all finite-place comparison indices, especially at `2`, `3`, and `7`;
5. a comparison with the top symmetric theta owner and Common--Roy map.

The ordinary Neron--Tate height of the visible order-three point remains
zero and is unrelated to this higher extension height.

```text
ELLIPTIC_K2_EXTENSION_MIDDLE: H^1(E)(2)
MIDDLE_WEIGHT: -3
MIDDLE_HODGE_TYPES: (-1,-2),(-2,-1)
Q3_VALUED_SELFDUAL_PAIRING: PERFECT_ALTERNATING
SELFDUAL_GRADED_RANKS: (1,2,1)
HODGE_TYPE_OBSTRUCTION: CLOSED
INTEGRAL_ADELIC_HEIGHT: OPEN
SCHANUEL_PROVED: FALSE
```

## 5. Reproducibility

Run

```text
python computations/check_t4_sixterm_elliptic_k2_selfdual_type.py
```

The checker verifies all weights, Hodge types, the twist of the cup-product
target, the unimodular symplectic matrix and the vanishing of the Hodge-class
term in the Deligne exact sequence.
